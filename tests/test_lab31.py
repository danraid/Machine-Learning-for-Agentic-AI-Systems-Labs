import unittest,runpy
m=runpy.run_path("labs/31/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  r=m["Registry"]();model=m["train"]();ident=r.register(model)
  self.assertEqual(ident,r.register(model))
  self.assertAlmostEqual(r.predict(ident,[4])[0],9)
  model["coefficient"]=100
  self.assertAlmostEqual(r.predict(ident,[4])[0],9)
  with self.assertRaises(ValueError):r.predict("unknown",[1])
  with self.assertRaises(ValueError):r.predict(ident,[float("nan")])
