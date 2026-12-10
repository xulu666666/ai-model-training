#!/usr/bin/env python3
import argparse,hashlib,urllib.request
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument("--url",required=True); p.add_argument("--out",required=True); a=p.parse_args()
dest=Path(a.out); dest.parent.mkdir(parents=True,exist_ok=True); urllib.request.urlretrieve(a.url,dest)
print({"path":str(dest),"bytes":dest.stat().st_size,"sha256":hashlib.sha256(dest.read_bytes()).hexdigest()})
