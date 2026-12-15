# Tái lập số liệu — Nhóm hello world (mã HELLOWORLD)

Người giữ: Minh (P1, Trưởng đánh giá). Lệnh đã chạy từ gốc repo, gói `student_pack/` coach phát:

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --v1 --iou 0.5      # và 0.1, 0.7, cả v1 lẫn v2
python -m evalkit --metrics all --consecutive-idsw  # và --v1
```

Matching xét class không có sẵn trong evalkit; nhóm viết thêm hàm `match_class_aware` (vẫn tham lam theo IoU, chỉ cho phép cặp cùng class) dựa trên `evalkit.core.match_boxes`.

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0,0 điểm | 5683 / 6816 | Không chênh: TP, số hộp nhãn và số hộp dự đoán trùng từng con số với `model_report.json` |
| Recall | v2 | 79,8% | 79,8% | 0,0 điểm | 5438 / 6816 | Không chênh: TP, số hộp nhãn và số hộp dự đoán trùng từng con số với `model_report.json` |
| Precision | v1 | 96,8% | 96,8% | 0,0 điểm | 5683 / 5869 | Không chênh: TP, số hộp nhãn và số hộp dự đoán trùng từng con số với `model_report.json` |
| Precision | v2 | 95,9% | 95,9% | 0,0 điểm | 5438 / 5673 | Không chênh: TP, số hộp nhãn và số hộp dự đoán trùng từng con số với `model_report.json` |
| IDSW | v1 | 49 | 49 | 0 | 49 sự kiện | Không chênh; đếm trên mỗi track nhãn mỗi lần pred ID của lần khớp khác lần khớp trước, kể cả cách quãng |
| IDSW | v2 | 94 | 94 | 0 | 94 sự kiện | Không chênh; đếm trên mỗi track nhãn mỗi lần pred ID của lần khớp khác lần khớp trước, kể cả cách quãng |
| Frag | v1 | 207 | 207 | 0 | 207 sự kiện | Không chênh; cộng (số đoạn khớp liên tiếp − 1) trên các track nhãn |
| Frag | v2 | 225 | 225 | 0 | 225 sự kiện | Không chênh; cộng (số đoạn khớp liên tiếp − 1) trên các track nhãn |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. Cả 60 ô (5 sequence và số gộp, 2 bản, TP / số nhãn / số dự đoán / IDSW / Frag) trùng với `model_report.json`, nên giao thức nhóm dùng giống giao thức đội mô hình.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% (1431/1662) | 98,7% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% (987/1079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% (869/1155) | 86,4% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% (1110/1422) | 98,7% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% (1286/1498) | 98,8% (1286/1301) | 9 | 41 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% (1350/1662) | 98,0% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% (931/1079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% (825/1155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% (1071/1422) | 97,5% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% (1261/1498) | 98,1% (1261/1286) | 16 | 43 |

## Giao thức đã kiểm

- Ngưỡng IoU: BEV IoU ≥ 0,3 (mặc định của evalkit, đúng `protocol.iou_bev` trong `model_report.json`).
- Cách khớp: tham lam theo IoU giảm dần trong từng frame, mỗi hộp chỉ khớp một lần.
- Có xét class không: không (class-agnostic), như đội mô hình công bố.
- Cách gộp sequence: cộng tử số và mẫu số của 5 sequence rồi mới chia.
- Không có số nào lệch công bố. Để biết kết luận có nhạy với giao thức không, nhóm đổi đúng một yếu tố mỗi lần:

| Biến thể (đổi một yếu tố) | Recall v1 | Recall v2 | Δ recall | Precision v1 | Precision v2 | IDSW v1 → v2 | Frag v1 → v2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Giao thức công bố (IoU 0,3) | 83,4% (5683/6816) | 79,8% (5438/6816) | -3,59 điểm | 96,8% (5683/5869) | 95,9% (5438/5673) | 49 → 94 | 207 → 225 |
| IoU 0,1 | 83,7% (5704/6816) | 80,1% (5459/6816) | -3,59 điểm | 97,2% (5704/5869) | 96,2% (5459/5673) | 51 → 96 | 204 → 222 |
| IoU 0,5 | 82,1% (5598/6816) | 78,6% (5359/6816) | -3,51 điểm | 95,4% (5598/5869) | 94,5% (5359/5673) | 48 → 92 | 221 → 233 |
| IoU 0,7 | 70,3% (4792/6816) | 66,2% (4509/6816) | -4,15 điểm | 81,6% (4792/5869) | 79,5% (4509/5673) | 47 → 87 | 345 → 329 |
| `--consecutive-idsw` (chỉ đếm khi lần khớp trước ở frame liền kề) | 83,4% (5683/6816) | 79,8% (5438/6816) | -3,59 điểm | 96,8% (5683/5869) | 95,9% (5438/5673) | 27 → 51 | 207 → 225 |
| Khớp xét class | 83,1% (5665/6816) | 78,9% (5380/6816) | -4,18 điểm | 96,5% (5665/5869) | 94,8% (5380/5673) | 29 → 78 | 207 → 223 |

Đọc kết quả:

- Mức giảm recall gần như không đổi theo ngưỡng (−3,59 điểm ở IoU 0,1 và 0,3; −3,51 ở 0,5; −4,15 ở 0,7), nên nó không phải hệ quả của việc chọn ngưỡng 0,3. Ở IoU 0,7 recall cả hai bản tụt khoảng 13 điểm và Frag tăng mạnh: nhiều hộp chỉ khớp lỏng ở 0,3. Nhóm vẫn dùng 0,3 để so với công bố.
- Đếm IDSW chỉ khi frame liền kề làm cả hai bản giảm khoảng một nửa (27 và 51), nhưng v2 vẫn gần gấp đôi v1, nên mức tăng IDSW không do cách đếm.
- Khớp xét class làm recall v2 giảm thêm 58 hộp (v1 chỉ 18), nên giao thức class-agnostic đang che bớt lỗi nhầm class của v2. IDSW khi xét class còn 29 và 78. Phần chênh nằm ở các cặp hộp trùng class 1 và class 2 trên cùng một vật (27 cặp trong nhãn, 25 ở sequence_01), nơi khớp không xét class nhảy qua lại giữa hai hộp.
