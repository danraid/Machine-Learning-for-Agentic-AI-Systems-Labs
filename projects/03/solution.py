import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.metrics import precision_score,recall_score,confusion_matrix
def data(seed=42):
 r=np.random.default_rng(seed)
 train=r.normal(0,1,(500,4));cal=r.normal(0,1,(200,4))
 test=np.vstack([r.normal(0,1,(240,4)),r.normal(4,1,(60,4))]);y=np.r_[np.zeros(240,dtype=int),np.ones(60,dtype=int)]
 idx=r.permutation(len(y));return train,cal,test[idx],y[idx]
def fit(train,cal,seed=42):
 model=IsolationForest(n_estimators=60,random_state=seed,n_jobs=1).fit(train)
 threshold=float(np.quantile(-model.score_samples(cal),.95,method="higher"))
 return model,threshold
def run(seed=42):
 train,cal,test,y=data(seed);model,threshold=fit(train,cal,seed)
 p=-model.score_samples(test)>threshold
 tn,fp,fn,tp=map(int,confusion_matrix(y,p,labels=[0,1]).ravel())
 return {"scope":"synthetic sensor readings","train_n":len(train),"calibration_n":len(cal),"test_n":len(y),"threshold":threshold,"nominal_alert_rate":.05,"false_positive_rate":fp/(tn+fp),"recall":float(recall_score(y,p,zero_division=0)),"precision":float(precision_score(y,p,zero_division=0)),"counts":{"tn":tn,"fp":fp,"fn":fn,"tp":tp}}
