import math
def entropy(p):
 if not 0<=p<=1:raise ValueError("invalid probability")
 return -sum(x*math.log2(x) for x in (p,1-p) if x>0)
def bce(y,p):
 if len(y)!=len(p) or not y or any(a not in (0,1) for a in y) or any(not 0<=b<=1 for b in p):raise ValueError("invalid inputs")
 q=[min(1-1e-12,max(1e-12,b)) for b in p]
 return -sum(a*math.log(b)+(1-a)*math.log1p(-b) for a,b in zip(y,q))/len(y)
def mse(y,p):
 if len(y)!=len(p) or not y:raise ValueError("incompatible inputs")
 return sum((a-b)**2 for a,b in zip(y,p))/len(y)
