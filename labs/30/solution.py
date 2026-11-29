import hashlib,json,math,statistics
def evaluate(expected_ids,labels,prediction_receipt,baseline):
 if not expected_ids or len(set(expected_ids))!=len(expected_ids) or prediction_receipt.get("row_ids")!=expected_ids:raise ValueError("row mismatch")
 p=prediction_receipt.get("predictions")
 if not isinstance(p,list) or not len(p)==len(labels)==len(expected_ids):raise ValueError("length mismatch")
 if any(type(x) not in (int,float) or not math.isfinite(x) for x in labels+p+[baseline]):raise ValueError("invalid values")
 score=statistics.mean(abs(a-b) for a,b in zip(labels,p))
 reference=statistics.mean(abs(a-baseline) for a in labels)
 return {"mae":score,"baseline_mae":reference,"n":len(labels),"prediction_sha256":hashlib.sha256(json.dumps(prediction_receipt,sort_keys=True,allow_nan=False).encode()).hexdigest(),"scope":"held-out evaluation"}
