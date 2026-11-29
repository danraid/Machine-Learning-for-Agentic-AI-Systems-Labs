import unittest,runpy
m=runpy.run_path("labs/36/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a,m["run"]())
  self.assertTrue(a["alert"])
  self.assertEqual(a["selected"],"candidate")
  self.assertLess(a["validation_mae"]["candidate"],a["validation_mae"]["historical"])
  self.assertEqual(a["test_n"],80)
