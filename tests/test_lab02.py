import unittest,runpy
m=runpy.run_path("labs/02/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  self.assertEqual(m["dot"]([1,2],[3,4]),11)
  self.assertEqual(m["matvec"]([[1,2],[3,4]],[2,1]),[4,10])
  self.assertAlmostEqual(m["norm"]([3,4]),5)
  with self.assertRaises(ValueError):m["dot"]([1],[1,2])
