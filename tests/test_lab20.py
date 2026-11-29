import unittest,runpy
m=runpy.run_path("labs/20/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["numeric_prediction"]()
  b=m["explain_stub"](a)
  self.assertEqual(len(a["predictions"]),50)
  self.assertGreaterEqual(a["test_mae"],0)
  self.assertEqual(a,m["numeric_prediction"]())
  self.assertEqual(b["kind"],"deterministic_stub_not_llm")
  self.assertEqual(len(a["predictions"]),50)
