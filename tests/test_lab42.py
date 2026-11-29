import unittest,runpy
m=runpy.run_path("labs/42/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  prompt="train regression on synthetic-1 to predict y using mae seed 42"
  registry={};p=m["plan"](prompt)
  self.assertEqual(registry,{})
  with self.assertRaises(PermissionError):m["execute"](prompt.replace("42","43"),p["plan_id"],registry)
  self.assertEqual(registry,{})
  a=m["execute"](prompt,p["plan_id"],registry)
  self.assertEqual(a["evaluation"]["test_n"],36)
  self.assertEqual(a,m["execute"](prompt,p["plan_id"],registry))
  self.assertEqual(len(m["predict"](registry,a["model_id"],[1,2])),2)
  registry[a["model_id"]]["parameters"]["w"]=99
  with self.assertRaises(ValueError):m["predict"](registry,a["model_id"],[1])
