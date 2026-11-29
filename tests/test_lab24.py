import unittest,runpy
m=runpy.run_path("labs/24/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a,m["run"]())
  self.assertEqual(len(a["attempts"]),3)
  self.assertEqual(a["selected"],min(a["attempts"],key=lambda v:(v["validation_mae"],v["degree"]))["degree"])
  self.assertEqual(a["test_n"],36)
  with self.assertRaises(ValueError):m["run"](budget=4)
