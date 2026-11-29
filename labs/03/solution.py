import math,random,statistics
def bernoulli(n,p,seed=42):
 if n<2 or not 0<=p<=1:raise ValueError("invalid experiment")
 rng=random.Random(seed)
 return [int(rng.random()<p) for _ in range(n)]
def summarise(x):
 if len(x)<2:raise ValueError("at least two observations")
 return {"mean":statistics.mean(x),"variance":statistics.variance(x),"se":statistics.stdev(x)/math.sqrt(len(x))}
