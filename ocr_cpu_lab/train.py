import argparse,random
from pathlib import Path
import torch
from torch import nn
from torch.utils.data import DataLoader
from tqdm import tqdm
from .config import load_config
from .data.charset import Charset
from .data.dataset import OCRTSVDataset,collate_ocr
from .models.crnn import CRNN
from .metrics.text import cer,exact_match

def decode_batch(logp,charset):
    return [charset.decode(row) for row in logp.argmax(2).transpose(0,1).cpu().tolist()]
@torch.no_grad()
def evaluate(model,loader,charset,device):
    model.eval(); pred=[]; ref=[]
    for x,_,_,labels in loader:
        pred.extend(decode_batch(model(x.to(device)),charset)); ref.extend(labels)
    return {"cer":cer(pred,ref),"exact_match":exact_match(pred,ref)}
def main():
    p=argparse.ArgumentParser(); p.add_argument("--config",required=True); p.add_argument("--output",required=True); a=p.parse_args()
    c=load_config(a.config); d,m,t=c["data"],c["model"],c["train"]
    random.seed(c.get("seed",42)); torch.manual_seed(c.get("seed",42))
    cs=Charset(d["charset"]); device=("cuda" if torch.cuda.is_available() else "cpu") if t.get("device","auto")=="auto" else t["device"]
    kw=dict(charset=cs,image_height=d["image_height"],image_width=d["image_width"],channels=m.get("channels",1))
    tr=OCRTSVDataset(d["train"],**kw); va=OCRTSVDataset(d["val"],**kw)
    tl=DataLoader(tr,batch_size=t["batch_size"],shuffle=True,num_workers=t.get("num_workers",0),collate_fn=collate_ocr)
    vl=DataLoader(va,batch_size=t["batch_size"],shuffle=False,num_workers=t.get("num_workers",0),collate_fn=collate_ocr)
    model=CRNN(cs.num_classes,m.get("channels",1),m.get("hidden_size",128)).to(device)
    opt=torch.optim.AdamW(model.parameters(),lr=t["learning_rate"],weight_decay=t.get("weight_decay",0))
    loss_fn=nn.CTCLoss(blank=0,zero_infinity=True); out=Path(a.output); out.mkdir(parents=True,exist_ok=True); best=1e9
    for ep in range(1,t["epochs"]+1):
        model.train(); losses=[]
        for x,y,l,_ in tqdm(tl,desc=f"epoch {ep}"):
            x,y=x.to(device),y.to(device); opt.zero_grad(set_to_none=True); z=model(x)
            il=torch.full((x.size(0),),z.size(0),dtype=torch.long)
            loss=loss_fn(z,y,il,l); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(),5); opt.step(); losses.append(loss.item())
        metrics=evaluate(model,vl,cs,device); state={"model":model.state_dict(),"charset":d["charset"],"config":c,"epoch":ep,"metrics":metrics}
        torch.save(state,out/"last.pt")
        if metrics["cer"]<best: best=metrics["cer"]; torch.save(state,out/"best.pt")
        print({"epoch":ep,"loss":sum(losses)/max(len(losses),1),**metrics})
if __name__=="__main__": main()
