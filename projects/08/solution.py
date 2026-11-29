import argparse,json,pathlib,runpy,sqlite3,tempfile,threading,urllib.request
from http.server import BaseHTTPRequestHandler,HTTPServer
LAB=runpy.run_path(str(pathlib.Path(__file__).resolve().parents[2]/"labs/42/solution.py"))
class Platform:
 def __init__(self,path):
  self.db=sqlite3.connect(path)
  self.db.execute("CREATE TABLE IF NOT EXISTS models (id TEXT PRIMARY KEY, receipt TEXT NOT NULL)")
 def propose(self,prompt):return LAB["plan"](prompt)
 def train(self,prompt,approved_id):
  registry={};result=LAB["execute"](prompt,approved_id,registry);ident=result["model_id"]
  receipt=registry[ident]
  if LAB["digest"](receipt)!=ident:raise ValueError("integrity mismatch")
  text=json.dumps(receipt,sort_keys=True,allow_nan=False)
  with self.db:self.db.execute("INSERT OR IGNORE INTO models VALUES (?,?)",(ident,text))
  if self.get(ident)!=receipt:raise ValueError("receipt conflict")
  return result
 def get(self,ident):
  row=self.db.execute("SELECT receipt FROM models WHERE id=?",(ident,)).fetchone()
  if not row:raise ValueError("unknown model")
  receipt=json.loads(row[0])
  if LAB["digest"](receipt)!=ident:raise ValueError("corrupted receipt")
  return receipt
 def predict(self,ident,values):return LAB["predict"]({ident:self.get(ident)},ident,values)
 def close(self):self.db.close()
def server(path):
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*args):pass
  def setup(self):
   super().setup();self.connection.settimeout(5)
  def reply(self,status,body):
   raw=json.dumps(body,allow_nan=False).encode()
   self.send_response(status);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(raw)));self.end_headers();self.wfile.write(raw)
  def do_POST(self):
   if self.path!="/v1/predict":return self.reply(404,{"error":"unknown route"})
   if self.headers.get("Origin") or self.headers.get("Host","").split(":")[0] not in {"127.0.0.1","localhost"}:return self.reply(403,{"error":"local clients only"})
   try:
    n=int(self.headers.get("Content-Length","-1"))
    if not 0<n<=65536:return self.reply(413,{"error":"invalid size"})
    if self.headers.get_content_type()!="application/json" or self.headers.get("Transfer-Encoding"):return self.reply(415,{"error":"JSON required"})
    args=json.loads(self.rfile.read(n))
    if not isinstance(args,dict) or set(args)!={"model_id","values"} or not isinstance(args["model_id"],str):raise ValueError("invalid arguments")
    p=Platform(path)
    try:out=p.predict(args["model_id"],args["values"])
    finally:p.close()
    self.reply(200,{"predictions":out})
   except (ValueError,TypeError,KeyError,OverflowError):self.reply(400,{"error":"invalid request or unknown model"})
 return HTTPServer(("127.0.0.1",0),Handler)
PROMPT="train regression on synthetic-1 to predict y using mae seed 42"
def run():
 with tempfile.TemporaryDirectory() as d:
  db=pathlib.Path(d)/"models.sqlite";p=Platform(db)
  plan=p.propose(PROMPT);trained=p.train(PROMPT,plan["plan_id"]);ident=trained["model_id"];expected=p.predict(ident,[0,1,2]);p.close()
  p=Platform(db)
  try:
   receipt=p.get(ident)
   if p.predict(ident,[0,1,2])!=expected:raise RuntimeError("restart changed predictions")
  finally:p.close()
  s=server(db);t=threading.Thread(target=s.serve_forever,daemon=True);t.start()
  try:
   req=urllib.request.Request("http://127.0.0.1:"+str(s.server_address[1])+"/v1/predict",data=json.dumps({"model_id":ident,"values":[0,1,2]}).encode(),headers={"Content-Type":"application/json"})
   with urllib.request.urlopen(req,timeout=10) as r:pred=json.load(r)["predictions"]
  finally:s.shutdown();t.join();s.server_close()
  if pred!=expected:raise RuntimeError("transport mismatch")
  return {"scope":"local controlled prompt-to-prediction","plan_id":plan["plan_id"],"model_id":ident,"evaluation":receipt["evaluation"],"predictions":pred,"persistence_verified":True,"http_round_trip_verified":True}
