# Tính năng CVAT cần có — Nhóm hello world (nâng cao, tùy chọn)

Mỗi tính năng gắn với một vấn đề nhóm gặp trong buổi hôm nay. Số liệu lấy từ `metrics_repro.md`, `slices.md`, `triage.json` và
`fixes.csv` của nhóm.

| # | Vấn đề (sequence / track / episode, kèm số) | Hành vi mong muốn | Ưu tiên và lý do | Đo trước / sau bằng gì |
| --- | --- | --- | --- | --- |
| 1 | Nhãn ma: 6 track (seq01 ×2, seq04 ×3, seq05 ×1), mỗi track 5 frame có 0 điểm trong hộp dù ô phía trước hộp có ít nhất 98–229 điểm, ví dụ episode `04-miss-L1201-8` | Khi bấm “Finish job”, CVAT đếm số điểm trong mọi hộp cuboid; track có ≥ 3 frame liền 0 điểm trong khi vùng xung quanh có điểm bị đánh dấu đỏ trong danh sách track, người gán phải xác nhận hoặc xóa trước khi đóng | 1: lỗi rẻ nhất để bắt (một phép đếm điểm), làm sai cả recall lẫn precision của mọi mô hình đánh giá trên nhãn đó | Số nhãn ma còn lại khi đóng job (hôm nay 6 → 0 sau khi sửa tay); số phút rà một sequence |
| 2 | Kích thước track phóng to: 6 track class 1 lớn hơn đám điểm 1,30–1,38× cả về dài lẫn rộng (fixes.csv dòng 7–12) | Bảng “sức khỏe track” cạnh danh sách track: kích thước trung vị của track, tỉ lệ so với trung vị class (chỉ class có kích thước hẹp), đổi màu khi ≥ 1,15× ở cả ba chiều; nút “khóa kích thước cho cả track” | 2: lỗi hệ thống, một lần sửa ăn cả track; gián tiếp làm IoU của mọi dự đoán đúng bị thấp đi | Số track bị đánh dấu; IoU trung vị giữa nhãn và đám điểm trước/sau |
| 3 | Hướng lật 180°: 5 track (22 frame), ví dụ `05-yaw-L1426-32` lật ở f32–34 trong khi tâm hộp vẫn đi về −90° | Vẽ mũi tên hướng di chuyển (từ tâm hộp bù chuyển động xe) cạnh mũi tên hướng hộp; cảnh báo khi hai mũi tên ngược nhau ≥ 2 frame liền; phím tắt “lật 180° cho các frame đã chọn” | 3: mỗi frame phải sửa riêng (tốn 7/30 thao tác hôm nay), nên công cụ hàng loạt tiết kiệm nhiều nhất | Số frame lật còn lại; số thao tác cần để sửa một track |
| 4 | Hoán đổi ID giữa hai track: seq01 1324/1329 ở f38, seq05 1423/1427 ở f33 (episode `01-id-P20210-38`, `01-id-L1329-38`); sửa mất 8/30 thao tác split + merge | Khi hai track cùng lệch khỏi vị trí dự báo theo vận tốc ở cùng frame và rơi vào chỗ của nhau, CVAT gợi ý “đổi ID từ frame này”, một cú bấm thay cho 4 thao tác | 4: ít gặp hơn nhưng phá IDSW của mọi tracker được đánh giá | Số cặp hoán đổi còn lại; số thao tác cho mỗi lần sửa (4 → 1) |
| 5 | Lệch frame giữa nhãn và dữ liệu: sequence_03 f22–30 (118 hộp, chỉ 9 khớp ở cả hai bản) ngay sau khoảng đứt f21 | Khi nhập nhãn, CVAT so nhãn frame f với điểm LiDAR frame f−1, f, f+1 (số điểm trong hộp); nếu f±1 khớp tốt hơn rõ rệt trên nhiều track cùng lúc thì báo “có thể lệch frame” và cho dời cả đoạn | 5: hiếm nhưng làm hỏng cả một đoạn; hiện không có thao tác nào sửa được | Recall nhãn-f so với điểm frame f; số đoạn lệch phát hiện được |
| 6 | Đợt mất điểm theo cung: 409 hộp 0 điểm trong 4 sequence (seq01 f48–54, seq03 f38–50, seq04 f10–13 và f20–24, seq05 f42–49) | Thanh thời gian của job tô màu các frame có cung ±10° không còn điểm; hộp trong cung đó được gắn cờ “không đánh giá” thay vì bị tính là bỏ sót | 6: không phải lỗi người gán, nhưng làm sai số đánh giá mô hình | Số hộp “không đánh giá” được tách ra; recall có và không có các frame đó |

## Tính năng đã làm

- Tên tính năng: kiểm nhãn trước khi đóng job (`src/tinh-nang/kiem_nhan.py`), làm phần kiểm của tính năng 1–4 ở trên. Công cụ chỉ
  đọc nhãn, số điểm LiDAR, điểm BEV và chuyển động xe, không cần dự đoán mô hình, nên dùng được như một bước kiểm trước khi đóng
  job CVAT. Năm phép kiểm: nhãn ma, kích thước phóng to, class không khớp kích thước, hướng lật một đoạn, hoán đổi ID.
- Cách chạy (tối đa 5 dòng):

```
python src/tinh-nang/kiem_nhan.py
python src/tinh-nang/kiem_nhan.py --csv canh_bao.csv
```

- Một con số cho thấy tác dụng: trên gói hôm nay, công cụ đưa ra 38 cảnh báo trong 0,2 s và bắt được 21/22 lỗi nhãn nhóm đã xác
  nhận bằng tay (6/6 nhãn ma, 6/6 track phóng to, 3/3 track sai class, 4/5 track lật hướng, 2/2 cặp hoán đổi). 21/38 cảnh báo
  (55%) trùng lỗi đã xác nhận. 17 cảnh báo còn lại cần người xem: 6 track class 2 dài 9,8–10,6 m mà v1 và v2 cũng gán class 2,
  9 đoạn lật hướng mà dự đoán cũng lật theo, 2 xe class 1 cỡ lớn.
- Chưa làm được: không bắt được track lật hướng cả track (không có frame nào đúng để so, seq01/1121); không kiểm được lệch frame
  (tính năng 5) và đợt mất điểm (tính năng 6); chưa nối vào CVAT, mới chạy trên gói của lớp. Trình diễn trực tiếp ≤ 2 phút trong
  buổi trình bày.
