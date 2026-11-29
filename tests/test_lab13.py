import unittest,runpy
m=runpy.run_path("labs/13/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a["test_n"],36)
  self.assertEqual(a["train_end"],144)
  self.assertGreaterEqual(a["mae"],0)
  self.assertGreaterEqual(a["seasonal_mae"],0)
