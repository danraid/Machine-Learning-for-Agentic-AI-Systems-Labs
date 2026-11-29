import json,math
from mcp.server import MCPServer
def build_server():
 server=MCPServer("Synthetic prediction lab")
 @server.tool()
 def predict(x:float)->str:
  """Evaluate an illustrative fixed linear predictive function."""
  if not math.isfinite(x) or abs(x)>1000:raise ValueError("invalid feature")
  return json.dumps({"prediction":1+2*x,"scope":"fixed illustrative predictor"},allow_nan=False)
 return server
if __name__=="__main__":build_server().run()
