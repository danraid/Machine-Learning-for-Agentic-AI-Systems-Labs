import unittest,runpy
m=runpy.run_path("labs/10/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  import math
  a=m["run"]()
  self.assertEqual(set(a),{"sklearn","xgboost","lightgbm"})
  self.assertTrue(all(math.isfinite(v) and v>=0 for v in a.values()))
