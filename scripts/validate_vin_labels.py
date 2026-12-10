#!/usr/bin/env python3
"""Validate 17-character VIN labels in the OCR TSV format."""
import argparse
from collections import defaultdict
from pathlib import Path

ALLOWED = set("0123456789ABCDEFGHJKLMNPRSTUVWXYZ")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--tsv", required=True, type=Path)
    p.add_argument("--check-duplicates", action="store_true", help="Report repeated VIN strings (not always an error)")
    a = p.parse_args()
    errors, seen = [], defaultdict(list)
    for n, raw in enumerate(a.tsv.read_text(encoding="utf-8-sig").splitlines(), 1):
        if not raw.strip():
            continue
        if "\t" not in raw:
            errors.append(f"line {n}: expected image_path<TAB>VIN")
            continue
        image_path, label = raw.split("\t", 1)
        label = label.strip().upper()
        if len(label) != 17:
            errors.append(f"line {n}: VIN length is {len(label)}, expected 17: {label}")
        invalid = sorted(set(label) - ALLOWED)
        if invalid:
            errors.append(f"line {n}: invalid VIN characters {invalid}: {label}")
        seen[label].append(n)
        if not image_path.strip():
            errors.append(f"line {n}: empty image path")
    if a.check_duplicates:
        for vin, lines in seen.items():
            if len(lines) > 1:
                print(f"duplicate VIN {vin}: lines {lines}")
    if errors:
        print("\n".join(errors[:100]))
        raise SystemExit(f"Validation failed: {len(errors)} error(s)")
    print(f"OK: {len(seen)} rows checked in {a.tsv}. Note: this checks character set/length, not regional check-digit rules.")

if __name__ == "__main__":
    main()
