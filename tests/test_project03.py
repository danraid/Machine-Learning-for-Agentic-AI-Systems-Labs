import unittest,runpy
m=runpy.run_path("projects/03/solution.py")
class ProjectTest(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(sum(a["counts"].values()),300)
  self.assertEqual(a["counts"]["tn"]+a["counts"]["fp"],240)
  self.assertTrue(all(0<=a[k]<=1 for k in ("recall","precision","false_positive_rate")))
  self.assertEqual(a,m["run"]())
