"""Kiểm nhãn trước khi đóng job (tính năng nâng cao, nhóm helloworld).

Chỉ đọc nhãn, số điểm LiDAR, điểm BEV và chuyển động xe, không cần dự đoán của mô hình, nên chạy được
trên bản xuất CVAT trước khi đóng job. Năm phép kiểm theo track:

  ma        mọi dòng có 0 điểm trong hộp, ô ±10° phía trước hộp vẫn có điểm, hộp không đổi kích thước
  phong_to  dài, rộng, cao của track đều lớn hơn trung vị class ≥ 1,15 lần (chỉ class có kích thước hẹp:
            p90/p10 chiều dài ≤ 1,4, tức class 1 và 3 trên gói này)
  sai_class kích thước của track gần trung vị class khác hơn hẳn class đang gán
  lat_huong ≥ 2 frame liền nhau có hướng nhãn ngược > 150° với hướng di chuyển của chính track (≥ 2,5 m/s),
            trong khi frame khác của track đúng hướng (lật một đoạn, không phải cả track)
  hoan_doi  hai track cùng lệch ≥ 2,5 m khỏi vị trí dự báo (vận tốc không đổi) ở cùng frame, và mỗi track rơi
            vào vị trí dự báo của track kia

Cách chạy (từ gốc repo, sau khi giải nén student_pack/):
  python src/tinh-nang/kiem_nhan.py                 # in bảng cảnh báo cho 5 sequence
  python src/tinh-nang/kiem_nhan.py --csv canh_bao.csv
"""
from __future__ import annotations

import argparse
import base64
import csv
import json
import math
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from evalkit import SEQS, find_pack, load_seq  # noqa: E402
from evalkit.core import _track_rows, wrap  # noqa: E402


def bev(pack, seq):
    P = json.loads((pack / seq / "bev_points.json").read_text(encoding="utf-8"))
    sc = float(P.get("scale_m") or 0.1)
    return [np.frombuffer(base64.b64decode(f), dtype="<i2").astype(float).reshape(-1, 2) * sc if f else np.zeros((0, 2))
            for f in P["frames"]]


def wedge(pts, x, y, half=10.0):
    if not len(pts):
        return 0
    az, r = math.atan2(y, x), math.hypot(x, y)
    da = np.abs((np.arctan2(pts[:, 1], pts[:, 0]) - az + np.pi) % (2 * np.pi) - np.pi)
    return int(((da <= math.radians(half)) & (np.hypot(pts[:, 0], pts[:, 1]) < r + 10)).sum())


def step_xy(d, L, a, c):
    """Vị trí hộp a đưa sang hệ của frame chứa hộp c (bù chuyển động xe), None nếu không liền kề."""
    fa, fc = int(L["frame"][a]), int(L["frame"][c])
    if fc != fa + 1 or d["ego"][fc] is None:
        return None
    return d["ego"][fc] @ np.array([L["box"][a][0], L["box"][a][1], 1.0])


