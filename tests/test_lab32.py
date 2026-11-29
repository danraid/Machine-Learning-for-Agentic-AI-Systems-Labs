import unittest,runpy
m=runpy.run_path("labs/32/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["run"]([1,2,3])
  self.assertEqual(a["result"]["mean"],2)
  self.assertEqual(a["result"]["uid"],65534)
  self.assertTrue(a["result"]["write_blocked"])
  self.assertTrue(all(a["checks"].values()))
  self.assertTrue(a["image_id"].startswith("sha256:"))
