import math,statistics
def profile(values):
 clean=[float(x) for x in values if x is not None]
 if any(not math.isfinite(x) for x in clean):raise ValueError("nonfinite data")
 return {"rows":len(values),"missing":len(values)-len(clean),"observed":len(clean),
 "mean":statistics.mean(clean) if clean else None,"median":statistics.median(clean) if clean else None,
 "min":min(clean) if clean else None,"max":max(clean) if clean else None}
