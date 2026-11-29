import unittest,runpy
m=runpy.run_path("labs/40/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a["requests"],30)
  self.assertTrue(all(len(v)==len(set(v))==3 for v in a["selected"]))
  self.assertTrue(0<=a["mean_relevant"]<=3)
  self.assertTrue(0<=a["recency_mean_relevant"]<=3)
  with self.assertRaises(ValueError):m["run"](k=9)
