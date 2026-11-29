import numpy as np
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor,GradientBoostingRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures,StandardScaler
from sklearn.metrics import mean_absolute_error
def data(seed=42):
 r=np.random.default_rng(seed);x=r.uniform(-3,3,(500,3));y=2*x[:,0]+x[:,1]**2-.5*x[:,2]+r.normal(0,.3,500)
 return x,y
def search(x,y,budget=4,seed=42):
 if type(budget) is not int or not 1<=budget<=4:raise ValueError("invalid fit budget")
 candidates=[("ridge",make_pipeline(StandardScaler(),Ridge())),("polynomial",make_pipeline(PolynomialFeatures(2,include_bias=False),StandardScaler(),Ridge())),("forest",RandomForestRegressor(n_estimators=40,max_depth=6,random_state=seed,n_jobs=1)),("boosting",GradientBoostingRegressor(n_estimators=50,max_depth=3,random_state=seed))]
 rows=[];models={}
 for name,model in candidates[:budget]:
  try:
   model.fit(x[:300],y[:300]);score=float(mean_absolute_error(y[300:400],model.predict(x[300:400])))
   models[name]=model;rows.append({"candidate":name,"status":"PASS","validation_mae":score})
  except Exception as e:rows.append({"candidate":name,"status":"FAIL","error":type(e).__name__})
 ok=[r for r in rows if r["status"]=="PASS"]
 if not ok or "ridge" not in models:raise RuntimeError("no valid baseline/selection")
 chosen=min(ok,key=lambda r:(r["validation_mae"],r["candidate"]))["candidate"]
 return chosen,rows,models
def run(seed=42,budget=4):
 x,y=data(seed);selected,rows,models=search(x,y,budget,seed)
 losses={k:float(mean_absolute_error(y[400:],models[k].predict(x[400:]))) for k in {selected,"ridge"}}
 return {"scope":"deterministic orchestration proxy","budget":budget,"attempts":rows,"selected":selected,"test_n":100,"test_mae":losses[selected],"fixed_ridge_mae":losses["ridge"]}
