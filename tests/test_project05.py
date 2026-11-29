import unittest,runpy
m=runpy.run_path("projects/05/solution.py")
class ProjectTest(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  for k in ("routed","fixed"):
   self.assertEqual(a[k]["assigned"],180)
   self.assertEqual(a[k]["completed"]+a[k]["abstained"],180)
   self.assertEqual(a[k]["cost_violations"],0)
  self.assertEqual(a["routed"]["abstained"],a["fixed"]["abstained"])
  self.assertEqual(m["feasible_choice"]([0.,0.,0.],.1),-1)
  self.assertEqual(m["feasible_choice"]([5.,1.,0.],.5),1)
  with self.assertRaises(ValueError):m["feasible_choice"]([1.,2.],.5)
  with self.assertRaises(ValueError):m["feasible_choice"]([1.,float("nan"),3.],.5)
  with self.assertRaises(ValueError):m["feasible_choice"]([1.,2.,3.],-1.)
