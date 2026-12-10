import argparse,time,statistics
import numpy as np
import onnxruntime as ort
def main():
 p=argparse.ArgumentParser(); p.add_argument("--model",required=True); p.add_argument("--height",type=int,default=32); p.add_argument("--width",type=int,default=160); p.add_argument("--channels",type=int,default=1); p.add_argument("--threads",type=int,default=0); p.add_argument("--warmup",type=int,default=20); p.add_argument("--iterations",type=int,default=100); a=p.parse_args()
 so=ort.SessionOptions()
 if a.threads: so.intra_op_num_threads=a.threads
 so.graph_optimization_level=ort.GraphOptimizationLevel.ORT_ENABLE_ALL
 sess=ort.InferenceSession(a.model,sess_options=so,providers=["CPUExecutionProvider"])
 x=np.random.randn(1,a.channels,a.height,a.width).astype("float32")
 for _ in range(a.warmup): sess.run(None,{"image":x})
 ts=[]
 for _ in range(a.iterations):
  t=time.perf_counter(); sess.run(None,{"image":x}); ts.append((time.perf_counter()-t)*1000)
 ts.sort(); print({"providers":sess.get_providers(),"threads":a.threads or "runtime_default","mean_ms":round(statistics.mean(ts),3),"p50_ms":round(ts[len(ts)//2],3),"p95_ms":round(ts[int(len(ts)*.95)-1],3)})
if __name__=="__main__": main()
