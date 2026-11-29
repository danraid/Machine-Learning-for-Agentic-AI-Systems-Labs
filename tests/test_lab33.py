import unittest,importlib.util,sys,pathlib
path=pathlib.Path("labs/33/solution.py").resolve()
spec=importlib.util.spec_from_file_location("lab33_solution",path)
m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m)
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m.demo()
  self.assertEqual(a["partitions"],2)
  self.assertEqual(a["parallel"]["n"],240)
  self.assertAlmostEqual(a["parallel"]["coefficient"],a["serial"]["coefficient"],places=10)
  self.assertAlmostEqual(a["parallel"]["intercept"],a["serial"]["intercept"],places=10)
  self.assertEqual(a["hardware"],"CPU")
  with self.assertRaises(ValueError):m.demo(workers=0)
