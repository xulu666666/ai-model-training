# Dataset format

Use UTF-8 TSV files, one sample per line: `relative_image_path<TAB>label`. Keep train/val/test splits separate. Store images outside Git. Record source, license, acquisition date, preprocessing and split strategy in a dataset card. Never commit raw identity documents, bank-card numbers or other personal data.

## Windshield VIN

See [datasets/vin_windshield/README.md](vin_windshield/README.md). The current VIN recognition target is a 17-character VIN photographed through the front windshield at the dashboard-side VIN plate. Use `python scripts/validate_vin_labels.py --tsv <split.tsv>` before training. YOLO detection exports only provide boxes unless their source explicitly supplies verified transcription labels; extracted crops must be manually transcribed before they enter OCR training.
