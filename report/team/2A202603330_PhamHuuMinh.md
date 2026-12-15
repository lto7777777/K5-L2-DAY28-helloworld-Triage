# Báo cáo cá nhân · Day 28

- MSSV: 2A202603330
- Họ và tên: Phạm Hữu Minh
- Mã nhóm và vai trò: HELLOWORLD · P1 Trưởng đánh giá (dẫn T2–T3)

## Việc đã thực hiện

- T2: chạy `python -m evalkit --metrics all` cho v1 và v2, rồi so từng ô với `model_report.json`. Kết quả nằm trong
  `ket-qua/metrics_repro.md`. Ngoài giao thức công bố, tôi đổi từng yếu tố một: IoU 0,1 / 0,5 / 0,7, `--consecutive-idsw`, và
  khớp xét class (tự viết `match_class_aware` dựa trên `evalkit.core.match_boxes`).
- T3: cắt recall theo khoảng cách, class, số điểm, vị trí trong sequence, gần khoảng đứt và năm lát nhóm tự chọn, ghi vào
  `ket-qua/slices.md`. Tôi thêm cột “mất” (hộp v1 khớp mà v2 bỏ sót) để nhóm so cùng hộp giữa hai bản.
- T4: phân loại episode 1–8 của mẫu (6 MDL, 2 LBL), phản biện chéo 5 episode của Lực (9–13).

## Kiểm chứng và điều đã học

Kết quả đã kiểm: số của nhóm trùng số công bố ở cả 60 ô (5 sequence và số gộp, 2 bản, TP / số nhãn / số dự đoán / IDSW / Frag).
Tôi kiểm theo hai đường: so tự động từng khóa trong `model_report.json`, và chạy lại bảng in của evalkit rồi đọc tay số gộp
(v1 5683/6816, v2 5438/6816).

Điều đã học: khớp số công bố chưa có nghĩa là đồng ý với kết luận công bố. Số gộp −3,59 điểm đúng, nhưng khi cắt theo class thì
class 5 giảm 40,2 điểm còn phần còn lại chỉ giảm 0,56 điểm. Nếu chỉ tái lập số gộp, nhóm đã bỏ lỡ lỗi chính của v2.
