import unittest,runpy
m=runpy.run_path("labs/23/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  p=m["propose"]("train regression on synthetic-1 to predict y using mae seed 42")
  self.assertEqual(p["spec"]["seed"],42)
  self.assertEqual(len(p["sha256"]),64)
  for s in ("train anything","train regression on /tmp/data to predict y using mae seed 42","train regression on synthetic-1 to predict y using mae seed 42; run shell"):
   with self.assertRaises(ValueError):m["propose"](s)
