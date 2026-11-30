"""Tạo kho `pool` (ảnh Raw) và data_manifest.csv từ zip gốc của Mendeley ycv2mbph4b/1.

Chạy:  python scripts/build_pool_manifest.py <đường dẫn zip gốc> <thư mục xuất ảnh>
- Chỉ lấy Raw_Dataset (train/valid/test gộp lại), bỏ augmented_dataset.
- Không đọc file nhãn COCO (nhãn Trippling không được dùng làm đầu vào tìm kiếm).
- Ảnh được chép nguyên byte, chỉ đổi tên thành <sample_id>.jpg, nên checksum khớp với file gốc.
"""
import csv
import hashlib
import io
import sys
import zipfile
from pathlib import Path

ROOT = "Traffic Rule Violation Detection Dataset in Dhaka/traffic_violation/"
SOURCE = {
    "source_name": "Traffic Rule Violation Detection Dataset in Dhaka Urban Traffic Environment",
    "source_url": "https://data.mendeley.com/datasets/ycv2mbph4b/1",
    "source_version": "v1 (doi:10.17632/ycv2mbph4b.1)",
    "access_date": "2026-11-30",
    "license_ref": "CC BY-NC 4.0",
    "rights_status": "allowed",
    "approved_use": "lab",
    "rights_checked_on": "2026-11-30",
    "rights_checked_by": "Minh",
    "share_allowed": "yes",
    "transformations": "renamed to <sample_id>.jpg; pixels unchanged",
    "role": "pool",
}
FIELDS = ["sample_id", "source_name", "source_url", "source_version", "source_item_id",
          "access_date", "license_ref", "rights_status", "approved_use", "rights_checked_on",
          "rights_checked_by", "share_allowed", "transformations", "checksum", "role", "group_id"]


def scene_id(meta_row):
    loc = meta_row["Location"].lower().replace(",", "").replace(" ", "-")
    return f"{loc}_{meta_row['Date']}"


def main(zip_path, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    z = zipfile.ZipFile(zip_path)
    meta = {r["Image_Name"].rsplit(".", 1)[0]: r for r in csv.DictReader(
        io.StringIO(z.read(ROOT + "dataset_metadata.csv").decode("utf-8")))}

    rows = []
    for name in sorted(z.namelist()):
        if "/Raw_Dataset/" not in name or not name.lower().endswith(".jpg"):
            continue
        sample_id = name.rsplit("/", 1)[1].split("_jpg")[0]
        data = z.read(name)
        (out / f"{sample_id}.jpg").write_bytes(data)
        rows.append({**SOURCE,
                     "sample_id": sample_id,
                     "source_item_id": name[len(ROOT):],
                     "checksum": "sha256:" + hashlib.sha256(data).hexdigest(),
                     "group_id": scene_id(meta[sample_id]) if sample_id in meta else "unknown"})

    rows.sort(key=lambda r: r["sample_id"])
    manifest = Path(__file__).resolve().parent.parent / "data_manifest.csv"
    with open(manifest, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} ảnh -> {out}; manifest -> {manifest}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
