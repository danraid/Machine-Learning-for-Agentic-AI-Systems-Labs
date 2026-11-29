import unittest,runpy
m=runpy.run_path("projects/06/solution.py")
class ProjectTest(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(sum(a[k] for k in ("false_positive","false_negative","true_positive","true_negative")),240)
  self.assertEqual(a["alert_cost"],5*a["false_negative"]+a["false_positive"])
  self.assertTrue(0<=a["auc"]<=1 and 0<=a["brier"]<=1)
  x,y=m["data"]();_,t,v=m["choose"](x,y);y[960:]=1-y[960:]
  _,q,w=m["choose"](x,y);self.assertEqual((t,v),(q,w))
