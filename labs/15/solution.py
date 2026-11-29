import hashlib,json,statistics
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
def run(seeds=(11,23,37,41,53)):
 if len(seeds)<2 or len(set(seeds))!=len(seeds):raise ValueError("distinct seeds required")
 rows=[]
 for seed in seeds:
  x,y=make_regression(n_samples=200,n_features=4,noise=12,random_state=seed)
  a,b=train_test_split(list(range(len(y))),test_size=.2,random_state=seed)
  p=Ridge().fit(x[a],y[a]).predict(x[b])
  rows.append({"seed":seed,"split_sha256":hashlib.sha256(json.dumps([a,b]).encode()).hexdigest(),"mae":float(mean_absolute_error(y[b],p))})
 return {"assigned":len(seeds),"rows":rows,"mean":statistics.mean(r["mae"] for r in rows),"sd":statistics.stdev(r["mae"] for r in rows)}
