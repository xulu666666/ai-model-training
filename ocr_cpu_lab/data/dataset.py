from pathlib import Path
from PIL import Image, ImageOps
import numpy as np
import torch
from torch.utils.data import Dataset

class OCRTSVDataset(Dataset):
    def __init__(self, annotation_file, charset, image_height=32, image_width=160, channels=1):
        self.ann=Path(annotation_file); self.charset=charset
        self.h,self.w,self.channels=image_height,image_width,channels
        self.samples=[]
        for n,line in enumerate(self.ann.read_text(encoding="utf-8").splitlines(),1):
            if not line: continue
            if "\t" not in line: raise ValueError(f"{self.ann}:{n}: expected path<TAB>label")
            name,label=line.split("\t",1); p=Path(name)
            if not p.is_absolute():
                candidates=[self.ann.parent/p,self.ann.parent.parent/p]
                p=next((x for x in candidates if x.exists()),candidates[0])
            charset.encode(label); self.samples.append((p,label))
        if not self.samples: raise ValueError(f"No samples in {self.ann}")
    def __len__(self): return len(self.samples)
    def __getitem__(self,i):
        path,label=self.samples[i]; mode="L" if self.channels==1 else "RGB"
        with Image.open(path) as im:
            im=ImageOps.exif_transpose(im).convert(mode)
            scale=min(self.w/im.width,self.h/im.height)
            nw,nh=max(1,int(im.width*scale)),max(1,int(im.height*scale))
            im=im.resize((nw,nh),Image.Resampling.BILINEAR)
            canvas=Image.new(mode,(self.w,self.h),255); canvas.paste(im,(0,(self.h-nh)//2))
        a=np.asarray(canvas,dtype="float32")
        if self.channels==1: a=a[None]
        else: a=a.transpose(2,0,1)
        return torch.from_numpy(a/127.5-1),torch.tensor(self.charset.encode(label),dtype=torch.long),len(label),label

def collate_ocr(batch):
    x,y,l,s=zip(*batch)
    return torch.stack(x),torch.cat(y),torch.tensor(l,dtype=torch.long),list(s)
