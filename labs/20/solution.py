import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
def numeric_prediction(seed=42):
 r=np.random.default_rng(seed);x=r.uniform(-3,3,(200,1));y=2*x[:,0]+1+r.normal(0,.2,200)
 model=LinearRegression().fit(x[:150],y[:150])
 p=model.predict(x[150:])
 return {"predictions":p.tolist(),"test_mae":float(mean_absolute_error(y[150:],p)),"scope":"synthetic"}
def explain_stub(receipt):
 return {"kind":"deterministic_stub_not_llm","text":"The numeric model returned "+str(len(receipt["predictions"]))+" estimates."}
