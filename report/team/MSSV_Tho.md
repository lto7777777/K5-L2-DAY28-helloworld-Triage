# Báo cáo cá nhân · Day 28

- MSSV: (điền MSSV)
- Họ và tên: Thọ (điền đủ họ tên)
- Mã nhóm và vai trò: HELLOWORLD · P3 Trưởng sửa nhãn (dẫn T5)

## Việc đã thực hiện

- T5: chọn và kiểm 30 thao tác trong `ket-qua/fixes.csv`: 6 `delete_label` (nhãn ma), 6 `set_size` (track phóng to), 3
  `set_class`, 8 `split`/`merge` cho 2 cặp hoán đổi ID, 7 `set_yaw`. Căn cứ từng dòng ghi trong `report/team/group_report.md`.
- Đo kích thước mới từ điểm LiDAR, không từ dự đoán: độ trải của đám điểm BEV dọc và ngang hộp, nhân hệ số hiệu chỉnh 1,027 (dài)
  và 1,068 (rộng) đo trên 186 track class 1 bình thường.
- T4: phân loại episode 17–24 (4 MDL, 3 LBL, 1 SNS) và phản biện chéo 5 episode của Lương (25–29).

## Kiểm chứng và điều đã học

Kết quả đã kiểm: 30/30 dòng hợp lệ theo chính bộ kiểm của `error_triage.html`, và ID mới sau mỗi `split` đúng như dự tính (30016,
30017, 30020, 30021) nên các dòng `merge` phía sau trỏ đúng track. Sau đó tôi áp 30 thao tác lên nhãn bằng một đoạn script riêng:
còn 6786 hộp, TP của v1 không đổi, số hộp lệch kích thước quá 1,3× so với dự đoán khớp giảm 24 → 0, IDSW v1 giảm 49 → 45.

Điều đã học: 30 thao tác hết rất nhanh nếu sửa theo frame. Một lần `set_size` sửa cả track 5–7 frame, nhưng sửa hướng lật phải
làm từng frame (7 thao tác cho 2 track), nên nhóm phải bỏ lại 3 track lật hướng (15 frame) và ghi thành khuyến nghị.
