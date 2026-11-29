import unittest,runpy
m=runpy.run_path("projects/04/solution.py")
class ProjectTest(unittest.TestCase):
 def test_reference(self):
  a=m["run"]()
  self.assertEqual(len(a["attempts"]),4)
  self.assertEqual(a["selected"],min([r for r in a["attempts"] if r["status"]=="PASS"],key=lambda r:(r["validation_mae"],r["candidate"]))["candidate"])
  self.assertEqual(len(m["run"](budget=1)["attempts"]),1)
  with self.assertRaises(ValueError):m["run"](budget=5)
  x,y=m["data"]();a,rows,_=m["search"](x,y);y[400:]+=999
  b,new,_=m["search"](x,y)
  self.assertEqual((a,rows),(b,new))
