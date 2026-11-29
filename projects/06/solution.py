import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score,brier_score_loss,confusion_matrix
def data(seed=42):
 r=np.random.default_rng(seed);x=r.normal(size=(1200,4))
 risk=1/(1+np.exp(-(-1+1.1*x[:,0]+.8*x[:,1]-.7*x[:,2])))
 y=(r.random(len(x))<risk).astype(int)
 return x,y
def cost(y,p):
 return int(5*np.sum((y==1)&(~p))+np.sum((y==0)&p))
def choose(x,y):
 model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500)).fit(x[:720],y[:720])
 p=model.predict_proba(x[720:960])[:,1]
 costs={t:cost(y[720:960],p>=t) for t in (.1,.2,.3,.4,.5,.6,.7,.8,.9)}
 t=min(costs,key=lambda t:(costs[t],t))
 return model,t,costs
def run(seed=42):
 x,y=data(seed);model,t,validation=choose(x,y)
 truth=y[960:];p=model.predict_proba(x[960:])[:,1];pred=p>=t
 tn,fp,fn,tp=map(int,confusion_matrix(truth,pred,labels=[0,1]).ravel())
 return {"scope":"synthetic pre-execution risk","threshold":t,"test_n":len(truth),"validation_cost":{str(k):v for k,v in validation.items()},"auc":float(roc_auc_score(truth,p)),"brier":float(brier_score_loss(truth,p)),"false_positive":fp,"false_negative":fn,"true_positive":tp,"true_negative":tn,"alert_cost":cost(truth,pred),"no_alert_cost":cost(truth,np.zeros(len(truth),dtype=bool))}
