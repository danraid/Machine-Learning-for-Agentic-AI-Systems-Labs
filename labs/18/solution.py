import math,numpy as np
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge
from sklearn.inspection import permutation_importance
def quantile(residuals,alpha=.1):
 r=sorted(residuals);n=len(r)
 if not n or not 0<alpha<1:raise ValueError("invalid calibration")
 k=math.ceil((n+1)*(1-alpha))
 return r[k-1] if k<=n else float("inf")
def run(seed=42):
 x,y=make_regression(n_samples=500,n_features=5,n_informative=3,noise=12,random_state=seed)
 a,b,c,d=train_test_split(x,y,test_size=.4,random_state=seed)
 cal,te,cy,ty=train_test_split(b,d,test_size=.5,random_state=seed+1)
 model=Ridge().fit(a,c)
 q=quantile(abs(cy-model.predict(cal)))
 pred=model.predict(te)
 imp=permutation_importance(model,cal,cy,n_repeats=5,random_state=seed,scoring="neg_mean_absolute_error")
 return {"importance":imp.importances_mean.tolist(),"half_width":float(q),"test_coverage":float(np.mean(abs(ty-pred)<=q)),"test_n":len(ty)}
