# Vehicle Registration OCR Architecture (v0.1)

## Goal
Input all mobile-phone photos/pages belonging to one vehicle registration certificate. Output document-level JSON containing key vehicle fields and registration-event arrays, preserving page/region provenance and review status.

## Pipeline
1. Image intake and quality checks: preserve originals; inspect orientation, blur, glare and occlusion.
2. Geometry correction: OpenCV rotation and perspective correction; preserve mapping to original coordinates.
3. Page classification: start with OCR keyword/layout rules; train a small classifier only if measured errors justify it. Page type and event type are independent because one page may contain multiple events.
4. Text detection and recognition: use the existing PP-OCRv6 small det+rec flow as baseline; compare recognition-only alternatives on the same held-out documents before fine-tuning.
5. Field extraction: dictionary, label anchors, layout hints and normalization; preserve raw OCR text separately from normalized values.
6. Cross-page aggregation: merge vehicle-level fields and append multiple transfer/change/mortgage/pledge events with source page references.
7. Review and API output: distinguish missing, unreadable and not-processed; route low-confidence or conflicting key fields to human review.

## Data model
- document: one certificate, split assignment and version metadata.
- page: one image/page, document linkage, page type and quality metadata.
- field: one field instance, raw/normalized value, bbox, OCR confidence, verification and source region.
Coordinates use original image pixels. OCR confidence is the engine score, not a calibrated probability unless calibrated.

## Training policy
Start with the current pretrained OCR baseline. Do not train a page classifier or document-understanding model before baseline error analysis. Fine-tune recognition only when representative, accurately transcribed data demonstrates a measurable gap. Split by document_id, never by page or augmented image.

## Privacy
Never commit raw certificate photos, personal data, actual VINs, names, addresses or unredacted annotations. Keep sensitive data in approved access-controlled storage. Only synthetic or fully de-identified examples may be committed.

## Milestones
- M1 schemas, field dictionary and dataset checker.
- M2 baseline page-by-page OCR and diagnostic outputs.
- M3 rule-based field extraction and cross-page aggregation.
- M4 targeted fine-tuning/classification only where evaluation identifies a bottleneck.
- M5 ONNX CPU packaging and service integration.

## Not yet implemented
This commit adds architecture and data-contract scaffolding only. Image rectification, PaddleOCR invocation, extraction rules, training and end-to-end recognition are not implemented yet.
