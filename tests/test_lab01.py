import unittest,runpy
sample=runpy.run_path('labs/01/solution.py')['sample']
class TestLab(unittest.TestCase):
 def test_seed(self):
  self.assertEqual(sample(),sample())
  self.assertNotEqual(sample(1),sample(2))
  self.assertEqual(len(sample(n=5)),5)
 def test_invalid(self):
  with self.assertRaises(ValueError):sample(n=0)
