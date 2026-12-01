# Day 16 · Đề B · Tìm tình huống hiếm từ mô tả

Biến mô tả tình huống thành tiêu chí để kiểm từng kết quả tìm kiếm. So sánh hai cách tìm trên cùng kho. Đây là bài làm theo nhóm.

## Nộp bài theo 4 bước

1. Sao chép cả thư mục mẫu của đề B. Giữ nguyên tên tệp và tiêu đề cột CSV.
2. Mở `submission.json`. Điền mã nhóm vào `group_id` và cấu hình thử nghiệm vào mục `protocol`. Giữ nguyên `schema` và `track`. Đổi `status` thành `completed` nếu đã hoàn thành, hoặc `partial` nếu nộp phần đã làm. Với bài chạy lỗi, ghi bước lỗi, log và hướng sửa trong báo cáo.
3. Điền `data_manifest.csv` và các bảng trong `evidence/` rồi lưu CSV dạng UTF-8. Hoàn thành phần **Khung báo cáo nộp bài** bên dưới.
4. Chuẩn bị một link repo hoặc notebook mà người chấm có quyền xem. Đặt README, JSON và CSV cùng bài nộp. Nếu dùng notebook, đính kèm hoặc liên kết tới các tệp minh chứng từ notebook. Xem thông báo của Lab Coach về kênh nộp, thời hạn và ai cần gửi link.

## Cách làm và ghi kết quả

- Viết tình huống trong `protocol.scenario` và cách xác nhận một kết quả đúng trong `protocol.verification_rule`. Chọn `image` hoặc `clip` cho `evaluation_unit`. Dùng clip nếu tiêu chí đòi bằng chứng theo thời gian.
- Điền `evidence/selected.csv` với `method=baseline` cho cách tìm đơn giản và `method=proposed` cho cách của nhóm. Dùng cùng kho và cùng `K` (số kết quả cần kiểm mỗi cách). Đánh `rank` từ 1 đến `K` cho mỗi cách.
- Kiểm thủ công từng kết quả. Điền `verified=true` nếu đúng tình huống và `false` nếu đã kiểm và kết quả sai. Một mẫu xuất hiện ở cả hai danh sách dùng cùng kết quả xác minh.
- Tính **precision@K = số kết quả đúng trong K kết quả đầu ÷ K**. Ghi tử số, mẫu số, số nhóm cảnh và một ví dụ sai. Nếu chưa xác minh đủ K, nộp các dòng đã kiểm và ghi rõ phần còn thiếu.

## Các cột dễ nhầm

| Trường | Cách điền |
| --- | --- |
| `group_id` | Trong `submission.json` là mã **nhóm học viên**. Trong `data_manifest.csv` là mã **cảnh, chuyến, phiên thu hoặc người tham gia** dùng để gom mẫu liên quan. Dùng `unknown` khi chưa xác định. |
| `sample_id`, `source_item_id` | `sample_id` là mã nhóm đặt để nối manifest với các bảng minh chứng. `source_item_id` là mã mẫu tại nguồn. |
| `role` | `train` = huấn luyện, `dev` = phát triển, `pool` = kho ứng viên hoặc nguồn đang phân tích, `test` = kiểm tra độc lập, `excluded` = loại khỏi thử nghiệm. Mẫu trong danh sách đã chọn phải thuộc `pool`. Tách các nhóm mẫu liên quan khi chúng thuộc những tập cần độc lập. |
| Quyền sử dụng | Ghi nguồn, URL, giấy phép hoặc điều khoản dùng, mục đích dùng, ngày và người kiểm quyền. `rights_status` dùng `allowed`, `review` hoặc `blocked`. `share_allowed` dùng `yes`, `no` hoặc `review`. Đưa mẫu chưa rõ quyền dùng vào `excluded`. Chỉ chia sẻ tư liệu gốc khi có quyền chia sẻ. |
| `seed`, `reference` | `seed` là số nguyên để có thể lặp lại lựa chọn ngẫu nhiên. Dùng `null` cho cách chạy tất định. `reference` ghi vị trí bằng chứng đã kiểm trong báo cáo hoặc tệp được phép chia sẻ. Các cờ trong CSV dùng `true` hoặc `false`. |

## Ví dụ điền mẫu

