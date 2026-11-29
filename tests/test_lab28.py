import unittest,runpy
m=runpy.run_path("labs/28/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["prepare"]([[1],[2],[3],[None]],[[4]])
  b=m["prepare"]([[1],[2],[3],[None]],[[400]])
  self.assertEqual(a["imputer"],b["imputer"])
  self.assertEqual(a["scale_mean"],b["scale_mean"])
  self.assertEqual(a["train"],b["train"])
  self.assertNotEqual(a["test"],b["test"])
