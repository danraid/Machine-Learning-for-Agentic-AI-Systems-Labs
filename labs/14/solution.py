import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.metrics import log_loss,accuracy_score
def run(seed=42):
 x,y=make_moons(n_samples=400,noise=.16,random_state=seed)
 a,b,c,d=train_test_split(x,y,stratify=y,test_size=.25,random_state=seed)
 p=make_pipeline(StandardScaler(),MLPClassifier(hidden_layer_sizes=(16,8),solver="lbfgs",max_iter=600,random_state=seed))
 p.fit(a,c);probs=p.predict_proba(b)
 return {"layer_shapes":[list(v.shape) for v in p[-1].coefs_],"accuracy":float(accuracy_score(d,p.predict(b))),"log_loss":float(log_loss(d,probs)),"probabilities_valid":bool(np.allclose(probs.sum(axis=1),1))}