Các ID, số liệu và nguồn dưới đây là dữ liệu giả lập. Khi nộp, thay bằng dữ liệu của nhóm.

`submission.json`

```json
{
  "schema": "day16-codex-v1",
  "group_id": "NHOM-DEMO",
  "track": "B",
  "status": "completed",
  "protocol": {
    "pool": "kho-demo-v1",
    "evaluation_unit": "clip",
    "baseline": {
      "name": "Lọc theo metadata",
      "seed": null
    },
    "proposed": {
      "name": "Tìm theo mô tả",
      "seed": null
    },
    "split_rule": "Chốt kho clip trước khi tìm.",
    "verification_rule": "Xem từng clip và xác minh người đi bộ di chuyển từ bên này sang bên kia đường.",
    "k": 2,
    "scenario": "Một người đi bộ băng qua đường."
  }
}
```

`data_manifest.csv` minh họa một dòng. Thêm một dòng cho mỗi mẫu dùng trong các bảng minh chứng.

```csv
sample_id,source_name,source_url,source_version,source_item_id,access_date,license_ref,rights_status,approved_use,rights_checked_on,rights_checked_by,share_allowed,transformations,checksum,role,group_id
clip-01,DuLieuDemo,https://example.org/day16-demo,v1,goc-01,2026-11-29,Giay-phep-demo,allowed,lab,2026-11-29,Nguoi-kiem-demo,no,none,,pool,scene-01
```

`evidence/selected.csv`

```csv
method,rank,sample_id,verified,reference
baseline,1,clip-02,false,README.md
baseline,2,clip-03,true,README.md
proposed,1,clip-01,true,README.md
proposed,2,clip-03,true,README.md
```

Kết quả ví dụ: precision@2 của đối chứng là **1/2 (50%)** và của cách nhóm đề xuất là **2/2 (100%)**.

## Khung báo cáo nộp bài

Điền nội dung thật dưới từng mục sau.

### Vấn đề và nghiên cứu

- **Phạm vi & tình huống:** Tìm kiếm tình huống hiếm *"xe máy hai bánh chở từ 3 người trở lên (triple riding)"* trong kho ảnh thô chưa gán nhãn (`pool` gồm **969 ảnh** `Raw_Dataset` của bộ dữ liệu giao thông đô thị Dhaka, `K = 20`, đơn vị đánh giá là `image`). Bài toán đòi hỏi nhận diện đồng thời đối tượng (`motorcycle`, `person`), đếm số lượng ($\ge 3$ người) và xác định quan hệ không gian (cùng ngồi trên một xe), nên tìm theo tên lớp đơn lẻ hoặc prompt toàn ảnh dễ bị nhiễu bởi người đi bộ hoặc xe khác xung quanh.
- **Giả thuyết:** Phương pháp đề xuất (**Proposed:** dùng YOLOv8 pretrained COCO phát hiện `person` và `motorcycle`, gán mỗi `person` vào `motorcycle` có độ chồng lấn lớn nhất, lọc xe có $\ge 3$ người rồi crop vùng xe để rerank bằng CLIP ViT-B/32) sẽ đạt `precision@20` cao hơn **Baseline** (dùng CLIP ViT-B/32 chấm toàn ảnh với prompt `"a motorcycle with three people riding on it"`), vì bước phát hiện và gán không gian giúp loại bỏ nhiễu nền trước khi xếp hạng.
- **Tài liệu kỹ thuật tham khảo & lý do chọn phương pháp:**
  1. *Radford et al. (2021) — Learning Transferable Visual Models From Natural Language Supervision (CLIP):* Cho phép truy xuất zero-shot theo mô tả ngôn ngữ tự nhiên nhưng yếu trong các tác vụ đếm số lượng và phân biệt quan hệ không gian chi tiết khi mã hóa toàn khung hình. Do đó, nhóm dùng CLIP toàn ảnh làm Baseline và chỉ dùng CLIP để rerank trên vùng đã crop ở Proposed.
  2. *Ultralytics YOLOv8 (COCO pretrained):* Cung cấp bounding box cho `person` và `motorcycle` mà không cần huấn luyện lại, làm cơ sở cho quy tắc chồng lấn 2D trước khi rerank.

### Dữ liệu và quyền sử dụng

