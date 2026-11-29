import unittest,runpy
m=runpy.run_path("labs/18/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  self.assertEqual(m["quantile"]([1,2,3,4],.4),3)
  a=m["run"]()
  self.assertEqual(len(a["importance"]),5)
  self.assertEqual(a["test_n"],100)
  self.assertGreaterEqual(a["half_width"],0)
  self.assertTrue(0<=a["test_coverage"]<=1)
