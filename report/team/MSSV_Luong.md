# Báo cáo cá nhân · Day 28

- MSSV: (điền MSSV)
- Họ và tên: Lương (điền đủ họ tên)
- Mã nhóm và vai trò: HELLOWORLD · P4 Trưởng báo cáo (dẫn T6)

## Việc đã thực hiện

- T6: viết `report/team/group_report.md`, `ket-qua/decision.md` và 5 slide `ket-qua/present.pdf`. Chọn trọng số cho recall có
  trọng số (class 5 = 3, class 4 = 2, còn lại = 1) và tính cho cả v1 lẫn v2.
- Viết phần quy chênh lệch recall theo nguyên nhân bằng cách so cùng hộp, cùng frame giữa hai bản, và ghi rõ giới hạn của mẫu 40
  episode.
- T4: phân loại episode 25–32 (3 MDL, 2 PRC, 2 LBL, 1 SNS) và phản biện chéo 5 episode của Hậu (33–37).

## Kiểm chứng và điều đã học

Kết quả đã kiểm: recall có trọng số v1 = 7672/9180 = 83,6%, v2 = 6993/9180 = 76,2%, giảm 7,40 điểm so với 3,59 điểm khi không
trọng số. Tôi kiểm lại bằng cách cộng tay theo class: v1 khớp 441 hộp class 5 và 1107 hộp class 4, nên tử số là
(3808 + 202 + 125) + 2 × 1107 + 3 × 441 = 7672, mẫu số (4597 + 222 + 155) + 2 × 1320 + 3 × 522 = 9180.

Điều đã học: không thể lấy tỉ lệ 21/7/7/5 của mẫu để chia 3,59 điểm theo nguyên nhân, vì mẫu ưu tiên episode id/cls/yaw/size.
Cách quy đúng là so cùng hộp giữa hai bản: v2 mất 245 hộp và không lấy thêm hộp nào, nên phần chênh lệch nằm ở mô hình dù nhãn
có lỗi thật.
