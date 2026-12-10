import argparse,json,torch
from torch.utils.data import DataLoader
from .config import load_config
from .data.charset import Charset
from .data.dataset import OCRTSVDataset,collate_ocr
from .models.crnn import CRNN
from .metrics.text import cer,exact_match
from .train import decode_batch
def main():
    p=argparse.ArgumentParser(); p.add_argument("--config",required=True); p.add_argument("--checkpoint",required=True); p.add_argument("--split",choices=["train","val","test"],default="test"); a=p.parse_args()
    c=load_config(a.config); d,m=c["data"],c["model"]; cs=Charset(d["charset"])
    ds=OCRTSVDataset(d[a.split],cs,d["image_height"],d["image_width"],m.get("channels",1)); dl=DataLoader(ds,batch_size=64,collate_fn=collate_ocr)
    ck=torch.load(a.checkpoint,map_location="cpu",weights_only=False); net=CRNN(cs.num_classes,m.get("channels",1),m.get("hidden_size",128)); net.load_state_dict(ck["model"]); net.eval()
    pred=[]; ref=[]
    with torch.no_grad():
        for x,_,_,labels in dl: pred.extend(decode_batch(net(x),cs)); ref.extend(labels)
    print(json.dumps({"split":a.split,"samples":len(ref),"cer":cer(pred,ref),"exact_match":exact_match(pred,ref)},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
