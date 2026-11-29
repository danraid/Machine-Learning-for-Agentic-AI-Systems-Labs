import json,sys,unittest
from pathlib import Path
from mcp import Client
from mcp.client.stdio import StdioServerParameters
class TestMCP(unittest.IsolatedAsyncioTestCase):
 async def test_stdio(self):
  path=str(Path(__file__).resolve().parents[1]/"labs/27/solution.py")
  async with Client(StdioServerParameters(command=sys.executable,args=[path])) as client:
   tools=await client.list_tools()
   self.assertEqual({t.name for t in tools.tools},{"predict"})
   r=await client.call_tool("predict",{"x":3.0})
   self.assertFalse(r.is_error,r.content)
   if r.structured_content is not None:
    obj=r.structured_content
    if isinstance(obj,dict) and set(obj)=={"result"} and isinstance(obj["result"],str):obj=json.loads(obj["result"])
   else:
    self.assertEqual(len(r.content),1)
    obj=json.loads(r.content[0].text)
   self.assertEqual(obj["prediction"],7.0)
   self.assertEqual(obj["scope"],"fixed illustrative predictor")
   bad=await client.call_tool("predict",{"x":1001.0})
   self.assertTrue(bad.is_error)
