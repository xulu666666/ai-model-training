#!/usr/bin/env python3
"""Extract VIN-region crops from a YOLO detection export for human transcription.

This creates an OCR review queue only. YOLO detection labels do not contain VIN text.
"""
import argparse
from pathlib import Path
import csv
from PIL import Image

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dataset-root", required=True, type=Path)
    p.add_argument("--output-dir", required=True, type=Path)
    p.add_argument("--class-names", default="vin", help="Comma-separated YOLO class names to keep; default: vin")
    p.add_argument("--padding", type=float, default=0.08, help="Crop padding as a fraction of box width/height")
    a = p.parse_args()
    root, out = a.dataset_root, a.output_dir
    names = {x.strip().lower() for x in a.class_names.split(",") if x.strip()}
    image_roots = [root / "train" / "images", root / "valid" / "images", root / "val" / "images", root / "test" / "images", root / "images"]
    label_roots = [root / "train" / "labels", root / "valid" / "labels", root / "val" / "labels", root / "test" / "labels", root / "labels"]
    pairs = []
    for ir in image_roots:
        if ir.exists():
            split = ir.parent.name if ir.parent.name in {"train", "valid", "val", "test"} else "unspecified"
            lr = ir.parent / "labels" if (ir.parent / "labels").exists() else root / "labels"
            pairs.extend((split, img, lr / (img.stem + ".txt")) for img in ir.rglob("*") if img.suffix.lower() in IMAGE_EXTS)
    if not pairs:
        raise SystemExit(f"No images found under {root}. Expected train/images, valid/images, test/images or images.")
    out.mkdir(parents=True, exist_ok=True)
    rows, idx = [], 0
    for split, image_path, label_path in pairs:
        if not label_path.exists():
            continue
        try:
            im = Image.open(image_path).convert("RGB")
        except Exception as exc:
            print(f"skip unreadable image {image_path}: {exc}")
            continue
        w, h = im.size
        for line_no, line in enumerate(label_path.read_text(encoding="utf-8").splitlines(), 1):
            parts = line.split()
            if len(parts) != 5:
                continue
            try:
                cls, xc, yc, bw, bh = int(parts[0]), *map(float, parts[1:])
            except ValueError:
                continue
            if names and cls < 0:
                continue
            # Class-name filtering is verified against data.yaml below when present.
            data_yaml = root / "data.yaml"
            if data_yaml.exists() and names:
                import yaml
                cfg = yaml.safe_load(data_yaml.read_text(encoding="utf-8")) or {}
                class_list = cfg.get("names", [])
                class_name = class_list[cls] if isinstance(class_list, list) and cls < len(class_list) else class_list.get(cls, class_list.get(str(cls), "")) if isinstance(class_list, dict) else ""
                if str(class_name).lower() not in names:
                    continue
            elif names and names != {"vin"}:
                raise SystemExit("For custom --class-names, dataset-root/data.yaml with class names is required.")
            x1 = max(0, int((xc - bw / 2 - a.padding * bw) * w))
            y1 = max(0, int((yc - bh / 2 - a.padding * bh) * h))
            x2 = min(w, int((xc + bw / 2 + a.padding * bw) * w))
            y2 = min(h, int((yc + bh / 2 + a.padding * bh) * h))
            if x2 <= x1 or y2 <= y1:
                continue
            idx += 1
            dest = out / "images" / f"{split}_{image_path.stem}_{line_no}_{idx:06d}.jpg"
            dest.parent.mkdir(parents=True, exist_ok=True)
            im.crop((x1, y1, x2, y2)).save(dest, quality=95)
            rows.append({"crop_path": dest.as_posix(), "source_image": str(image_path), "split": split, "class_id": cls, "label": "", "review_status": "needs_manual_transcription"})
    manifest = out / "transcription_queue.csv"
    with manifest.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["crop_path", "source_image", "split", "class_id", "label", "review_status"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Created {len(rows)} VIN crop candidates. Transcribe and review them manually: {manifest}")

if __name__ == "__main__":
    main()
