#!/usr/bin/env python3
"""Validate registration JSONL manifests and basic cross-references."""
import argparse, json
from pathlib import Path

SPLITS={"train","val","test"}
STATUSES={"present","missing","unreadable","not_applicable","not_processed"}

def read_jsonl(path):
    rows=[]
    if not path.exists():
        print(f"[WARN] missing manifest: {path}")
        return rows
    for n,line in enumerate(path.read_text(encoding="utf-8").splitlines(),1):
        if not line.strip(): continue
        try:
            obj=json.loads(line)
            if not isinstance(obj,dict): raise ValueError("row must be an object")
            rows.append(obj)
        except Exception as exc:
            raise ValueError(f"{path}:{n}: {exc}") from exc
    return rows

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("datasets/vehicle_registration"))
    root=p.parse_args().root
    docs=read_jsonl(root/"annotations/documents.jsonl")
    pages=read_jsonl(root/"annotations/pages.jsonl")
    fields=read_jsonl(root/"annotations/fields.jsonl")
    errors=[]; doc_splits={}; image_ids=set()
    for n,row in enumerate(docs,1):
        did,split=row.get("document_id"),row.get("split")
        if not did: errors.append(f"documents row {n}: missing document_id")
        if split not in SPLITS: errors.append(f"documents row {n}: invalid split {split!r}")
        if did in doc_splits: errors.append(f"documents row {n}: duplicate document_id {did}")
        if did: doc_splits[did]=split
    for n,row in enumerate(pages,1):
        iid,did=row.get("image_id"),row.get("document_id")
        if not iid or not did: errors.append(f"pages row {n}: image_id and document_id required")
        if iid in image_ids: errors.append(f"pages row {n}: duplicate image_id {iid}")
        image_ids.add(iid)
        if did not in doc_splits: errors.append(f"pages row {n}: unknown document_id {did}")
        bbox=row.get("document_bbox")
        if bbox is not None and (not isinstance(bbox,list) or len(bbox)!=4):
            errors.append(f"pages row {n}: document_bbox must have 4 coordinates")
    for n,row in enumerate(fields,1):
        did,iid=row.get("document_id"),row.get("image_id")
        if did not in doc_splits: errors.append(f"fields row {n}: unknown document_id {did}")
        if iid not in image_ids: errors.append(f"fields row {n}: unknown image_id {iid}")
        if row.get("status") not in STATUSES: errors.append(f"fields row {n}: invalid status")
        bbox=row.get("bbox")
        if bbox is not None and (not isinstance(bbox,list) or len(bbox)!=4):
            errors.append(f"fields row {n}: bbox must have 4 coordinates")
    if errors:
        print("\n".join("[ERROR] "+e for e in errors)); return 1
    print(f"[OK] documents={len(docs)} pages={len(pages)} fields={len(fields)}")
    print("[INFO] Keep all pages of each document in the same split.")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
