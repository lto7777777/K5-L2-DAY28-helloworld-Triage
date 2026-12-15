# Báo cáo cá nhân · Day 28

- MSSV: (điền MSSV)
- Họ và tên: Lực (điền đủ họ tên)
- Mã nhóm và vai trò: HELLOWORLD · P2 Trưởng phân loại (dẫn T4)

## Việc đã thực hiện

- T4: chia 40 episode của mẫu cho 5 người (mỗi người 8), rồi hợp nhất các phần vào `ket-qua/triage.json`. Tôi kiểm đủ 40/40 mục
  có mã, 40/40 bằng chứng có số, và `ket-qua/sample40.json` trùng mẫu mà `error_triage.html` hiện cho mã HELLOWORLD.
- Tự phân loại episode 9–16 (6 MDL, 2 SNS) và phản biện chéo 5 episode của Thọ (17–21).
- Đặt luật chung cho nhóm trước khi gán: so v1 với v2 trên cùng hộp nhãn trước, rồi mới xét nhãn, cảm biến và quy trình.

## Kiểm chứng và điều đã học

Kết quả đã kiểm: mẫu 40 episode lấy bằng `python -m evalkit --sample HELLOWORLD` trùng từng mã và đúng thứ tự với hàm lấy mẫu
của `error_triage.html` (cùng 1009 episode). Tôi kiểm bằng cách chạy chính hàm JavaScript của công cụ trên cùng dữ liệu rồi so
hai danh sách.

Điều đã học: cùng một loại episode có thể có nguyên nhân khác nhau. Trong 20 episode `id` của mẫu, 13 là MDL (v2 đổi ID còn v1
giữ ID), 4 là LBL (nhãn hoán đổi hoặc trùng hộp, v1 cũng đổi ID y hệt) và 3 là SNS (track mất điểm vài frame nên cả hai bản bắt
lại với ID mới). Nếu gán cả loại `id` là MDL, nhóm đã sai 7/20.
