"""Chấm mù (blind verification) cho Top-K của baseline và proposed.

Bước 1 - tạo phiếu chấm (Khánh chạy sau khi có Top-K):
    python scripts/blind_review.py make <thư mục ảnh pool>
  Đọc evidence/selected.csv (method, rank, sample_id; cột verified để trống).
  Gộp các sample_id duy nhất của cả hai cách, xáo trộn bằng seed cố định, rồi ghi:
    evidence/blind_sheet.csv  : review_no, sample_id, neighbors, verified, same_vehicle_as, note
    evidence/blind_grid.jpg   : lưới ảnh chỉ ghi review_no + sample_id (không có method/rank)
  Cột `neighbors` liệt kê ảnh trong phiếu có số thứ tự liền kề (±2) cùng phiên thu,
  tức là có thể chụp cùng một xe; người chấm xem và điền `same_vehicle_as` nếu đúng là cùng xe.

Bước 2 - Việt chấm: điền verified = true/false (và same_vehicle_as, note nếu cần) trong blind_sheet.csv.

Bước 3 - ghép kết quả:
    python scripts/blind_review.py merge
  Ghi verified ngược vào evidence/selected.csv (ảnh có trong cả hai danh sách dùng chung một kết quả)
  và in precision@K, số phiên thu (group_id) và số xe độc lập trong các kết quả đúng.
"""
import csv
import random
import re
import sys
from pathlib import Path

SEED = 238
REPO = Path(__file__).resolve().parent.parent
SELECTED = REPO / "evidence" / "selected.csv"
SHEET = REPO / "evidence" / "blind_sheet.csv"
GRID = REPO / "evidence" / "blind_grid.jpg"
MANIFEST = REPO / "data_manifest.csv"
SHEET_FIELDS = ["review_no", "sample_id", "neighbors", "verified", "same_vehicle_as", "note"]


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def image_no(sample_id):
    m = re.search(r"(\d+)$", sample_id)
    return int(m.group(1)) if m else None


def make(pool_dir):
    from PIL import Image, ImageDraw

    selected = read_csv(SELECTED)
    scene = {r["sample_id"]: r["group_id"] for r in read_csv(MANIFEST)}
    ids = sorted({r["sample_id"] for r in selected})
    random.Random(SEED).shuffle(ids)

    rows = []
    for n, sid in enumerate(ids, 1):
        near = [o for o in ids if o != sid and scene.get(o) == scene.get(sid)
                and image_no(o) is not None and abs(image_no(o) - image_no(sid)) <= 2]
        rows.append({"review_no": n, "sample_id": sid, "neighbors": " ".join(near),
                     "verified": "", "same_vehicle_as": "", "note": ""})
    write_csv(SHEET, rows, SHEET_FIELDS)

    tile, cols = 320, 5
    grid = Image.new("RGB", (cols * tile, -(-len(ids) // cols) * tile), "white")
    draw = ImageDraw.Draw(grid)
    for k, sid in enumerate(ids):
        x, y = (k % cols) * tile, (k // cols) * tile
        grid.paste(Image.open(Path(pool_dir) / f"{sid}.jpg").convert("RGB").resize((tile, tile)), (x, y))
        draw.rectangle([x, y, x + 150, y + 18], fill="black")
        draw.text((x + 4, y + 3), f"#{k + 1}  {sid}", fill="yellow")
    grid.save(GRID, quality=90)
    print(f"{len(ids)} ảnh duy nhất -> {SHEET.name}, {GRID.name} (seed={SEED})")


def merge():
    sheet = {r["sample_id"]: r for r in read_csv(SHEET)}
    missing = [s for s, r in sheet.items() if r["verified"].strip().lower() not in ("true", "false")]
    if missing:
        sys.exit(f"Chưa chấm đủ: {len(missing)} ảnh, ví dụ {missing[:5]}")

    scene = {r["sample_id"]: r["group_id"] for r in read_csv(MANIFEST)}
    selected = read_csv(SELECTED)
    for r in selected:
        r["verified"] = sheet[r["sample_id"]]["verified"].strip().lower()
        r["reference"] = r.get("reference") or "evidence/blind_sheet.csv"
    write_csv(SELECTED, selected, ["method", "rank", "sample_id", "verified", "reference"])

    def vehicle(sid):  # gộp ảnh cùng xe về một mã đại diện
        seen = set()
        while sheet[sid]["same_vehicle_as"].strip() and sid not in seen:
            seen.add(sid)
            sid = sheet[sid]["same_vehicle_as"].strip()
        return sid

    for method in ("baseline", "proposed"):
        rows = [r for r in selected if r["method"] == method]
        hits = [r["sample_id"] for r in rows if r["verified"] == "true"]
        print(f"{method}: precision@{len(rows)} = {len(hits)}/{len(rows)} = {len(hits) / max(len(rows), 1):.0%}"
              f" | phiên thu trong Top-{len(rows)}: {len({scene.get(r['sample_id']) for r in rows})}"
              f" | xe độc lập trong kết quả đúng: {len({vehicle(s) for s in hits})}")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "make":
        make(sys.argv[2])
    elif len(sys.argv) == 2 and sys.argv[1] == "merge":
        merge()
    else:
        sys.exit(__doc__)
