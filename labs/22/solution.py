PRESETS={"quick":{"seed":42,"max_candidates":2},"extended":{"seed":42,"max_candidates":4}}
ROUTES={"regression":"regression_specialist","classification":"classification_specialist"}
def prepare(task,preset):
 if task not in ROUTES or preset not in PRESETS:raise ValueError("unknown capability")
 return {"specialist":ROUTES[task],"skill":"bounded_model_search","parameters":dict(PRESETS[preset])}
def dispatch(plan,workers):
 expected=prepare("regression" if plan.get("specialist")=="regression_specialist" else "classification","quick") if plan.get("specialist") in ROUTES.values() else None
 if expected is None or plan.get("skill")!="bounded_model_search" or plan.get("parameters") not in PRESETS.values():raise ValueError("invalid plan")
 return workers[plan["specialist"]](dict(plan["parameters"]))
