def execute(tools,budget=3):
 if type(budget) is not int or budget<0:raise ValueError("invalid budget")
 history=[];state={}
 for operation in ("profile","train","evaluate"):
  if len(history)>=budget:return {"state":"BUDGET_EXHAUSTED","history":history}
  try:
   state[operation]=tools[operation](dict(state))
   history.append({"operation":operation,"status":"PASS"})
  except Exception as e:
   history.append({"operation":operation,"status":"FAIL","error":type(e).__name__})
   return {"state":"FAILED","history":history}
 return {"state":"COMPLETE","history":history,"result":state["evaluate"]}
def fixtures():
 return {"profile":lambda s:{"rows":100},"train":lambda s:{"model_id":"fixture"},"evaluate":lambda s:{"model_id":s["train"]["model_id"]}}
