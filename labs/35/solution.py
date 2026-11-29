import json,math
from http.server import BaseHTTPRequestHandler,HTTPServer
def predict(args):
 if not isinstance(args,dict) or set(args)!={"values"}:raise ValueError("invalid request")
 xs=args["values"]
 if not isinstance(xs,list) or not 1<=len(xs)<=1000 or any(type(x) not in (int,float) or not math.isfinite(x) or abs(x)>1e8 for x in xs):raise ValueError("invalid values")
 return {"model_id":"illustrative-linear-v1","predictions":[1+2*x for x in xs]}
def server():
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*args):pass
  def setup(self):
   super().setup();self.connection.settimeout(5)
  def reply(self,status,data):
   raw=json.dumps(data,allow_nan=False).encode()
   self.send_response(status);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(raw)));self.end_headers();self.wfile.write(raw)
  def do_POST(self):
   if self.path!="/v1/predict":return self.reply(404,{"error":"unknown route"})
   if self.headers.get("Origin") or self.headers.get("Host","").split(":")[0] not in {"localhost","127.0.0.1"}:return self.reply(403,{"error":"local clients only"})
   try:
    n=int(self.headers.get("Content-Length","-1"))
    if not 0<n<=65536:return self.reply(413,{"error":"invalid size"})
    if self.headers.get_content_type()!="application/json" or self.headers.get("Transfer-Encoding"):return self.reply(415,{"error":"JSON required"})
    self.reply(200,predict(json.loads(self.rfile.read(n))))
   except (ValueError,TypeError,OverflowError):self.reply(400,{"error":"invalid request"})
 return HTTPServer(("127.0.0.1",0),Handler)
