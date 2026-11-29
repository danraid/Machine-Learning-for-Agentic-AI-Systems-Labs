import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
def run(seed=42):
 r=np.random.default_rng(seed);n=500
 g=r.integers(0,2,n);x=r.normal(size=(n,2));y=(x[:,0]+.5*x[:,1]+.5*g+r.normal(0,1.3,n)>0).astype(int)
 tr,te=train_test_split(np.arange(n),test_size=.3,random_state=seed,stratify=y)
 clean=LogisticRegression().fit(x[tr],y[tr]).predict(x[te])
 leaked=np.column_stack([x,y])
 invalid=LogisticRegression(C=100).fit(leaked[tr],y[tr]).predict(leaked[te])
 return {"clean_accuracy":float(accuracy_score(y[te],clean)),"invalid_leaked_accuracy":float(accuracy_score(y[te],invalid)),
 "leaked_valid_for_selection":False,"groups":{str(k):{"n":int(sum(g[te]==k)),"accuracy":float(accuracy_score(y[te][g[te]==k],clean[g[te]==k]))} for k in (0,1)}}
