import re,json,hashlib,hmac,math
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
def digest(obj):return hashlib.sha256(json.dumps(obj,sort_keys=True,allow_nan=False,separators=(",",":")).encode()).hexdigest()
def plan(prompt):
 if not isinstance(prompt,str) or len(prompt)>240:raise ValueError("invalid prompt")
 m=re.fullmatch(r"train regression on synthetic-1 to predict y using mae seed ([0-9]{1,10})",prompt.strip(),re.I)
 if not m or int(m.group(1))>=2**32:raise ValueError("unsupported request")
 spec={"task":"regression","dataset":"synthetic-1","target":"y","metric":"mae","seed":int(m.group(1)),"split":"historical_prefix"}
 return {"spec":spec,"plan_id":digest(spec),"state":"AWAITING_APPROVAL"}
def execute(prompt,approved_id,registry):
 p=plan(prompt)
 if not isinstance(approved_id,str) or not hmac.compare_digest(approved_id,p["plan_id"]):raise PermissionError("plan mismatch")
 rng=np.random.default_rng(p["spec"]["seed"]);x=rng.uniform(-3,3,(180,1));y=1+2*x[:,0]+rng.normal(0,.2,180)
 model=LinearRegression().fit(x[:144],y[:144])
 receipt={"spec":p["spec"],"dataset_sha256":digest({"x":x.tolist(),"y":y.tolist()}),"parameters":{"b":float(model.intercept_),"w":float(model.coef_[0])},"evaluation":{"test_mae":float(mean_absolute_error(y[144:],model.predict(x[144:]))),"test_n":36}}
 ident=digest(receipt);registry[ident]=json.loads(json.dumps(receipt))
 return {"model_id":ident,"evaluation":receipt["evaluation"],"state":"EXECUTED"}
def predict(registry,ident,xs):
 if ident not in registry or digest(registry[ident])!=ident:raise ValueError("unknown or modified model")
 if not isinstance(xs,list) or not 1<=len(xs)<=1000 or any(type(x) not in (int,float) or not math.isfinite(x) or abs(x)>1e8 for x in xs):raise ValueError("invalid inputs")
 a=registry[ident]["parameters"]
 return [a["b"]+a["w"]*x for x in xs]
