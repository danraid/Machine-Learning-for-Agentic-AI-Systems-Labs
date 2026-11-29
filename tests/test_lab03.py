import unittest,runpy
m=runpy.run_path("labs/03/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["bernoulli"](10000,.3)
  self.assertEqual(a,m["bernoulli"](10000,.3))
  self.assertAlmostEqual(m["summarise"](a)["mean"],.3,delta=.025)
  self.assertEqual(m["summarise"]([1,1])["variance"],0)
  with self.assertRaises(ValueError):m["bernoulli"](3,2)
