import unittest,runpy
m=runpy.run_path("labs/14/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a["layer_shapes"],[[2,16],[16,8],[8,1]])
  self.assertTrue(a["probabilities_valid"])
  self.assertTrue(0<=a["accuracy"]<=1)
  self.assertGreaterEqual(a["log_loss"],0)
