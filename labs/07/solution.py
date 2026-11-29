import math,statistics
def fit(train):
 observed=[float(x) for x in train if x is not None]
 if not observed or any(not math.isfinite(x) for x in observed):raise ValueError("invalid training data")
 impute=statistics.median(observed)
 filled=[impute if x is None else float(x) for x in train]
 return {"impute":impute,"mean":statistics.mean(filled),"scale":statistics.pstdev(filled) or 1.}
def transform(values,params):
 return [((params["impute"] if x is None else float(x))-params["mean"])/params["scale"] for x in values]
