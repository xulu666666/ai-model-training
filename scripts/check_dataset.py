#!/usr/bin/env python3
import argparse,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ocr_cpu_lab.config import load_config
from ocr_cpu_lab.data.charset import Charset
p=argparse.ArgumentParser(); p.add_argument("--config",required=True); p.add_argument("--split",choices=["train","val","test"],default="train"); a=p.parse_args()
c=load_config(a.config); d=c["data"]; cs=Charset(d["charset"]); ann=Path(d[a.split]); missing=[]; bad=[]; n=0; longest=0
for i,line in enumerate(ann.read_text(encoding="utf-8").splitlines(),1):
 if not line: continue
 if "\t" not in line: bad.append((i,"missing TAB")); continue
 name,label=line.split("\t",1); ip=Path(name)
 if not ip.is_absolute():
  opts=[ann.parent/ip,ann.parent.parent/ip]; ip=next((x for x in opts if x.exists()),opts[0])
 if not ip.exists(): missing.append((i,str(ip)))
 try: cs.encode(label)
 except ValueError as e: bad.append((i,str(e)))
 n+=1; longest=max(longest,len(label))
print({"annotation":str(ann),"samples":n,"missing_images":missing[:20],"invalid_rows":bad[:20],"longest_label":longest})
if missing or bad: raise SystemExit(1)
