import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error
def task(seed,family):
 r=np.random.default_rng(seed);x=r.uniform(-3,3,(180,1))
 y=1+2*x[:,0]+(x[:,0]**2 if family=="quadratic" else 0)+r.normal(0,.25,180)
 return x,y
def strategy(name,x,y):
 choices=[("linear",LinearRegression()),("poly",make_pipeline(PolynomialFeatures(2,include_bias=False),LinearRegression()))]
 models={};val={}
 for k,m in choices:
  models[k]=m.fit(x[:108],y[:108]);val[k]=float(mean_absolute_error(y[108:144],m.predict(x[108:144])))
 if name=="fixed":selected="linear"
 elif name=="validated":selected=min(val,key=lambda k:(val[k],k))
 else:raise ValueError("unknown strategy")
 return {"selected":selected,"test_mae":float(mean_absolute_error(y[144:],models[selected].predict(x[144:]))),"fits":2,"scope":"deterministic orchestration proxy"}
def run():
 rows=[]
 for seed in (11,23,37,41,53):
  for family in ("linear","quadratic"):
   x,y=task(seed,family)
   for name in ("fixed","validated"):
    try:rows.append({"seed":seed,"family":family,"strategy":name,"status":"PASS",**strategy(name,x,y)})
    except Exception as e:rows.append({"seed":seed,"family":family,"strategy":name,"status":"FAIL","error":type(e).__name__})
 return {"assigned":20,"completed":sum(r["status"]=="PASS" for r in rows),"rows":rows}
