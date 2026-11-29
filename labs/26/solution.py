import json,math,pathlib,statistics,subprocess,sys
def fit(payload):
 if set(payload)!={"x","y"}:raise ValueError("invalid payload")
 x,y=payload["x"],payload["y"]
 if not isinstance(x,list) or not isinstance(y,list) or not 2<=len(x)==len(y)<=500:raise ValueError("invalid rows")
 if any(type(v) not in (int,float) or not math.isfinite(v) or abs(v)>1e8 for v in x+y):raise ValueError("invalid numeric data")
 a,b=statistics.mean(x),statistics.mean(y);v=sum((i-a)**2 for i in x)
 if v==0:raise ValueError("constant feature")
 w=sum((i-a)*(j-b) for i,j in zip(x,y))/v
 return {"intercept":b-w*a,"coefficient":w}
def submit(payload):
 raw=json.dumps(payload,allow_nan=False).encode()
 if len(raw)>65536:raise ValueError("oversized request")
 r=subprocess.run([sys.executable,"-I",str(pathlib.Path(__file__).resolve()),"--worker"],input=raw,capture_output=True,timeout=5)
 if r.returncode or len(r.stdout)>65536:raise ValueError("worker rejected request")
 return json.loads(r.stdout)
if __name__=="__main__":
 if sys.argv[1:]!=["--worker"]:raise SystemExit(2)
 raw=sys.stdin.buffer.read(65537)
 if len(raw)>65536:raise SystemExit(2)
 try:print(json.dumps(fit(json.loads(raw)),allow_nan=False))
 except (ValueError,TypeError,KeyError):raise SystemExit(2)
