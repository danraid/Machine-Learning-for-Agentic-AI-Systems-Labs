import unittest,runpy
m=runpy.run_path("labs/17/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a["candidates"],5)
  self.assertIn(a["selected"],{"Ridge","DecisionTreeRegressor"})
  self.assertTrue(a["validation_mae"]>=0 and a["test_mae"]>=0)
