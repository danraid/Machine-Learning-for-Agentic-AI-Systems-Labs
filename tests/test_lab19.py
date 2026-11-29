import unittest,runpy
m=runpy.run_path("labs/19/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertFalse(a["leaked_valid_for_selection"])
  self.assertEqual(sum(v["n"] for v in a["groups"].values()),150)
  self.assertGreaterEqual(a["invalid_leaked_accuracy"],a["clean_accuracy"])
  self.assertTrue(all(0<=v["accuracy"]<=1 for v in a["groups"].values()))
