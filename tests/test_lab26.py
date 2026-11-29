import unittest,runpy
m=runpy.run_path("labs/26/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["submit"]({"x":[0,1,2],"y":[1,3,5]})
  self.assertAlmostEqual(a["coefficient"],2)
  self.assertAlmostEqual(a["intercept"],1)
  with self.assertRaises(ValueError):m["submit"]({"x":[1,1],"y":[1,2]})
  with self.assertRaises(ValueError):m["submit"]({"command":"shell"})
