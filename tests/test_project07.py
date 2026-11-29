import unittest,runpy
m=runpy.run_path("projects/07/solution.py")
class ProjectTest(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  for k in ("learned","recency"):
   self.assertEqual(a[k]["requests"],60)
   self.assertEqual(a[k]["violations"],0)
   self.assertLessEqual(a[k]["max_tokens"],180)
  self.assertEqual(m["select"]([100,1],[20,20],[False,True],40),[1])
  self.assertEqual(m["select"]([2,1],[100,100],[True,True],50),[])
