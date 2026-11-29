import numpy as np
from sklearn.linear_model import LogisticRegression,Ridge
from sklearn.metrics import roc_auc_score,brier_score_loss,mean_absolute_error
def run(seed=42):
 r=np.random.default_rng(seed);x=r.normal(size=(500,4))
 prob=1/(1+np.exp(-(.2+1.2*x[:,0]-.7*x[:,1])))
 fail=(r.random(500)<prob).astype(int)
 cost=2+.6*x[:,2]+r.normal(0,.3,500)
 quality=.5+.2*x[:,1]-.1*x[:,3]+r.normal(0,.1,500)
 tr=slice(0,350);te=slice(350,500)
 p=LogisticRegression().fit(x[tr],fail[tr]).predict_proba(x[te])[:,1]
 c=Ridge().fit(x[tr],cost[tr]).predict(x[te])
 q=Ridge().fit(x[tr],quality[tr]).predict(x[te])
 return {"auc":float(roc_auc_score(fail[te],p)),"brier":float(brier_score_loss(fail[te],p)),"cost_proxy_mae":float(mean_absolute_error(cost[te],c)),"quality_proxy_mae":float(mean_absolute_error(quality[te],q)),"test_n":150}
