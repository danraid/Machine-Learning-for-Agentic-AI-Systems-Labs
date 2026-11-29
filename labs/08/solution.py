import math,statistics
def linear(x,y):
 if len(x)!=len(y) or len(x)<2:raise ValueError("invalid samples")
 mx,my=statistics.mean(x),statistics.mean(y)
 var=sum((a-mx)**2 for a in x)
 if not var:raise ValueError("constant feature")
 w=sum((a-mx)*(b-my) for a,b in zip(x,y))/var
 return my-w*mx,w
def sigmoid(z):
 return 1/(1+math.exp(-max(-700,min(700,z))))
def logistic(x,y,lr=.1,steps=500):
 if len(x)!=len(y) or not x or set(y)!={0,1} or lr<=0 or steps<1:raise ValueError("invalid samples")
 b=w=0.
 for _ in range(steps):
  errors=[sigmoid(b+w*a)-t for a,t in zip(x,y)]
  b-=lr*statistics.mean(errors)
  w-=lr*statistics.mean(e*a for e,a in zip(errors,x))
 return b,w
