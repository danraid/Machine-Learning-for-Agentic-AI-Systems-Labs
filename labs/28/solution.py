import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
def prepare(train,test):
 train=np.asarray(train,dtype=float);test=np.asarray(test,dtype=float)
 if train.ndim!=2 or test.ndim!=2 or train.shape[1]!=test.shape[1] or np.any(np.all(np.isnan(train),axis=0)):raise ValueError("invalid feature matrix")
 pipe=make_pipeline(SimpleImputer(strategy="median"),StandardScaler())
 a=pipe.fit_transform(train);b=pipe.transform(test)
 return {"train":a.tolist(),"test":b.tolist(),"imputer":pipe[0].statistics_.tolist(),"scale_mean":pipe[1].mean_.tolist()}
