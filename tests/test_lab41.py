import unittest,runpy
m=runpy.run_path("labs/41/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a["assigned"],20)
  self.assertEqual(a["completed"],20)
  self.assertTrue(all(r["fits"]==2 for r in a["rows"]))
  x,y=m["task"](11,"quadratic")
  before=m["strategy"]("validated",x,y);y[144:]+=1000
  after=m["strategy"]("validated",x,y)
  self.assertEqual(before["selected"],after["selected"])
  self.assertNotEqual(before["test_mae"],after["test_mae"])
