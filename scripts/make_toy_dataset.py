#!/usr/bin/env python3
import argparse,random
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
p=argparse.ArgumentParser(); p.add_argument("--scene",default="vin_windshield"); p.add_argument("--count",type=int,default=120); a=p.parse_args()
random.seed(7); root=Path("data")/a.scene; (root/"images").mkdir(parents=True,exist_ok=True)
alphabet="0123456789ABCDEFGHJKLMNPRSTUVWXYZ"; splits={"train":[],"val":[],"test":[]}
for i in range(a.count):
 label="".join(random.choice(alphabet) for _ in range(17)); im=Image.new("L",(384,48),"white"); d=ImageDraw.Draw(im)
 try: font=ImageFont.truetype("DejaVuSans.ttf",24)
 except OSError: font=ImageFont.load_default()
 d.text((3,8),label,fill="black",font=font); name=f"{i:06d}.png"; im.save(root/"images"/name)
 key="train" if i<int(a.count*.8) else ("val" if i<int(a.count*.9) else "test")
 splits[key].append(f"images/{name}\t{label}")
for key,rows in splits.items(): (root/f"{key}.tsv").write_text("\n".join(rows)+"\n",encoding="utf-8")
print(f"Generated synthetic smoke data in {root}; not for accuracy claims.")
