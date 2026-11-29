import unittest,runpy
m=runpy.run_path("labs/38/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  x,y=m["data"]();a=m["route"](x,y)
  self.assertEqual(a["test_n"],120)
  self.assertEqual(set(a["routes"]),{0,1})
  z=y.copy();z[480:]+=100
  b=m["route"](x,z)
  self.assertEqual(a["routes"],b["routes"])
  self.assertEqual(a["fixed_route"],b["fixed_route"])
