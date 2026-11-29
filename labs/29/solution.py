import numpy as np
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error
def data(seed=42):
 r=np.random.default_rng(seed);x=r.normal(size=(180,2));y=2*x[:,0]+r.normal(0,.3,180)
 return x,y
def select(x,y,budget=3):
 if type(budget) is not int or not 1<=budget<=3:raise ValueError("invalid budget")
 candidates=[("mean",DummyRegressor()),("ridge",Ridge()),("tree",DecisionTreeRegressor(max_depth=3,random_state=42))]
 scores={};models={}
 for name,model in candidates[:budget]:
  model.fit(x[:108],y[:108]);models[name]=model
  scores[name]=float(mean_absolute_error(y[108:144],model.predict(x[108:144])))
 best=min(scores,key=lambda k:(scores[k],k))
 return best,scores,models[best]
def run(seed=42):
 x,y=data(seed);best,scores,model=select(x,y)
 return {"selected":best,"validation":scores,"test_mae":float(mean_absolute_error(y[144:],model.predict(x[144:])))}
