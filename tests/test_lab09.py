import unittest,runpy
m=runpy.run_path("labs/09/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(set(a),{"tree","forest"})
  self.assertEqual(a,m["run"]())
  self.assertTrue(all(0<=v<=1 for v in a.values()))
