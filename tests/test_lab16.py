import unittest,runpy
m=runpy.run_path("labs/16/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(len(a["folds"]),5)
  self.assertEqual(a["development_n"]+a["test_n"],400)
  self.assertTrue(all(0<=v<=1 for v in a["folds"]+[a["test_auc"]]))
