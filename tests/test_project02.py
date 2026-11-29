import unittest,runpy
m=runpy.run_path("projects/02/solution.py")
class ProjectTest(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(sum(sum(row) for row in a["confusion_matrix"]),240)
  self.assertTrue(all(0<=a[k]<=1 for k in ("auc","brier","precision","recall")))
  x,y=m["data"]();_,t,v=m["train_select"](x,y)
  y[960:]=1-y[960:]
  _,q,w=m["train_select"](x,y)
  self.assertEqual((t,v),(q,w))
