import unittest,runpy
m=runpy.run_path("labs/21/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["execute"](m["fixtures"]())
  self.assertEqual(a["state"],"COMPLETE")
  self.assertEqual(len(a["history"]),3)
  self.assertEqual(m["execute"](m["fixtures"](),1)["state"],"BUDGET_EXHAUSTED")
  tools=m["fixtures"]();del tools["train"]
  a=m["execute"](tools)
  self.assertEqual(a["state"],"FAILED")
  self.assertEqual(len(a["history"]),2)
