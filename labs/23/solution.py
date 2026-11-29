import hashlib,json,re
PATTERN=re.compile(r"train regression on synthetic-1 to predict y using (mae|rmse) seed ([0-9]{1,10})",re.I)
def propose(prompt):
 if not isinstance(prompt,str) or len(prompt)>240:raise ValueError("invalid prompt")
 match=PATTERN.fullmatch(prompt.strip())
 if match is None:raise ValueError("unsupported request")
 metric,seed=match.groups();seed=int(seed)
 if seed>2**32-1:raise ValueError("invalid seed")
 spec={"task":"regression","dataset":"synthetic-1","target":"y","metric":metric.lower(),"seed":seed,"split":"random"}
 return {"spec":spec,"sha256":hashlib.sha256(json.dumps(spec,sort_keys=True).encode()).hexdigest()}
