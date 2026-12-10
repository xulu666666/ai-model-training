#!/usr/bin/env python3
import argparse,subprocess
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument("--repo-url",required=True); p.add_argument("--out",required=True); p.add_argument("--branch"); p.add_argument("--depth",type=int,default=1); a=p.parse_args()
dest=Path(a.out)
if dest.exists() and any(dest.iterdir()): raise SystemExit(f"Destination is not empty: {dest}")
dest.parent.mkdir(parents=True,exist_ok=True); cmd=["git","clone","--depth",str(a.depth)]
if a.branch: cmd += ["--branch",a.branch]
subprocess.run(cmd+[a.repo_url,str(dest)],check=True); print(f"Cloned to {dest}")
