import numpy as np
from sklearn.linear_model import LogisticRegression
def run(seed=42,k=3):
 if type(k) is not int or not 1<=k<=8:raise ValueError("invalid budget")
 r=np.random.default_rng(seed);x=r.uniform(0,1,(100,8,3))
 # Columns: semantic affinity, recency, reliability; all items cost one slot.
 probability=1/(1+np.exp(-(-3+4*x[:,:,0]+.4*x[:,:,1]+1.5*x[:,:,2])))
 labels=(r.random((100,8))<probability).astype(int)
 model=LogisticRegression().fit(x[:70].reshape(-1,3),labels[:70].ravel())
 p=model.predict_proba(x[70:].reshape(-1,3))[:,1].reshape(30,8)
 selected=np.argsort(-p,axis=1,kind="stable")[:,:k]
 recent=np.argsort(-x[70:,:,1],axis=1,kind="stable")[:,:k]
 actual=labels[70:];rows=np.arange(30)[:,None]
 return {"selected":selected.tolist(),"mean_relevant":float(actual[rows,selected].sum(axis=1).mean()),"recency_mean_relevant":float(actual[rows,recent].sum(axis=1).mean()),"requests":30,"budget_slots":k}
