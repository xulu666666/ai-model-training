from pathlib import Path
import yaml
items=yaml.safe_load((Path(__file__).resolve().parents[1]/"datasets/registry.yaml").read_text(encoding="utf-8"))["datasets"]
for d in items: print(f"{d['id']}: {d['name']} | {d['task']} | {d.get('official_page','')}\n  {d['license_note']}")
