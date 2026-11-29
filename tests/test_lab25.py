import unittest,runpy
m=runpy.run_path("labs/25/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  spec={"task":"regression","dataset":"synthetic-1","seed":42}
  a=m["submit"](spec)
  self.assertEqual(a["test_n"],20)
  self.assertEqual(a,m["submit"](spec))
  with self.assertRaises(ValueError):m["submit"](dict(spec,command="shell"),lambda _:self.fail("worker invoked"))
  with self.assertRaises(ValueError):m["submit"](dict(spec,dataset="unknown"),lambda _:self.fail("worker invoked"))
