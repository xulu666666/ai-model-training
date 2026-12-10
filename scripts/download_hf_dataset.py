#!/usr/bin/env python3
import argparse
from huggingface_hub import snapshot_download
p=argparse.ArgumentParser(); p.add_argument("--repo-id",required=True); p.add_argument("--out",required=True); p.add_argument("--revision"); p.add_argument("--token")
a=p.parse_args()
print(snapshot_download(repo_id=a.repo_id,repo_type="dataset",local_dir=a.out,revision=a.revision,token=a.token))
