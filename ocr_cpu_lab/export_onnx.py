import argparse,torch
from .config import load_config
from .data.charset import Charset
from .models.crnn import CRNN
def main():
 p=argparse.ArgumentParser(); p.add_argument("--config",required=True); p.add_argument("--checkpoint",required=True); p.add_argument("--output",required=True); a=p.parse_args()
 c=load_config(a.config); d,m=c["data"],c["model"]; cs=Charset(d["charset"]); ck=torch.load(a.checkpoint,map_location="cpu",weights_only=False)
 net=CRNN(cs.num_classes,m.get("channels",1),m.get("hidden_size",128)); net.load_state_dict(ck["model"]); net.eval()
 dummy=torch.randn(1,m.get("channels",1),d["image_height"],d["image_width"])
 torch.onnx.export(net,dummy,a.output,input_names=["image"],output_names=["log_probs"],dynamic_axes={"image":{0:"batch"},"log_probs":{1:"batch"}},opset_version=17)
 print(f"Exported {a.output}")
if __name__=="__main__": main()
