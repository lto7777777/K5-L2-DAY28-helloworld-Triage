# Báo cáo gửi đội mô hình — Nhóm hello world (mã HELLOWORLD)

Một trang. Chỉ ghi số tổng hợp; không có ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast. Người viết: Lương (P4).

## Kết luận ngắn (2 câu)

Phần recall v2 giảm (−3,59 điểm) đến từ mô hình chứ không từ nhãn: trên cùng 6816 hộp nhãn, v2 mất 245 hộp mà v1 khớp, không
lấy thêm được hộp nào, và 210/245 hộp mất là class 5 (recall class 5 từ 84,5% xuống 44,3%). Nhãn có lỗi thật (lệch một frame ở
sequence_03, nhãn ma, kích thước phóng to, hướng lật, ID hoán đổi), nhưng các lỗi đó làm v1 và v2 sai như nhau nên không giải
thích được chênh lệch giữa hai bản.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = 83,4% (5683/6816), v2 = 79,8% (5438/6816). Chênh lệch = −3,59 điểm phần trăm, khớp từng con số với số công bố
và gần như không đổi khi thay ngưỡng IoU (−3,51 đến −4,15 điểm, xem `ket-qua/metrics_repro.md`).

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | 21 | 40 |
| LBL | 7 | 40 |
| SNS | 7 | 40 |
| PRC | 5 | 40 |

Cách quy phần chênh lệch: so từng hộp nhãn ở cùng frame giữa hai bản (cùng tập nhãn, cùng giao thức). Hộp v1 khớp mà v2 bỏ sót:
245; hộp v2 khớp mà v1 bỏ sót: 0. Vì nhãn, điểm LiDAR và khoảng đứt là chung cho hai bản, một lỗi nhãn, cảm biến hay quy trình
chỉ có thể làm cả hai cùng sai. Do đó toàn bộ 245 hộp, tức 3,59 điểm, thuộc về khác biệt giữa hai mô hình. Hộp mất có trung vị
50 điểm LiDAR, cách 22 m, 218/245 hộp có từ 20 điểm, nên không phải vật khó thấy.

Giới hạn: mẫu 40 episode ưu tiên 24 episode id/cls/yaw/size theo luật lấy mẫu, nên tỉ lệ 21/7/7/5 không đại diện cho 1009 episode
và không được dùng để chia 3,59 điểm theo nguyên nhân. Các lỗi LBL/SNS/PRC tìm được giải thích vì sao recall của cả hai bản thấp
(ví dụ sequence_03 f22–30 chỉ 9/118 hộp khớp ở cả hai bản), không giải thích phần v2 kém v1. Giả định còn lại: v1 và v2 được chạy
trên cùng một đầu vào; nhóm không kiểm được điều này từ gói.

## Căn cứ sửa nhãn

30 thao tác trong `ket-qua/fixes.csv`, đã kiểm bằng chính bộ kiểm của `error_triage.html` (30/30 dòng hợp lệ). Nhóm tìm lỗi bằng
cách so nhãn với v1 và v2 khi hai bản đồng ý với nhau, nhưng giá trị sửa chỉ lấy từ điểm LiDAR, chuyển động của chính track và
kích thước trung vị của nhãn, không lấy từ dự đoán.

| Dòng | Thao tác | Lý do và phép đo LiDAR |
| --- | --- | --- |
| 1–6 | `delete_label` 6 track (seq01 ×2, seq04 ×3, seq05 ×1), mỗi track 5 frame | 0 điểm trong hộp ở cả 5 frame dù cách 17–30 m; ô ±10° trước hộp vẫn có ít nhất 98–229 điểm BEV, tức cảm biến nhìn thấy hướng đó; kích thước và hướng không đổi suốt track; không dự đoán nào của v1 hay v2 chạm hộp → nhãn ma |
| 7–12 | `set_size` 6 track class 1 | Nhãn lớn hơn đám điểm 1,30–1,38× cả về dài lẫn rộng (trên 186 track class 1 bình thường, tỉ lệ nhãn/đám điểm là 1,03 và 1,07). Dài, rộng mới = độ trải điểm BEV × hiệu chỉnh đó; cao nhân cùng hệ số. Track seq05/1305 không có điểm BEV nên chia cho hệ số trung vị 1,33 của 5 track kia |
| 13–15 | `set_class` 3 track về class 1 | Cả track gán class 2 nhưng kích thước 4,19–4,44 × 1,69–1,80 m khớp trung vị class 1 (4,39×1,81×1,52), không phải class 2 (5,99×2,36×2,40) |
| 16–23 | `split` + `merge` cho 2 cặp hoán đổi ID (seq01 f38, seq05 f33) | Tại frame đó hai nhãn nhảy sang đường đi của nhau (một nhãn nhảy 10,1 m; cặp kia đổi làn x −8,3↔−4,5), trong khi hai quỹ đạo vật thể giữ nguyên hướng và bước đi |
| 24–30 | `set_yaw` 7 frame của 2 track | Hướng nhãn ngược 180° với hướng di chuyển của chính track (tâm hộp bù ego, 4,7–14,2 m mỗi frame) và với các frame còn lại của track |

