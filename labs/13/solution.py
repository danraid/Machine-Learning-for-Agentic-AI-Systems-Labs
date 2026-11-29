import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
def run(seed=42):
 rng=np.random.default_rng(seed);t=np.arange(180)
 y=.04*t+2*np.sin(2*np.pi*t/12)+rng.normal(0,.15,len(t))
 cut=144;lag=12
 x=np.array([y[i-lag:i] for i in range(lag,cut)])
 model=LinearRegression().fit(x,y[lag:cut])
 pred=[float(model.predict([y[i-lag:i]])[0]) for i in range(cut,len(y))]
 base=[y[i-lag] for i in range(cut,len(y))]
 return {"train_end":cut,"test_n":len(pred),"mae":float(mean_absolute_error(y[cut:],pred)),"seasonal_mae":float(mean_absolute_error(y[cut:],base))}
