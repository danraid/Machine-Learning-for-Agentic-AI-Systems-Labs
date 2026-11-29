import unittest,runpy
m=runpy.run_path("labs/08/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  b,w=m["linear"]([0,1,2],[1,3,5])
  self.assertAlmostEqual(b+w*3,7)
  b,w=m["logistic"]([-2,-1,1,2],[0,0,1,1])
  self.assertLess(m["sigmoid"](b-w),.5)
  self.assertGreater(m["sigmoid"](b+w),.5)
  with self.assertRaises(ValueError):m["linear"]([1,1],[1,2])
