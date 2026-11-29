import unittest,runpy
m=runpy.run_path("labs/07/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  p=m["fit"]([1,2,None,3])
  self.assertEqual(p["mean"],2)
  self.assertAlmostEqual(sum(m["transform"]([1,2,None,3],p)),0)
  self.assertGreater(m["transform"]([100],p)[0],10)
  self.assertEqual(p,m["fit"]([1,2,None,3]))
  with self.assertRaises(ValueError):m["fit"]([None])
