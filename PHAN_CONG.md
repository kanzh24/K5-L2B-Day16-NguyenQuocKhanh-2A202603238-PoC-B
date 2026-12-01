# Phân công công việc nhóm (Day 16 · Đề B — Phương án 1)

## Phạm vi & cấu hình thử nghiệm

- **Chủ đề:** Xe máy chở từ 3 người trở lên (*triple riding*) trong giao thông đô thị Nam Á (Dhaka).
- **Nguồn dữ liệu:** [Traffic Rule Violation Detection Dataset in Dhaka Urban Traffic Environment (Mendeley `ycv2mbph4b/1`)](https://data.mendeley.com/datasets/ycv2mbph4b/1).
- **Giấy phép:** `CC BY-NC 4.0`.
- **Quy ước kho (`pool`):** Chỉ sử dụng toàn bộ phần ảnh **Raw (~1.100 ảnh)** làm `pool`; **không** sử dụng phần Augmented và **không** dùng file nhãn COCO (`Trippling`) làm đầu vào tìm kiếm.
- **Đơn vị đánh giá (`evaluation_unit`):** `image`
- **Số lượng kiểm tra (`K`):** `20`

---

## Bảng tóm tắt phân công

| Thành viên | Vai trò | Nhiệm vụ chính | Sản phẩm bàn giao |
| :--- | :--- | :--- | :--- |
| **Đoàn Quang Minh - 2A202603228** (TV1) | Data & Protocol | Tải dữ liệu Raw, chốt tiêu chí xác minh, kiểm bản quyền & điền metadata | `submission.json`, `data_manifest.csv`, mục *Dữ liệu và quyền sử dụng* (`README.md`) |
| **Nguyễn Quốc Khánh - 2A202603238** (TV2) | ML / Pipeline | Dựng & chạy notebook Colab (`baseline` & `proposed`), xuất lưới ảnh Top-20 & khung CSV, demo code | Notebook Colab, lưới ảnh Top-20, khung `evidence/selected.csv`, `checksum` SHA-256, mục *Cài đặt và chạy lại* (`README.md`) |
| **Nguyễn Quốc Việt - 2A202603224** (TV3) | Eval & Report | Đọc tài liệu kỹ thuật, chấm thủ công Top-20, tính `precision@20`, phân tích ca sai & tổng hợp báo cáo | `evidence/selected.csv` hoàn chỉnh, các mục *Vấn đề và nghiên cứu*, *Đối chứng và kết quả*, *Phân tích lỗi và bước tiếp theo*, *Demo và đóng góp* (`README.md`) |

---

## Chi tiết công việc từng thành viên

### 1. Đoàn Quang Minh (Thành viên 1 — Data & Protocol)
- [ ] Tải riêng thư mục ảnh **Raw (~1.100 ảnh)** từ Mendeley `ycv2mbph4b/1` và đưa lên Google Drive chung để Nguyễn Quốc Khánh gắn vào Colab.
- [ ] Chốt tiêu chí xác minh (`verification_rule`) rõ ràng: thế nào là đúng `>= 3` người trên cùng 1 xe 2 bánh, và các ca loại trừ (người đi bộ đứng sau bị chồng hình, ảnh mờ không đếm chắc được).
- [ ] Điền khung `submission.json` (`group_id`, `scenario`, `verification_rule`, `split_rule`, `k=20`, `evaluation_unit="image"`).
- [ ] Kiểm tra thông tin bản quyền (`CC BY-NC 4.0`, `rights_status=allowed`, `approved_use=lab`, ngày kiểm, người kiểm) và chốt `data_manifest.csv` (kết hợp với `checksum` do Nguyễn Quốc Khánh xuất).
- [ ] Viết mục **Dữ liệu và quyền sử dụng** trong `README.md`.

### 2. Nguyễn Quốc Khánh (Thành viên 2 — ML / Pipeline)
- [ ] Dựng và chạy notebook trên Google Colab (GPU T4) gồm 2 cách tìm trên cùng kho `pool`:
  - **Baseline:** CLIP ViT-B/32 toàn ảnh với 1 prompt đơn giản → lấy Top-20.
  - **Proposed:** YOLO pretrained (COCO) gắn `person` vào từng `motorcycle` theo vị trí/chồng lấn → crop vùng xe → rerank bằng CLIP/SigLIP → lấy Top-20.
- [ ] Xuất tự động **lưới ảnh Top-20** (có đánh mã `sample_id`) để Nguyễn Quốc Việt chấm mắt nhanh.
- [ ] Xuất khung `evidence/selected.csv` và tính `checksum` (SHA-256) cho từng mẫu trong `data_manifest.csv`.
- [ ] Chốt 1 ô lệnh chạy lại nhanh để demo trước lớp và viết mục **Cài đặt và chạy lại** trong `README.md`.

### 3. Nguyễn Quốc Việt (Thành viên 3 — Eval & Report)
- [ ] Đọc và tóm tắt **1–2 tài liệu kỹ thuật đáng tin cậy** (ví dụ: bài báo **CLIP** – Radford et al. 2021 về hạn chế đếm số lượng/quan hệ không gian của VLM toàn ảnh; tài liệu **YOLOv8/COCO** hoặc mô tả gốc bộ dữ liệu Dhaka trên Mendeley).
- [ ] Dựng sẵn khung bảng kết quả trong `README.md`.
- [ ] Chấm thủ công `verified` (`true`/`false`) cho toàn bộ Top-20 của cả `baseline` và `proposed` theo đúng `verification_rule` (ảnh xuất hiện ở cả 2 danh sách dùng chung 1 nhãn; ca mơ hồ hội ý nhanh với Đoàn Quang Minh).
- [ ] Điền cột `verified` vào `evidence/selected.csv` và tính **precision@20** (ghi rõ tử số và mẫu số) cho cả hai phương pháp.
- [ ] Chọn **1–2 ca sai tiêu biểu** (ví dụ: người đi bộ đứng sát sau xe bị đếm nhầm là người thứ 3) để chụp minh họa, giải thích nguyên nhân và hướng khắc phục.
- [ ] Viết các mục **Vấn đề và nghiên cứu**, **Đối chứng và kết quả**, **Phân tích lỗi và bước tiếp theo**, và tổng hợp **Demo và đóng góp** trong `README.md`.

---

## Luồng phối hợp song song (~35–40 phút)

1. **Phút 0–10:** Đoàn Quang Minh tải Raw lên Drive & chốt `verification_rule` | Nguyễn Quốc Khánh tạo notebook Colab | Nguyễn Quốc Việt viết mục *Vấn đề và nghiên cứu*.
2. **Phút 10–15:** Nguyễn Quốc Khánh chạy `baseline` + `proposed` (~1–2 phút trên GPU T4) → xuất lưới ảnh Top-20 & khung CSV.
3. **Phút 15–25:** Nguyễn Quốc Việt chấm thủ công Top-20 (Đoàn Quang Minh đối chiếu ca mơ hồ) → điền `evidence/selected.csv` & tính `precision@20`.
4. **Phút 25–40:** Đoàn Quang Minh chốt `data_manifest.csv` + `submission.json` (`status: completed`) | Nguyễn Quốc Khánh & Nguyễn Quốc Việt hoàn thiện `README.md` + kiểm tra link nộp.
