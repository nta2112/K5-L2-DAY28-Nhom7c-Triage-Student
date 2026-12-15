# Cắt lát — Nhóm 7c (NHOM7C)

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số. Lát có mẫu số dưới 30 được ghi rõ là ít mẫu. Dùng cùng điều kiện lọc hộp nhãn cho v1 và v2. Một hộp được tính vào tử số khi `lab_match >= 0`.

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- | --- |
| Khoảng cách < 10 m | khoảng cách BEV từ tâm hộp nhãn tới xe ego | 92.3% (492/533) | 91.2% (486/533) | Gần ego recall cao hơn hẳn; suy giảm v1→v2 chỉ −1,1 điểm, không phải nơi gây suy giảm |
| Khoảng cách ≥ 10 m | khoảng cách BEV từ tâm hộp nhãn tới xe ego | 82.6% (5191/6283) | 78.8% (4952/6283) | Chứa 92% mẫu số; suy giảm −3,8 điểm ≈ mặt bằng chung |
| class 1 | theo cột `cls` của labels.csv | 82.8% (3808/4597) | 82.4% (3787/4597) | Class lớn nhất; gần như không đổi (−0,4 điểm) |
| class 2 | theo cột `cls` của labels.csv | 91.0% (202/222) | 91.0% (202/222) | Không đổi (ít mẫu <30 → đọc thận trọng) |
| class 3 | theo cột `cls` của labels.csv | 80.6% (125/155) | 80.6% (125/155) | Không đổi (ít mẫu <30 → đọc thận trọng) |
| class 4 | theo cột `cls` của labels.csv | 83.9% (1107/1320) | 82.8% (1093/1320) | Gần như không đổi (−1,1 điểm) |
| class 5 | theo cột `cls` của labels.csv | 84.5% (441/522) | 44.3% (231/522) | **Nguồn suy giảm**: mất 210/245 hộp khiến recall gộp giảm (≈ 86% tổng số hộp mất thêm) |
| < 8 điểm LiDAR | theo cột `n_points` với `src=label` của `support.csv` | 8.2% (73/888) | 8.0% (71/888) | **Thấp ở cả hai bản** (≈8%): hộp nhãn gần như không có điểm LiDAR thì không bản nào khớp được — khả năng do nhãn/cảm biến, không do v2 |
| ≥ 8 điểm LiDAR | theo cột `n_points` với `src=label` của `support.csv` | 94.6% (5610/5928) | 90.5% (5367/5928) | Khi có đủ điểm, v2 vẫn giảm −4,1 điểm → suy giảm không chỉ do dữ liệu thưa |
| Gần khoảng đứt (±2 frame) | trong vòng ±2 frame quanh một khoảng đứt dữ liệu | 88.5% (1127/1274) | 84.8% (1080/1274) | Recall *cao hơn* mặt bằng chung, không thấp hơn → khoảng đứt không phải nguyên nhân chính |
| Không gần khoảng đứt | ngoài vòng ±2 frame quanh mọi khoảng đứt | 82.2% (4556/5542) | 78.6% (4358/5542) | Chứa phần lớn suy giảm (−3,6 điểm) |
| Đầu sequence (frame 0–19) | vị trí trong sequence | 88.0% (2427/2758) | 83.8% (2310/2758) | Cao nhất đầu sequence, giảm dần về cuối |
| Giữa sequence (frame 20–39) | vị trí trong sequence | 83.2% (1808/2174) | 79.2% (1722/2174) | −4,0 điểm v1→v2 |
| Cuối sequence (frame 40–59) | vị trí trong sequence | 76.9% (1448/1884) | 74.6% (1406/1884) | Thấp nhất cả hai bản (−2,3 điểm) — vật ở cuối sequence thường ở xa/che nhiều hơn |

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

**class 5**: recall 84.5% (441/522) → 44.3% (231/522) — mất **210/245 hộp** (≈ 86%) của toàn bộ suy giảm recall gộp. Các class khác gần như giữ nguyên (class 1 mất 21, class 4 mất 14, class 2–3 mất 0 — đếm trực tiếp số hộp mất khớp v1→v2). Suy giảm recall được công bố 3,6 điểm **thực chất là sự cố của class 5**, không phải suy giảm đều trên mọi class. → Chuyển cho T4: episode lỗi ở class 5 cần ưu tiên phân loại (MDL bỏ sót theo class hay LBL sai class?).

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

**< 8 điểm LiDAR**: v1 8.2% (73/888), v2 8.0% (71/888). Hộp nhãn có quá ít điểm LiDAR thì *không bản nào* khớp được — recall thấp ở cả hai bản gần bằng nhau cho thấy nguyên nhân nằm ở dữ liệu/nhãn (hộp nhãn rỗng hoặc cảm biến thưa), không phải do v2. Lát này chiếm 888/6816 hộp nhãn (13%) — là "trần" phần recall không cứu được bằng mô hình.

## Phân tích theo thời gian

- Recall giảm dần theo vị trí: đầu 83.8% → giữa 79.2% → cuối 74.6% (v2). Cuối sequence thấp ở **cả hai bản** (76.9%/74.6%) — vật thường ở xa, đã rời cảnh, hoặc bị che khi xe tiến về trước.
- **Gần khoảng đứt recall lại cao hơn** mặt bằng chung (84.8% vs 78.6% ở v2): các sequence 02–05 có khoảng đứt nhưng lỗi không dồn quanh đó → PRC (quy trình/đứt dữ liệu) **không phải** nguyên nhân chính của suy giảm; vẫn phải kiểm từng episode ở T4 vì episode sát khoảng đứt có thể vẫn là PRC.
- Đối chiếu bản đồ nhiệt (thẻ 2 của `error_triage.html`): nếu lỗi class 5 thành dải dọc liên tục trên nhiều track → thiên về MDL (mô hình bỏ class); nếu lỗi tập trung ở track riêng lẻ kéo dài cả track → thiên về LBL. Kiểm ở T4.
