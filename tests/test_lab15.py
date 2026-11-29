import unittest,runpy
m=runpy.run_path("labs/15/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(a,m["run"]())
  self.assertEqual(a["assigned"],5)
  self.assertEqual(len(set(r["split_sha256"] for r in a["rows"])),5)
  self.assertGreaterEqual(a["sd"],0)
  with self.assertRaises(ValueError):m["run"]((1,1))
