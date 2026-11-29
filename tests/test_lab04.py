import unittest,runpy
m=runpy.run_path("labs/04/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  w,h=m["optimise"]()
  self.assertAlmostEqual(w,3,places=7)
  self.assertTrue(all(b<=a for a,b in zip(h,h[1:])))
  self.assertGreater(m["optimise"](lr=1.1,steps=10)[1][-1],9)
  with self.assertRaises(ValueError):m["optimise"](lr=0)
