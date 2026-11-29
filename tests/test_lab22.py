import unittest,runpy
m=runpy.run_path("labs/22/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  p=m["prepare"]("regression","quick")
  self.assertEqual(p["specialist"],"regression_specialist")
  self.assertEqual(m["dispatch"](p,{"regression_specialist":lambda a:a["max_candidates"]}),2)
  with self.assertRaises(ValueError):m["prepare"]("shell","quick")
  p["parameters"]["max_candidates"]=100
  with self.assertRaises(ValueError):m["dispatch"](p,{})
