import hashlib,json,math
from sklearn.linear_model import LinearRegression
def train():
 model=LinearRegression().fit([[0],[1],[2],[3]],[1,3,5,7])
 return {"schema_version":"1","algorithm":"linear_regression","intercept":float(model.intercept_),"coefficient":float(model.coef_[0])}
def identity(model):
 return hashlib.sha256(json.dumps(model,sort_keys=True,allow_nan=False).encode()).hexdigest()
class Registry:
 def __init__(self):self._entries={}
 def register(self,model):
  if set(model)!={"schema_version","algorithm","intercept","coefficient"} or model["schema_version"]!="1" or model["algorithm"]!="linear_regression":raise ValueError("invalid model")
  if any(type(model[k]) not in (int,float) or not math.isfinite(model[k]) for k in ("intercept","coefficient")):raise ValueError("invalid parameters")
  ident=identity(model);self._entries[ident]=dict(model);return ident
 def predict(self,ident,values):
  if ident not in self._entries:raise ValueError("unknown model")
  if not isinstance(values,list) or not 1<=len(values)<=1000 or any(type(x) not in (int,float) or not math.isfinite(x) or abs(x)>1e10 for x in values):raise ValueError("invalid batch")
  model=self._entries[ident]
  if identity(model)!=ident:raise ValueError("integrity mismatch")
  return [model["intercept"]+model["coefficient"]*x for x in values]
