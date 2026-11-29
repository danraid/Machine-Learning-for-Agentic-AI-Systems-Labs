import numpy as np
from sklearn.ensemble import RandomForestRegressor
def data(seed=42):
 r=np.random.default_rng(seed);x=r.uniform(0,1,(600,3))
 difficulty=x[:,0];size=x[:,1]
 utility=np.column_stack([.15+1.6*difficulty+.2*size,.65+.25*difficulty+.1*size])+r.normal(0,.04,(600,2))
 return x,utility
def route(x,y):
 models=[RandomForestRegressor(n_estimators=30,max_depth=5,random_state=42,n_jobs=1).fit(x[:360],y[:360,j]) for j in range(2)]
 fixed=int(np.argmin(y[360:480].mean(axis=0)))
 est=np.column_stack([m.predict(x[480:]) for m in models])
 chosen=np.argmin(est,axis=1);actual=y[480:]
 return {"routed_utility":float(actual[np.arange(len(chosen)),chosen].mean()),"fixed_utility":float(actual[:,fixed].mean()),"fixed_route":fixed,"routes":chosen.tolist(),"test_n":len(chosen)}
def run(seed=42):return route(*data(seed))
