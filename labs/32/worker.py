import json,math,os,statistics,sys
def main():
 raw=sys.stdin.buffer.read(65537)
 if len(raw)>65536:raise ValueError("oversized request")
 args=json.loads(raw)
 if not isinstance(args,dict) or set(args)!={"values"}:raise ValueError("invalid request")
 x=args["values"]
 if not isinstance(x,list) or not 1<=len(x)<=1000 or any(type(v) not in (int,float) or not math.isfinite(v) for v in x):raise ValueError("invalid values")
 try:
  with open("/tmp/write-test","w") as f:f.write("unexpected")
  blocked=False
 except OSError:blocked=True
 print(json.dumps({"mean":statistics.mean(x),"uid":os.getuid(),"write_blocked":blocked},allow_nan=False))
if __name__=="__main__":main()
