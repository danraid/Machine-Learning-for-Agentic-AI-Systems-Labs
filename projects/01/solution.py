import numpy as np
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error
def data(seed=42):
 r=np.random.default_rng(seed);t=np.arange(360)
 promo=(r.random(len(t))<.2).astype(int)
 y=80+.12*t+9*np.sin(2*np.pi*t/7)+15*promo+r.normal(0,3,len(t))
 return y,promo
def design(y,promo):
 rows=[]
 for t in range(14,len(y)):
  rows.append([t,np.sin(2*np.pi*t/7),np.cos(2*np.pi*t/7),promo[t],y[t-1],y[t-7],y[t-14]])
 return np.asarray(rows)
def fit(y,promo,cut=280):
 if not 14<cut<len(y):raise ValueError("invalid cutoff")
 x=design(y[:cut],promo[:cut])
 return make_pipeline(StandardScaler(),Ridge(alpha=1.)).fit(x,y[14:cut])
def run(seed=42):
 y,promo=data(seed);cut=280
 model=fit(y,promo,cut)
 x=design(y,promo)[cut-14:];actual=y[cut:];pred=model.predict(x);baseline=y[cut-7:-7]
 return {"scope":"synthetic rolling one-step","train_n":cut-14,"test_n":len(actual),"test_start":cut,"mae":float(mean_absolute_error(actual,pred)),"seasonal_naive_mae":float(mean_absolute_error(actual,baseline)),"promotion_mae":float(mean_absolute_error(actual[promo[cut:]==1],pred[promo[cut:]==1])),"predictions":pred.tolist()}
