from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
def run(seed=42):
 x,y=make_regression(n_samples=400,n_features=6,noise=10.,random_state=seed)
 a,b,c,d=train_test_split(x,y,test_size=.25,random_state=seed)
 models={"sklearn":GradientBoostingRegressor(n_estimators=40,random_state=seed),
 "xgboost":XGBRegressor(n_estimators=40,max_depth=3,n_jobs=1,random_state=seed),
 "lightgbm":LGBMRegressor(n_estimators=40,num_leaves=15,n_jobs=1,random_state=seed,verbosity=-1)}
 return {k:float(mean_absolute_error(d,v.fit(a,c).predict(b))) for k,v in models.items()}
