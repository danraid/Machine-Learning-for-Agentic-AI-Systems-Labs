import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score,brier_score_loss,f1_score,precision_score,recall_score,confusion_matrix
def data(seed=42):
 r=np.random.default_rng(seed);x=r.normal(size=(1200,5))
 logits=-.6+.9*x[:,0]-.7*x[:,1]+.5*x[:,2]+.3*x[:,3]
 y=(r.random(len(x))<1/(1+np.exp(-logits))).astype(int)
 return x,y
def train_select(x,y):
 model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500)).fit(x[:720],y[:720])
 p=model.predict_proba(x[720:960])[:,1]
 scores={t:float(f1_score(y[720:960],p>=t,zero_division=0)) for t in (.2,.3,.4,.5,.6,.7,.8)}
 threshold=min(scores,key=lambda t:(-scores[t],t))
 return model,threshold,scores
def run(seed=42):
 x,y=data(seed);model,t,val=train_select(x,y);p=model.predict_proba(x[960:])[:,1];pred=p>=t;truth=y[960:]
 return {"scope":"synthetic churn","test_n":len(truth),"threshold":t,"validation_f1":{str(k):v for k,v in val.items()},"auc":float(roc_auc_score(truth,p)),"brier":float(brier_score_loss(truth,p)),"precision":float(precision_score(truth,pred,zero_division=0)),"recall":float(recall_score(truth,pred,zero_division=0)),"confusion_matrix":confusion_matrix(truth,pred,labels=[0,1]).tolist()}
