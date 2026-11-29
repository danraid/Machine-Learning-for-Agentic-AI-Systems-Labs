import unittest,runpy
m=runpy.run_path("projects/01/solution.py")
class ProjectTest(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a["test_n"],80)
  self.assertEqual(len(a["predictions"]),80)
  self.assertEqual(a,m["run"]())
  y,p=m["data"]();fit=m["fit"](y,p)
  y[280:]+=500
  other=m["fit"](y,p)
  self.assertEqual(fit[-1].coef_.tolist(),other[-1].coef_.tolist())
  self.assertEqual(fit[-1].intercept_,other[-1].intercept_)
