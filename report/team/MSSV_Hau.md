# Báo cáo cá nhân · Day 28

- MSSV: (điền MSSV)
- Họ và tên: Hậu (điền đủ họ tên)
- Mã nhóm và vai trò: HELLOWORLD · P5 Điều phối (cả buổi)

## Việc đã thực hiện

- Giữ giờ theo các mốc phút 10, 30, 45, 90, 110 và 135; kiểm tên và đường dẫn tệp theo bảng trong `SUBMISSION.md` trước mỗi
  commit; giữ quy tắc dữ liệu: `student_pack/` không vào Git, không có ảnh BEV hay bản đồ nhiệt trong slide và báo cáo.
- Kiểm `git diff --cached --name-only` trước commit `fixes-d28` và `nop-d28`.
- T4: phân loại episode 33–40 (3 PRC, 3 SNS, 2 MDL) và phản biện chéo 5 episode của Minh (1–5).

## Kiểm chứng và điều đã học

Kết quả đã kiểm: 5 episode PRC của mẫu đều nằm trong cửa sổ sequence_03 f22–30, nơi nhãn lệch một frame. Tôi kiểm bằng cách so
nhãn frame f với dự đoán v1 ở frame f và f+1: ở f22 recall là 0,06 so với 0,89, và từ f22 đến f30 lần nào khớp với f+1 cũng tốt
hơn (0,83–1,00). Từ f31 trở đi thì ngược lại: khớp với chính frame f đạt 0,92–1,00, còn với f+1 chỉ 0,00–0,17.

Điều đã học: một episode `miss` với 0 điểm trong hộp có thể là ba nguyên nhân khác nhau. Nếu cả cung phía trước hộp mất điểm thì
là cảm biến (SNS). Nếu vùng xung quanh vẫn có điểm và hộp không đổi suốt track thì là nhãn ma (LBL). Nếu nhãn khớp với frame bên
cạnh thì là lệch frame (PRC). Phép đo ô ±10° quanh hộp là thứ tách được ba trường hợp này.
