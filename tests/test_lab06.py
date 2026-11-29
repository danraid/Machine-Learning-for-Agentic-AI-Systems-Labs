import unittest,runpy
m=runpy.run_path("labs/06/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  p=m["profile"]([1,2,None,100])
  self.assertEqual((p["rows"],p["missing"],p["observed"]),(4,1,3))
  self.assertEqual(p["median"],2)
  self.assertEqual(p["max"],100)
  self.assertIsNone(m["profile"]([None])["mean"])
