# Cắt lát — Nhóm hello world (mã HELLOWORLD)

Người giữ: Minh (P1). Mọi lát dùng cùng tập hộp nhãn cho v1 và v2 (6816 hộp). Một hộp nằm trong tử số khi `lab_match >= 0` theo giao thức công bố (BEV IoU ≥ 0,3, không xét class). Khoảng cách và số điểm lấy từ dòng `src=label` của `support.csv`, ghép theo frame và ID nhãn. Cột “Mất” là số hộp v1 khớp mà v2 không khớp. Trên toàn tập không có hộp nào v2 khớp mà v1 bỏ sót (0/6816).

| Lát | Recall v1 (a/b) | Recall v2 (a/b) | Δ (điểm) | Mất | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| Tất cả | 83,4% (5683/6816) | 79,8% (5438/6816) | -3,59 | 245 | Mốc so sánh |
| **Khoảng cách BEV từ tâm hộp nhãn tới xe ego** | | | | | |
| 0–10 m | 92,3% (492/533) | 91,2% (486/533) | -1,13 | 6 | Gần, gần như không suy giảm |
| 10–20 m | 89,2% (1044/1171) | 80,8% (946/1171) | -8,37 | 98 | Suy giảm lớn nhất theo khoảng cách |
| 20–30 m | 84,8% (1077/1270) | 79,1% (1004/1270) | -5,75 | 73 |  |
| 30–50 m | 83,2% (1985/2386) | 80,4% (1919/2386) | -2,77 | 66 |  |
| ≥ 50 m | 74,5% (1085/1456) | 74,4% (1083/1456) | -0,14 | 2 | Thấp ở cả hai bản; v2 không đổi |
| **Class nhãn** | | | | | |
| Class 1 | 82,8% (3808/4597) | 82,4% (3787/4597) | -0,46 | 21 | Gần như không đổi |
| Class 2 | 91,0% (202/222) | 91,0% (202/222) | +0,00 | 0 | Không đổi |
| Class 3 | 80,6% (125/155) | 80,6% (125/155) | +0,00 | 0 | Recall không đổi, nhưng v2 thu nhỏ mọi hộp class 3 (dài ×0,62) |
| Class 4 | 83,9% (1107/1320) | 82,8% (1093/1320) | -1,06 | 14 | Giảm nhẹ |
| Class 5 | 84,5% (441/522) | 44,3% (231/522) | -40,23 | 210 | **Sụp đổ: 210/245 hộp v2 mất nằm ở đây** |
| **Số điểm LiDAR trong hộp nhãn** | | | | | |
| 0 điểm | 7,1% (46/649) | 6,9% (45/649) | -0,15 | 1 | Thấp ở cả hai bản, không phải lỗi v2 |
| 1–7 điểm | 11,3% (27/239) | 10,9% (26/239) | -0,42 | 1 | Thấp ở cả hai bản |
| < 8 điểm (gộp) | 8,2% (73/888) | 8,0% (71/888) | -0,23 | 2 | 8,2% và 8,0%: cả hai bản đều không thấy |
| 8–19 điểm | 93,8% (1010/1077) | 91,5% (985/1077) | -2,32 | 25 |  |
| 20–49 điểm | 91,5% (1353/1479) | 85,3% (1262/1479) | -6,15 | 91 | v2 mất 91 hộp đủ điểm |
| ≥ 50 điểm | 96,3% (3247/3372) | 92,5% (3120/3372) | -3,77 | 127 | v2 mất 127 hộp nhiều điểm |
| **Vị trí trong sequence** | | | | | |
| Đầu (frame 0–9) | 91,1% (1230/1350) | 86,9% (1173/1350) | -4,22 | 57 |  |
| Giữa (frame 10–49) | 80,7% (3696/4579) | 77,0% (3526/4579) | -3,71 | 170 | Thấp nhất ở cả hai bản: các đợt mất điểm và lệch frame nằm giữa sequence |
| Cuối (frame 50–59) | 85,3% (757/887) | 83,3% (739/887) | -2,03 | 18 |  |
| Gần khoảng đứt (cách ≤ 1 frame, như evalkit) | 89,9% (968/1077) | 85,7% (923/1077) | -4,18 | 45 | Giảm 4,2 điểm, gần mức chung 3,6: khoảng đứt không giải thích phần v2 kém v1 |
| Không gần khoảng đứt (sequence 02–05) | 80,5% (3284/4077) | 77,6% (3165/4077) | -2,92 | 119 |  |
| **Lát nhóm tự chọn** | | | | | |
| Gần và dày: < 30 m và ≥ 50 điểm | 96,9% (2285/2359) | 91,6% (2160/2359) | -5,30 | 125 | Vật dễ thấy: v1 96,9%, v2 mất 125 hộp |
| Class 5 và gần, dày (< 30 m, ≥ 50 điểm) | 96,0% (145/151) | 27,2% (41/151) | -68,87 | 104 | **96,0% → 27,2%: v2 bỏ sót chính những người đi bộ dễ thấy nhất** |
| Mọi class trừ class 5 | 83,3% (5242/6294) | 82,7% (5207/6294) | -0,56 | 35 | **Bỏ class 5 thì v2 chỉ kém 0,56 điểm** |
| sequence_03 f22–30 (sau khoảng đứt f21) | 7,6% (9/118) | 7,6% (9/118) | +0,00 | 0 | Cả hai bản gần như mù: nhãn lệch một frame so với dữ liệu (PRC) |
| Đợt mất điểm theo cung, hộp 0 điểm | 8,1% (33/409) | 8,1% (33/409) | +0,00 | 0 | seq01 f48–54, seq03 f38–50, seq04 f10–13 và f20–24, seq05 f42–49: cung ±10° trước hộp không có điểm (SNS) |
| Ngoài cửa sổ lệch frame và mất điểm | 89,6% (5080/5669) | 85,7% (4856/5669) | -3,95 | 224 | Dữ liệu sạch hơn, mức giảm của v2 vẫn còn (-3,95 điểm) |

