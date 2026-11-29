import unittest,runpy
m=runpy.run_path("labs/29/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  x,y=m["data"]()
  a,s,p=m["select"](x,y)
  changed=y.copy();changed[144:]+=100
  b,t,q=m["select"](x,changed)
  self.assertEqual((a,s),(b,t))
  self.assertEqual(p.predict(x[144:]).tolist(),q.predict(x[144:]).tolist())
  self.assertEqual(m["run"]()["selected"],a)
