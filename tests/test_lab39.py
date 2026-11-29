import unittest,runpy
m=runpy.run_path("labs/39/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a,m["run"]())
  self.assertTrue(0<=a["auc"]<=1 and 0<=a["brier"]<=1)
  self.assertGreaterEqual(a["cost_proxy_mae"],0)
  self.assertGreaterEqual(a["quality_proxy_mae"],0)
  self.assertEqual(a["test_n"],150)
