import numpy as np
from sklearn.ensemble import RandomForestRegressor
COST=np.array([.15,.45,.8])
def data(seed=42):
 r=np.random.default_rng(seed);x=r.uniform(0,1,(900,4));d=x[:,0]
 loss=np.column_stack([.15+1.6*d,.35+.65*d,.45+.12*d])+r.normal(0,.04,(900,3))
 utility=loss+.25*COST
 caps=np.array([.1,.2,.5,.9])[r.integers(0,4,len(x))]
 return x,utility,caps
def feasible_choice(est,cap):
 est=np.asarray(est,dtype=float)
 if est.shape!=COST.shape or not np.all(np.isfinite(est)) or isinstance(cap,(bool,np.bool_)) or not isinstance(cap,(int,float,np.integer,np.floating)) or not np.isfinite(cap) or cap<0:raise ValueError("invalid routing input")
 allowed=np.flatnonzero(COST<=cap)
 return int(allowed[np.argmin(est[allowed])]) if len(allowed) else -1
def run(seed=42):
 x,y,caps=data(seed)
 models=[RandomForestRegressor(n_estimators=35,max_depth=5,random_state=seed,n_jobs=1).fit(x[:540],y[:540,j]) for j in range(3)]
 fixed=y[540:720].mean(axis=0);est=np.column_stack([m.predict(x[720:]) for m in models])
 chosen=[feasible_choice(p,c) for p,c in zip(est,caps[720:])]
 baseline=[feasible_choice(fixed,c) for c in caps[720:]]
 def score(routes):
  ok=[i for i,j in enumerate(routes) if j>=0]
  return {"assigned":len(routes),"completed":len(ok),"abstained":len(routes)-len(ok),"mean_utility":float(np.mean([y[720+i,j] for i,j in enumerate(routes) if j>=0])) if ok else None,"cost_violations":sum(bool(COST[j]>caps[720+i]) for i,j in enumerate(routes) if j>=0)}
 return {"scope":"synthetic route utility proxy","routed":score(chosen),"fixed":score(baseline),"routes":chosen,"test_caps":caps[720:].tolist()}