**Nguồn.** *Traffic Rule Violation Detection Dataset in Dhaka Urban Traffic Environment*, Mendeley Data, phiên bản 1, DOI [10.17632/ycv2mbph4b.1](https://data.mendeley.com/datasets/ycv2mbph4b/1), công bố 22/09/2026. Tác giả: Ashesh Bar, Manobendra Biswas, Abir Hasan, Marufur Rahman Mithu, Faisal Ahmad, Tonmoy Das (University of Dhaka).

**Lý do chọn.** Ảnh chụp giao thông đô thị Dhaka có nhiều xe máy ở cự ly gần, đủ để thấy số người trên xe. Tình huống "chở từ 3 người trở lên" xác minh được bằng mắt trên ảnh tĩnh, nên không vướng giới hạn "ảnh tĩnh không biết xe chạy hay đỗ" của đề. Bộ dữ liệu có sẵn nhãn `Trippling`, nhưng nhóm **không** dùng nhãn này để tìm kiếm. Cả hai cách tìm chỉ nhận ảnh.

**Kho `pool` và cách chia.**
- Dùng toàn bộ **969 ảnh** trong `Raw_Dataset` (gồm 774 train, 117 valid và 78 test của tác giả, gộp lại). Phân công ban đầu ước khoảng 1.100 ảnh, nhưng đếm thực tế là 969.
- Bỏ `augmented_dataset` (4.839 ảnh lật, làm mờ, thêm mưa…). Đây là bản sao của ảnh Raw, giữ lại sẽ khiến Top-K trùng lặp.
- Không huấn luyện mô hình nên không cần tập train/test. Mọi mẫu có `role=pool`.
- `group_id` trong manifest là phiên thu (địa điểm + ngày), gồm 3 phiên: `dhaka-university-area_2026-07-03` (425 ảnh), `shahid-minar_2026-04-09` (300 ảnh), `vc-square-du_2026-04-15` (244 ảnh). Thông tin lấy từ `dataset_metadata.csv` của tác giả.
- **Ảnh trùng xe.** Nhóm đã thử tách nhỏ phiên thu thành các chuỗi ảnh chụp liên tiếp, nhưng không làm được:
  - Chỉ phiên Shahid Minar có giờ chụp riêng cho từng ảnh. Hai phiên còn lại dùng chung một giờ cho mọi ảnh (15:30:00 cho cả 425 ảnh, 17:52:10 cho cả 244 ảnh).
  - Gom theo perceptual hash (dHash 256 bit) cũng không được, vì camera đặt cố định nên nền đường chiếm gần hết ảnh. Ví dụ hai cặp cùng khoảng cách d=61: cặp `Image0358`/`Image0359` là cùng một xe chở ba người, còn cặp `Image0051`/`Image0052` là hai xe khác nhau.
  - Vì vậy ảnh trùng xe được gộp thủ công khi chấm Top-K (`same_vehicle_as` trong `evidence/blind_sheet.csv`). Script tự đánh dấu các ảnh có số thứ tự liền kề để người chấm xem. Báo cáo ghi cả precision@20 lẫn số xe độc lập trong các kết quả đúng.
- `data_manifest.csv` có 969 dòng, mỗi dòng có `checksum` SHA-256 của file ảnh. Ảnh được chép nguyên byte, chỉ đổi tên thành `<sample_id>.jpg`. Tạo lại bằng `python scripts/build_pool_manifest.py "<zip gốc>" <thư mục ảnh>`.

**Quyền sử dụng.**
- Dữ liệu và nhãn theo giấy phép **CC BY-NC 4.0**, ghi trên trang Mendeley. File nhãn COCO trong zip ghi `CC BY 4.0`, đây là giá trị mặc định khi xuất từ Roboflow. Nhóm theo giấy phép ở trang gốc vì chặt hơn.
- Bài lab là mục đích phi thương mại, có ghi nguồn, nên `rights_status=allowed`, `approved_use=lab`, `share_allowed=yes`. Được chia sẻ lại cho người chấm, kèm ghi nguồn và điều kiện phi thương mại.
- Đoàn Quang Minh kiểm quyền ngày 30/11/2026.
- Mô hình dùng: CLIP ViT-B/32 (OpenAI, MIT) và YOLO pretrained COCO (Ultralytics, AGPL-3.0). Chỉ dùng để suy luận trong lab, không phân phối lại.

**Giới hạn.**
- Ảnh có người thật và biển số xe nơi công cộng. Nhóm chỉ dùng trong lab và không trích xuất danh tính.
- Chỉ có 3 địa điểm, chụp buổi chiều (15:30–18:15), ảnh đã resize về 512×512. Kết quả có thể không đúng với ban đêm, mưa hoặc thành phố khác.
- Trong kho này tình huống không thật sự hiếm: **408/969 ảnh (42,1%)** có nhãn `Trippling` của tác giả. Con số này chỉ dùng để phân tích sau khi chấm, không dùng trong tìm kiếm. Như vậy bốc ngẫu nhiên 20 ảnh thì kỳ vọng đúng khoảng 8/20. So với mốc này, baseline (13/20 = 65%) tốt hơn ngẫu nhiên, còn proposed (6/20 = 30%) kém hơn ngẫu nhiên. Đây chỉ là mốc gần đúng, vì nhãn `Trippling` không hoàn toàn trùng với `verification_rule` của nhóm. Ví dụ, nhóm chấm `false` cả những xe quá nhỏ không đếm chắc được.

### Cài đặt và chạy lại

- **Môi trường & thư viện:** Chạy trên Google Colab (Python 3, GPU NVIDIA Tesla T4). Thư viện cài đặt qua Cell 2 của `triple_riding_retrieval_colab.ipynb`:
  ```bash
  pip install -q ultralytics open_clip_torch gdown pillow pandas tqdm
  ```
  *(Cell 2 tự động in phiên bản thực tế của `python`, `torch`/CUDA, `ultralytics`, `open_clip`, `pandas`, `pillow` và tên GPU khi chạy.)*
- **Cấu hình cố định (Cell 3–6):**
  - Kho ảnh: 969 ảnh Raw từ `data_manifest.csv` (tải từ link ZIP Google Drive qua `gdown`, giải nén vào `/content/pool/<sample_id>.jpg`, bỏ qua `augmented_dataset`, không đọc nhãn COCO).
  - `K = 20`, prompt chung: `"a motorcycle with three people riding on it"`.
  - **Baseline:** `open_clip` `ViT-B-32` (`pretrained="openai"`), `batch_size = 64`, tất định (`seed = null`).
  - **Proposed:** `ultralytics` `YOLO("yolov8s.pt")` (COCO pretrained, tham số suy luận mặc định, `classes=[0, 3]`), gán mỗi `person` vào `motorcycle` có `IoU` lớn nhất, giữ xe có $\ge 3$ `person`, crop vùng bao xe + người rồi rerank bằng `CLIP ViT-B-32` (`pretrained="openai"`), tất định (`seed = null`).
  - **Chấm mù:** `scripts/blind_review.py` với `SEED = 238`.
- **Thứ tự chạy lại đầy đủ (Colab):**
  1. Mở `triple_riding_retrieval_colab.ipynb` trên Google Colab và chọn **Runtime → Change runtime type → T4 GPU**.
  2. Chạy tuần tự **Cell 2 → Cell 7** để cài thư viện, clone repo, tải & giải nén 969 ảnh khớp `data_manifest.csv`, chạy `baseline` và `proposed`, xuất `evidence/selected.csv`, và chạy `python scripts/blind_review.py make /content/pool` tạo `evidence/blind_sheet.csv` và `evidence/blind_grid.jpg`.
  3. Sau khi hoàn tất chấm thủ công `evidence/blind_sheet.csv`, chạy **Cell 8** (`python scripts/blind_review.py merge`) để ghép nhãn `verified` vào `evidence/selected.csv` và in `precision@20`.
- **Bước chạy lại nhanh khi demo:** Chạy lệnh `python scripts/blind_review.py merge` ngay trong thư mục repo để tái tạo `evidence/selected.csv` từ phiếu chấm mù `evidence/blind_sheet.csv` và in trực tiếp `precision@20` (`baseline: 13/20 = 65%`, `proposed: 6/20 = 30%`), số phiên thu và số xe độc lập trong vài giây; hoặc chạy lại Cell 5–7 trên Colab để minh họa trực tiếp luồng suy luận zero-shot.

### Đối chứng và kết quả

- **Điều kiện so sánh:** Cả hai phương pháp chạy trên cùng kho `pool` (**969 ảnh** `Raw_Dataset`), cùng `K = 20`, đơn vị đánh giá `image`, chấm mù trên lưới gộp 39 ảnh duy nhất ([evidence/blind_grid.jpg](evidence/blind_grid.jpg)) theo `verification_rule` trong `submission.json`.
- **Bảng kết quả:**

| Phương pháp | Đúng / K | Precision@20 | Chênh lệch | Bằng chứng |
| :--- | :---: | :---: | :---: | :--- |
| **Baseline** (CLIP ViT-B/32 toàn ảnh) | `13/20` | **65.0%** | — | `evidence/selected.csv`, `evidence/blind_sheet.csv` |
| **Proposed** (YOLOv8 + chồng lấn $\ge 3$ + crop rerank CLIP) | `6/20` | **30.0%** | **-35.0 điểm %** | `evidence/selected.csv`, `evidence/blind_sheet.csv` |

*(Ghi chú trùng xe: Cụm `Image0357`, `Image0358`, `Image0359` là cùng một xe chở 3 người chụp liên tiếp; nếu gộp trùng xe, Baseline có 12 xe độc lập và Proposed có 5 xe độc lập trong các kết quả đúng.)*

### Phân tích lỗi và bước tiếp theo

- **Ca sai tiêu biểu ở Proposed:**
  1. **Gán nhầm người từ xe khác / người đi bộ (`Image0423`, `Image0424`, `Image0427`, `Image0558`, `Image0367`):** Hai xe máy đi sát nhau (mỗi xe 2 người) hoặc người đi bộ đứng gần khiến bounding box `person` chồng lấn lên `motorcycle` lân cận, làm quy tắc đếm gán nhầm $\ge 3$ người cho 1 xe dù thực tế chỉ có 2 người.
  2. **Ảnh góc cao, xe quá nhỏ (`Image0117`, `Image0162`, `Image0181`, `Image0222`, `Image0248`):** YOLOv8 vẫn phát hiện được cụm box nhỏ ở xa và crop ra vùng mờ, không đủ rõ để xác minh bằng mắt nên bị chấm `false` theo `verification_rule`.
- **Nguyên nhân & bước tiếp theo:**
  - *Nguyên nhân:* Quy tắc gán chỉ dựa vào độ chồng lấn 2D lớn nhất mà chưa lọc kích thước tối thiểu của box `motorcycle` và chưa kiểm tra độ sâu/vị trí tương đối (ví dụ đầu người phải nằm phía trên yên xe).
  - *Hướng khắc phục:* Thêm ngưỡng kích thước tối thiểu cho `motorcycle` (loại xe quá nhỏ ở góc cao), dùng `IoU` kết hợp khoảng cách tâm theo trục ngang thay vì chỉ lấy chồng lấn lớn nhất, và dùng thêm ngưỡng confidence cao hơn cho detector.

### Demo và đóng góp

- **Đoàn Quang Minh - 2A202603228 (TV1 — Data & Protocol):** Tải và kiểm quyền 969 ảnh Raw từ Mendeley (`CC BY-NC 4.0`), tạo `data_manifest.csv` kèm SHA-256, chốt `verification_rule` và `submission.json`, viết mục *Dữ liệu và quyền sử dụng*.
- **Nguyễn Quốc Khánh - 2A202603238 (TV2 — ML / Pipeline):** Dựng và chạy notebook Colab `triple_riding_retrieval_colab.ipynb` cho cả Baseline và Proposed, xuất `evidence/blind_grid.jpg`, `evidence/blind_sheet.csv`, `evidence/selected.csv` và viết mục *Cài đặt và chạy lại*.
- **Nguyễn Quốc Việt - 2A202603224 (TV3 — Eval & Report):** Đọc tài liệu CLIP & YOLOv8, chấm mù toàn bộ 39 ảnh trong `evidence/blind_grid.jpg`, cập nhật `evidence/blind_sheet.csv` và `evidence/selected.csv`, tính `precision@20`, phân tích ca sai và tổng hợp báo cáo trong `README.md`.
