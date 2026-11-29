import unittest,runpy
m=runpy.run_path("labs/30/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["evaluate"](["a","b"],[1,3],{"row_ids":["a","b"],"predictions":[1,2]},0)
  self.assertEqual(a["mae"],.5)
  self.assertEqual(a["baseline_mae"],2)
  self.assertEqual(len(a["prediction_sha256"]),64)
  with self.assertRaises(ValueError):m["evaluate"](["a","b"],[1,3],{"row_ids":["b","a"],"predictions":[1,2]},0)
