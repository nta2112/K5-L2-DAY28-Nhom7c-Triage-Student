# Báo cáo cá nhân · Day 28

- MSSV: 2A202603126
- Họ và tên: Đinh Trường Phong
- Mã nhóm và vai trò: `NHOM7C` — P3 Trưởng sửa nhãn (kiêm P5 Điều phối)

## Việc đã thực hiện

- **T1 & P5 (Điều phối):** Giải nén `student_pack.zip` vào `student_pack/`, kiểm tra `check_setup.py` đạt trạng thái `Sẵn sàng.` và giữ dữ liệu nhạy cảm ngoài Git (`.gitignore`). Theo dõi mốc nộp `fixes-d28` (phút 110) và quy trình kiểm tra trước commit.
- **T4 (Phân loại mẫu 40 episode — `sequence_01` & phản biện chéo `sequence_03`):**
  - Hoàn thành phân loại đủ 7/7 episode được phân công ở `sequence_01` (4 `MDL`, 2 `SNS`/`MDL` trên cùng track `L1106`, 1 `LBL` hộp ảo) trong [ket-qua/triage_phong_seq01.json](../../ket-qua/triage_phong_seq01.json) (đúng định dạng mảng để P2 nhập thẳng vào `error_triage.html`) và cập nhật bảng bằng chứng số tại [report/team/t4_assignment.md](t4_assignment.md).
  - Thực hiện phản biện chéo 6 episode `sequence_03` của An tại [report/team/t4_assignment.md](t4_assignment.md) (đồng ý 4/6, đề xuất sửa 2/6 từ `SNS` sang `PRC` cho `03-miss-L1297-23` và `03-fp-P20131-27` kèm số liệu lệch +1 frame đoạn `f22–30`).
- **T5 (Sửa nhãn có bằng chứng — 30 thao tác):**
  - Lập và kiểm định [ket-qua/fixes.csv](../../ket-qua/fixes.csv) gồm đủ 30/30 thao tác sửa nhãn dựa thuần túy trên điểm LiDAR, mật độ điểm BEV và động học liên frame (9 `delete_label`, 6 `set_size`, 3 `set_class`, 1 `split`, 1 `merge`, 10 `set_yaw`), tuyệt đối không sửa theo dự đoán v2.
  - Điền mục `## Căn cứ sửa nhãn` và khuyến nghị phần còn lại ngoài hạn mức 30 thao tác trong [report/team/group_report.md](group_report.md).
- **Phần nâng cao (+10 điểm):**
  - Tổng hợp 5 yêu cầu tính năng cho CVAT kèm số liệu thực chứng tại [ket-qua/cvat_features.md](../../ket-qua/cvat_features.md).
  - Xây dựng công cụ kiểm định nhãn độc lập `Pre-export CVAT 3D Label Linter` tại [src/tinh-nang/cvat_label_lint.py](../../src/tinh-nang/cvat_label_lint.py).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm và cách kiểm:**
  - Chạy kiểm định tuần tự toàn bộ 30/30 dòng của `ket-qua/fixes.csv` theo đúng logic `checkFixRows` của `error_triage.html` trên dữ liệu `student_pack/`: đạt **30/30 dòng hợp lệ, 0 lỗi**.
  - Chạy `cvat_label_lint.py --self-test` (đạt 6/6 quy tắc trên dữ liệu tổng hợp) và quét toàn bộ 5 sequence thực hành (**1.763 track, 6.816 hộp nhãn**) trong **0,59 giây**, phát hiện **61 cảnh báo** hoàn toàn không dùng đến dự đoán v1/v2, bắt trúng toàn bộ các track lỗi đã đưa vào `fixes.csv` và phát hiện chính xác đoạn lệch +1 frame ở `sequence_03 f22–30` (tỷ số khớp điểm LiDAR trung vị `7,9×`).
- **Điều đã học:**
  - Không thể gán nguyên nhân gốc hàng loạt theo loại episode hay thậm chí theo track: ngay trên cùng một track `L1106` ở `sequence_01`, episode `01-id-L1106-26` là lỗi tracker `v2` (**MDL**, 89 điểm LiDAR, `v1` không đổi ID), còn `01-id-L1106-55` lại bắt nguồn từ mất điểm LiDAR toàn cung góc `60°–120°` ở `f40–54` (**SNS**, cả `v1` lẫn `v2` đều mất dấu và đổi ID).
  - Phản biện chéo bằng kiểm tra đối chiếu liên frame (`match(f)` vs `match(f+1)`) giúp tách bạch lỗi quy trình (`PRC`, lệch frame sau khoảng đứt) khỏi lỗi cảm biến (`SNS`), và mọi thao tác sửa nhãn (`fixes.csv`) phải bắt nguồn từ LiDAR và động học vật lý chứ không bao giờ từ việc khớp mô hình `v2`.
