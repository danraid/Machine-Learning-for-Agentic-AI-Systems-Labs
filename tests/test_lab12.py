import unittest,runpy
m=runpy.run_path("labs/12/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a["shape"],[300,2])
  self.assertEqual(a["clusters"],3)
  self.assertTrue(0<a["variance"]<=1)
  self.assertTrue(-1<=a["silhouette"]<=1)
