# Windshield VIN dataset plan

## Target definition

Only the VIN visible through the front windshield, usually on the dashboard-side VIN plate/window near the lower windshield. Include realistic exterior-to-interior capture conditions: reflections, glare, tint, dust, oblique angle, low light, compression and small text.

Do not mix these as positive training samples:
- stamped chassis/frame VINs;
- driver-door jamb stickers;
- engine-bay labels;
- registration certificates or other documents.

Those may become separate scene configurations later.

## Public dataset candidates (reviewed 2026-12-10)

| Dataset | Publicly stated size/task | Intended use | Limitation |
|---|---:|---|---|
| [XAGroup VIN plate](https://universe.roboflow.com/xagroup/vin-plate) | 381 images, one detection class `vin`, 2 versions, CC BY 4.0 shown on page | First candidate to visually audit for windshield viewpoint; VIN-region detection / crop proposals | Public page does not establish that every image is a windshield shot or provide full 17-character transcriptions |
| [CheremushkinS VIN number recognition](https://universe.roboflow.com/cheremushkins/vin-number-recognition) | 1,440 displayed images; page says 1,331 source images; YOLO detection, CC BY 4.0 shown | Secondary detection candidate | Must inspect images and class mapping; not verified as windshield-only and not a paired OCR transcription set |
| [Ganesha VIN detection](https://universe.roboflow.com/ganesha-dqv0a/vin-i2j6s) | 123 images, 2 detection classes, CC BY 4.0 shown | Small supplemental detection / robustness set | Very small; viewpoint and transcription pairing unverified |

The license shown on a dataset landing page is not a substitute for checking the exact exported version, image provenance, attribution requirements and commercial-use suitability before use.

## Important distinction: detection is not OCR supervision

The Roboflow candidates are object-detection datasets. YOLO boxes identify a VIN region, but do not necessarily contain the VIN string. A box alone cannot train the CRNN+CTC recognizer.

Recommended workflow:
1. Export a candidate dataset in YOLOv8 format from its official page/account.
2. Run `scripts/prepare_yolo_vin_crops.py` to crop each VIN box into a review queue.
3. Manually transcribe the 17 characters from the crop; save a reviewed TSV as `data/vin_windshield/{train,val,test}.tsv`.
4. Run `scripts/validate_vin_labels.py` and then the standard dataset checker.
5. Split by vehicle / original photo sequence / source, never by augmented crop, to avoid leakage.

## Recognition data requirements

- Label is exactly 17 characters for this target protocol.
- Allowed character set: `0123456789ABCDEFGHJKLMNPRSTUVWXYZ` (VIN excludes I, O, Q).
- Do not automatically reject a globally sourced VIN based on the North-American check-digit formula; check-digit rules vary by market.
- Keep a separate manifest recording source dataset, source image, vehicle/group ID, license, capture viewpoint and transcription review status.
- Keep all raw images outside Git. Never upload identifiable customer or registration data without authorization.

## Suggested data mix

Start with a small, high-quality windshield-only real set (hundreds to a few thousand manually verified crops), then add synthetic 17-character crops with realistic windshield glare/reflection and perspective. Keep a fully real, vehicle-disjoint test set. Synthetic samples are useful for character coverage but must not replace real-world evaluation.

## Export / local preparation

Download the selected YOLO dataset through its official Roboflow export flow. Do not put API keys in the repository or shell history. Unzip locally, then run:

```bash
python scripts/prepare_yolo_vin_crops.py \
  --dataset-root /path/to/exported-yolo-dataset \
  --output-dir data/vin_windshield/review_queue \
  --class-names vin
```

After human transcription, create TSV files in the standard format:

```
relative/path/to/crop.jpg<TAB>17_CHARACTER_VIN
```

Then validate:

```bash
python scripts/validate_vin_labels.py --tsv data/vin_windshield/train.tsv
python scripts/check_dataset.py --config configs/scenes/vin.yaml --split train
```
