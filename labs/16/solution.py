from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split,StratifiedKFold,cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
def run(seed=42):
 x,y=make_classification(n_samples=400,n_features=6,random_state=seed)
 a,b,c,d=train_test_split(x,y,test_size=.2,stratify=y,random_state=seed)
 pipe=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500))
 cv=StratifiedKFold(5,shuffle=True,random_state=seed)
 scores=cross_val_score(pipe,a,c,scoring="roc_auc",cv=cv)
 test=roc_auc_score(d,pipe.fit(a,c).predict_proba(b)[:,1])
 return {"folds":scores.tolist(),"test_auc":float(test),"development_n":len(c),"test_n":len(d)}