Bảng không có lát nào có mẫu số dưới 30, nên không lát nào phải ghi “ít mẫu”.

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

Class 5: recall giảm từ 84,5% (441/522) xuống 44,3% (231/522), tức −40,2 điểm, và chiếm 210/245 hộp v2 mất so với v1 (85,7%). Với class 5 gần và dày điểm (< 30 m, ≥ 50 điểm), mức giảm là −68,9 điểm (96,0% (145/151) → 27,2% (41/151)). Đây là lát làm đổi kết luận. Bỏ class 5 ra, recall v1 → v2 chỉ từ 83,3% (5242/6294) xuống 82,7% (5207/6294) (−0,56 điểm). Mức “giảm nhẹ 3,6 điểm” mà đội mô hình công bố thực chất là một lần sụp đổ trên một class, bị pha loãng trong số gộp. Hộp v2 mất có trung vị 50 điểm LiDAR và cách xe 22 m; 218/245 hộp có từ 20 điểm trở lên, nên đây không phải những vật khó thấy.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

- Hộp dưới 8 điểm: 8,2% (73/888) ở v1 và 8,0% (71/888) ở v2. Phần lớn trong số này là 649 hộp 0 điểm.
- Hộp 0 điểm nằm trong các đợt mất điểm theo cung: 33/409 ở cả hai bản. Trong các frame đó ô ±10° trước hộp không có điểm BEV nào, nên đây là dữ liệu cảm biến, không phải mô hình.
- sequence_03 f22–30: 9/118 ở cả hai bản. Nhãn frame f khớp với dự đoán frame f+1 (recall 0,83–1,00 thay vì 0,00–0,20), tức dòng nhãn lệch một frame ngay sau khoảng đứt f21.
- Khoảng cách ≥ 50 m: 74,5% và 74,4%, gần như không đổi.

## Phân tích theo thời gian

Nhóm đếm số hộp nhãn bị bỏ sót trong từng frame cho cả hai bản. Dưới đây chỉ ghi số tổng hợp.

- Lỗi dồn thành đợt, nhiều track cùng lúc, và trong các đợt đó v1 lỗi y hệt v2. sequence_03 f22–25 bỏ sót 33/35, 23/24, 15/16, 9/10 hộp ở cả hai bản. sequence_04 f22–24 bỏ sót 21/52, 27/55, 27/52 hộp ở v1, v2 bỏ sót thêm 1–4 hộp mỗi frame. sequence_05 f45–47 bỏ sót 22/37, 15/24, 9/16 ở cả hai bản. Hình dạng này (nhiều track, cùng frame, cả hai bản) chỉ về dữ liệu hoặc quy trình, không về v2.
- Đợt sequence_03 f22–30 bắt đầu ngay sau khoảng đứt f21 và kết thúc ở f31: tâm của 8 track nhãn cùng nhảy ở f22, và hai track nhảy ngược lại ở f31. Đó là dấu hiệu xử lý khoảng đứt làm lệch dòng nhãn đi một frame.
- Các đợt mất điểm (seq01 f48–54, seq03 f38–50, seq04 f10–13 và f20–24, seq05 f42–49) không nằm sát khoảng đứt nào. Hộp trong cung bị mất có 0 điểm dù ở gần (có hộp cách 6,8 m), rồi có lại hàng nghìn điểm khi ra khỏi đợt.
- Theo vị trí, đầu sequence giảm 91,1% → 86,9%, giữa 80,7% → 77,0%, cuối 85,3% → 83,3%. Mức giảm của v2 trải đều theo thời gian (−2 đến −4 điểm), khác với các đợt trên vốn làm cả hai bản cùng thấp. Hai hiện tượng tách được: các đợt theo thời gian giải thích vì sao recall chung thấp, còn class 5 giải thích vì sao v2 kém v1.
