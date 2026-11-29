import unittest,runpy
m=runpy.run_path("labs/05/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  self.assertEqual(m["entropy"](.5),1)
  self.assertEqual(m["entropy"](0),0)
  self.assertLess(m["bce"]([1,0],[.9,.1]),m["bce"]([1,0],[.1,.9]))
  self.assertEqual(m["mse"]([1,2],[2,4]),2.5)
  with self.assertRaises(ValueError):m["bce"]([1],[2])
