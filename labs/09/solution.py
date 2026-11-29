from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import balanced_accuracy_score
def run(seed=42):
 x,y=make_classification(n_samples=400,n_features=8,n_informative=5,n_redundant=0,random_state=seed)
 a,b,c,d=train_test_split(x,y,test_size=.25,stratify=y,random_state=seed)
 models={"tree":DecisionTreeClassifier(max_depth=4,random_state=seed),"forest":RandomForestClassifier(n_estimators=40,max_depth=5,random_state=seed,n_jobs=1)}
 return {k:float(balanced_accuracy_score(d,v.fit(a,c).predict(b))) for k,v in models.items()}
