import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
def run(seed=42):
 r=np.random.default_rng(seed)
 def window(n,mean,slope):
  x=r.normal(mean,1,(n,1));y=1+slope*x[:,0]+r.normal(0,.2,n);return x,y
 x,y=window(160,0,2);monitor,_=window(100,3,-1)
 recent,ry=window(160,3,-1);valid,vy=window(80,3,-1);test,ty=window(80,3,-1)
 historical=LinearRegression().fit(x,y)
 shift=float(abs(monitor.mean()-x.mean())/(x.std() or 1))
 alert=shift>1.0
 candidate=LinearRegression().fit(recent,ry) if alert else historical
 validation={"historical":float(mean_absolute_error(vy,historical.predict(valid))),"candidate":float(mean_absolute_error(vy,candidate.predict(valid)))}
 selected="candidate" if alert and validation["candidate"]<validation["historical"] else "historical"
 final=candidate if selected=="candidate" else historical
 return {"standardised_mean_shift":shift,"threshold":1.0,"alert":bool(alert),"validation_mae":validation,"selected":selected,"test_mae":float(mean_absolute_error(ty,final.predict(test))),"test_n":len(ty)}