Kiểm lại sau khi áp 30 thao tác: còn 6786 hộp nhãn, TP của v1 không đổi (5683), IDSW giảm 49→45 (v1) và 94→90 (v2), số hộp lệch
kích thước quá 1,3× so với dự đoán khớp giảm 24→0. Phần chất lượng nhãn khôi phục sẽ ghi khi coach trả kết quả.

Chưa sửa được, chuyển thành khuyến nghị: 3 track còn lật hướng (15 frame, hết 30 thao tác); sequence_03 f22–30 lệch một frame
(118 hộp, không có thao tác dời frame); track seq05/1137 thiếu nhãn ở f10–14 dù vật có 1117–4122 điểm (không có thao tác thêm
nhãn); 27 cặp hộp trùng class 1 và 2 trên cùng vật, 25 cặp ở sequence_01 (dự đoán cũng có cặp trùng, cần kiểm nguồn trước khi xóa).

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | MDL: v2 bỏ sót class 5 | Recall class 5: 84,5% (441/522) → 44,3% (231/522); với class 5 < 30 m và ≥ 50 điểm: 96,0% → 27,2%; 210/245 hộp mất; bỏ class 5 thì v2 chỉ kém 0,56 điểm | Không phát hành v2; tìm thay đổi về class 5 trong dữ liệu huấn luyện, ngưỡng điểm hoặc lọc theo class giữa v1 và v2 | 1 |
| 2 | MDL: tracker và đầu ra hộp của v2 | IDSW 49 → 94, trong đó 47 lần chỉ có ở v2; mọi hộp class 3 của v2 dài 0,62× nhãn (125/125, v1 1,00×); nhầm class tăng (khớp xét class làm v2 mất thêm 58 hộp, v1 18) | Sửa liên kết track và đầu kích thước class 3 trước khi đánh giá lại; báo cáo luôn kèm số xét class | 2 |
| 3 | PRC: lệch frame sau khoảng đứt | sequence_03 f22–30: nhãn frame f khớp dự đoán frame f+1 (recall 0,83–1,00 thay vì 0,00–0,20); 9/118 hộp khớp ở cả hai bản | Sửa bước ghép nhãn với dữ liệu quanh khoảng đứt; thêm kiểm timestamp và lệch frame vào pipeline | 3 |
| 4 | SNS: mất điểm theo cung | 4 sequence có đợt hộp 0 điểm trong cung không còn điểm BEV nào (seq01 f48–54, seq03 f38–50, seq04 f10–13 và f20–24, seq05 f42–49); 33/409 hộp khớp ở cả hai bản | Kiểm dữ liệu thô của cảm biến ở các frame này; loại hoặc đánh dấu các frame đó khi so mô hình | 4 |
| 5 | LBL: nhãn ma, kích thước, class, hướng, ID | 6 nhãn ma, 6 track phóng 1,33×, 3 track sai class, 5 track lật hướng (22 frame), 2 cặp hoán đổi ID; đã sửa 30 thao tác | Thêm kiểm tự động trước khi đóng job (xem `ket-qua/cvat_features.md`) | 5 |

## Recall có trọng số theo class

Trọng số: class 5 = 3, class 4 = 2, class 1–3 = 1. Lý do: class 5 và class 4 là người đi bộ và xe hai bánh (kích thước trung vị
0,76×0,80×1,70 m và 2,16×0,80×1,47 m), nhóm dễ bị tổn thương nhất khi bị bỏ sót; các loại xe cùng trọng số 1. Cùng bộ trọng số và
cùng giao thức khớp cho v1 và v2.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | 7672 | 9180 | 83,6% |
| v2 | 6993 | 9180 | 76,2% |

So với recall thường, mức giảm v1 → v2 tăng từ −3,59 lên −7,40 điểm, vì phần v2 mất dồn vào class 5. Chỉ số gộp không trọng số
làm lỗi này trông nhỏ đi một nửa. IDSW báo riêng: 49 (v1) và 94 (v2), trong đó 47 lần chỉ có ở v2.

## Quyết định: Rework mô hình v2 — điều kiện: recall class 5 của v2 ≥ 84,5% trên cùng tập nhãn, tỉ lệ dài class 3 trong khoảng 0,77–1,3 và số IDSW chỉ có ở v2 ≤ 5; giữ v1 đến khi đạt

Chi tiết trong `ket-qua/decision.md`.
