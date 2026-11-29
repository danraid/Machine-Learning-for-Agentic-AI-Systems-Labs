import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
def worker(spec):
 rng=np.random.default_rng(spec["seed"]);x=rng.normal(size=(100,1));y=1+3*x[:,0]+rng.normal(0,.1,100)
 model=LinearRegression().fit(x[:80],y[:80])
 return {"metric":"mae","test_mae":float(mean_absolute_error(y[80:],model.predict(x[80:]))),"test_n":20}
def submit(spec,execute=worker):
 if not isinstance(spec,dict) or set(spec)!={"task","dataset","seed"}:raise ValueError("invalid job")
 if spec["task"]!="regression" or spec["dataset"]!="synthetic-1" or type(spec["seed"]) is not int or not 0<=spec["seed"]<2**32:raise ValueError("unsupported job")
 return execute(dict(spec))
