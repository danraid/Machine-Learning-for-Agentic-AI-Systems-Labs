import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import balanced_accuracy_score
def run(seed=42):
 x,y=make_classification(n_samples=320,n_features=4,n_informative=3,n_redundant=0,random_state=seed)
 x=x*np.array([1,100,10,.01])
 a,b,c,d=train_test_split(x,y,stratify=y,test_size=.25,random_state=seed)
 models={"svm":SVC(),"knn":KNeighborsClassifier(n_neighbors=5)}
 return {k:float(balanced_accuracy_score(d,make_pipeline(StandardScaler(),v).fit(a,c).predict(b))) for k,v in models.items()}