def run(pack):
    seqs = {s: load_seq(s, pack) for s in SEQS}
    by_cls = defaultdict(list)
    for d in seqs.values():
        L = d["labels"]
        for i in range(len(L["id"])):
            if d["support"].get(("label", int(L["frame"][i]), int(L["id"][i])), (0,))[0] >= 20:
                by_cls[int(L["cls"][i])].append(L["box"][i][3:6])
    med = {c: np.median(np.array(v), 0) for c, v in by_cls.items()}
    tight = {c for c, v in by_cls.items() if np.percentile(np.array(v)[:, 0], 90) / np.percentile(np.array(v)[:, 0], 10) <= 1.4}
    out = []
    for s, d in seqs.items():
        L = d["labels"]
        pts = bev(pack, s)
        tracks = _track_rows(L)
        jumps = defaultdict(list)
        for t, rows in tracks.items():
            fr = [int(L["frame"][r]) for r in rows]
            npts = [d["support"].get(("label", f, t), (0,))[0] for f in fr]
            lwh = L["box"][rows][:, 3:6]
            m = np.median(lwh, 0)
            c = int(np.bincount(L["cls"][rows]).argmax())
            span = f"f{fr[0]}–{fr[-1]}"
            if len(rows) >= 3 and max(npts) == 0:
                w = [wedge(pts[f], L["box"][r][0], L["box"][r][1]) for r, f in zip(rows, fr)]
                if min(w) >= 50 and (lwh.max(0) / lwh.min(0)).max() <= 1.01:
                    out.append((s, t, "ma", span, f"0 điểm ở {len(rows)} frame, ô trước hộp ≥ {min(w)} điểm BEV, hộp không đổi"))
            if c in tight and len(rows) >= 3 and (m / med[c]).min() >= 1.15:
                out.append((s, t, "phong_to", span, f"kích thước {m.round(2).tolist()} = {(m / med[c]).round(2).tolist()}× trung vị class {c}"))
            if len(rows) >= 3 and c in med:
                dist = {k: float(np.abs(np.log(m / v)).sum()) for k, v in med.items()}
                best = min(dist, key=dist.get)
                if best != c and dist[c] - dist[best] > 0.8:
                    out.append((s, t, "sai_class", span, f"class {c} nhưng kích thước {m.round(2).tolist()} gần class {best}"))
            heads, vel = {}, {}
            for a, b in zip(rows[:-1], rows[1:]):
                p = step_xy(d, L, a, b)
                if p is None:
                    continue
                fb = int(L["frame"][b])
                v = np.array([L["box"][b][0] - p[0], L["box"][b][1] - p[1]])
                dt = (d["ts"][fb] - d["ts"][int(L["frame"][a])]) / 1000.0
                if np.hypot(*v) / dt >= 2.5:
                    heads[fb] = math.atan2(v[1], v[0])
                pred = p[:2] + vel[fb - 1] if fb - 1 in vel else None
                if pred is not None and np.hypot(*(L["box"][b][:2] - pred)) >= 2.5:
                    jumps[fb].append((t, pred, L["box"][b][:2].copy()))
                vel[fb] = v
            dev = {}
            for r, f in zip(rows, fr):
                h = heads.get(f, heads.get(f + 1))
                if h is not None:
                    dev[f] = abs(math.degrees(float(wrap(L["box"][r][6] - h))))
            bad = sorted(f for f, v in dev.items() if v > 150)
            run_ok = any(f + 1 in bad for f in bad)
            if run_ok and len(dev) - len(bad) >= 1:
                out.append((s, t, "lat_huong", f"f{bad[0]}–{bad[-1]}", f"{len(bad)} frame ngược hướng di chuyển, {len(dev) - len(bad)} frame đúng"))
        for f, js in jumps.items():
            for i in range(len(js)):
                for j in range(i + 1, len(js)):
                    (ta, pa, qa), (tb, pb, qb) = js[i], js[j]
                    if np.hypot(*(qa - pb)) < 2.0 and np.hypot(*(qb - pa)) < 2.0:
                        out.append((s, f"{ta}/{tb}", "hoan_doi", f"f{f}", "hai track nhảy vào chỗ của nhau"))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", help="thư mục student_pack (mặc định tự tìm)")
    ap.add_argument("--csv", help="ghi cảnh báo ra tệp CSV")
    a = ap.parse_args()
    t0 = time.time()
    out = run(find_pack(a.pack))
    dt = time.time() - t0
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["seq", "track", "kiem", "frame", "bang_chung"])
            w.writerows(out)
    for r in out:
        print(" | ".join(map(str, r)))
    cnt = defaultdict(int)
    for r in out:
        cnt[r[2]] += 1
    print(f"{len(out)} cảnh báo ({', '.join(f'{k} {v}' for k, v in sorted(cnt.items()))}) trong {dt:.1f} s")


if __name__ == "__main__":
    main()
