import numpy as np
from sklearn.linear_model import LogisticRegression
def data(seed=42):
 r=np.random.default_rng(seed);x=r.uniform(0,1,(180,10,3))
 relevance=1/(1+np.exp(-(-3+4*x[:,:,0]+.4*x[:,:,1]+1.5*x[:,:,2])))
 labels=(r.random((180,10))<relevance).astype(int)
 tokens=r.integers(20,101,(180,10));allowed=(r.random((180,10))>.15)&(r.random((180,10))>.1)
 return x,labels,tokens,allowed
def select(scores,tokens,allowed,budget):
 chosen=[];remaining=budget
 eligible=[i for i in range(len(scores)) if allowed[i]]
 for i in sorted(eligible,key=lambda j:(-scores[j]/tokens[j],j)):
  if tokens[i]<=remaining:chosen.append(i);remaining-=int(tokens[i])
 return chosen
def run(seed=42,budget=180):
 if type(budget) is not int or not 1<=budget<=1000:raise ValueError("invalid token budget")
 x,y,tokens,allowed=data(seed)
 model=LogisticRegression().fit(x[:120][allowed[:120]],y[:120][allowed[:120]])
 p=model.predict_proba(x[120:].reshape(-1,3))[:,1].reshape(60,10)
 def measure(scores):
  picks=[select(s,t,a,budget) for s,t,a in zip(scores,tokens[120:],allowed[120:])]
  used=[sum(int(tokens[120+i,j]) for j in row) for i,row in enumerate(picks)]
  relevant=[sum(int(y[120+i,j]) for j in row) for i,row in enumerate(picks)]
  return {"requests":len(picks),"mean_relevant":float(np.mean(relevant)),"mean_tokens":float(np.mean(used)),"max_tokens":max(used),"violations":sum(not bool(allowed[120+i,j]) for i,row in enumerate(picks) for j in row),"selections":picks}
 return {"scope":"synthetic relevance and policy simulation","budget":budget,"learned":measure(p),"recency":measure(x[120:,:,1])}
