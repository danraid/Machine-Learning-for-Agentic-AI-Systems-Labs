import json,subprocess
IMAGE="agentic-ml-lab32:ci"
def run(values):
 if not isinstance(values,list) or not 1<=len(values)<=1000:raise ValueError("invalid batch")
 create=subprocess.run(["docker","create","-i","--network","none","--read-only","--cap-drop","ALL","--security-opt","no-new-privileges:true","--memory","128m","--cpus","0.5","--pids-limit","32",IMAGE],capture_output=True,text=True,timeout=10,check=True)
 cid=create.stdout.strip()
 try:
  info=json.loads(subprocess.run(["docker","inspect",cid],capture_output=True,text=True,timeout=10,check=True).stdout)[0]
  h=info["HostConfig"]
  checks={"network_none":h["NetworkMode"]=="none","read_only":h["ReadonlyRootfs"],"cap_drop_all":"ALL" in h["CapDrop"],"memory":h["Memory"]==128*1024*1024,"cpu":h["NanoCpus"]==500000000,"pids":h["PidsLimit"]==32,"no_new_privileges":any("no-new-privileges" in s for s in h["SecurityOpt"]),"nonroot_config":info["Config"]["User"]=="65534:65534"}
  if not all(checks.values()):raise RuntimeError("unexpected container policy")
  raw=json.dumps({"values":values},allow_nan=False)
  p=subprocess.run(["docker","start","-a","-i",cid],input=raw,capture_output=True,text=True,timeout=15,check=True)
  return {"result":json.loads(p.stdout),"checks":checks,"image_id":info["Image"]}
 finally:subprocess.run(["docker","rm","-f",cid],capture_output=True,timeout=10,check=True)
