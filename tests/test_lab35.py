import unittest,runpy
m=runpy.run_path("labs/35/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  import threading,urllib.request,urllib.error,json
  s=m["server"]();t=threading.Thread(target=s.serve_forever,daemon=True);t.start()
  try:
   base="http://127.0.0.1:"+str(s.server_address[1])
   def post(path,payload):
    req=urllib.request.Request(base+path,data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=10) as r:return json.load(r)
   self.assertEqual(post("/v1/predict",{"values":[0,1,2]})["predictions"],[1,3,5])
   with self.assertRaises(urllib.error.HTTPError) as e:post("/v1/predict",{"values":[1],"command":"shell"})
   self.assertEqual(e.exception.code,400)
   with self.assertRaises(urllib.error.HTTPError) as e:post("/invalid",{"values":[1]})
   self.assertEqual(e.exception.code,404)
  finally:s.shutdown();t.join();s.server_close()
