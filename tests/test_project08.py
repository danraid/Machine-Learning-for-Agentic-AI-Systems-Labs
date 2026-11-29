import unittest,runpy
m=runpy.run_path("projects/08/solution.py")
class ProjectTest(unittest.TestCase):
 def test_reference(self):
  import tempfile,pathlib
  a=m["run"]()
  self.assertTrue(a["persistence_verified"])
  self.assertTrue(a["http_round_trip_verified"])
  self.assertEqual(a["evaluation"]["test_n"],36)
  with tempfile.TemporaryDirectory() as d:
   p=m["Platform"](pathlib.Path(d)/"db.sqlite")
   try:
    prompt=m["PROMPT"];plan=p.propose(prompt)
    with self.assertRaises(PermissionError):p.train(prompt.replace("42","43"),plan["plan_id"])
    self.assertEqual(p.db.execute("SELECT COUNT(*) FROM models").fetchone()[0],0)
    ident=p.train(prompt,plan["plan_id"])["model_id"]
    p.db.execute("UPDATE models SET receipt='{}' WHERE id=?",(ident,));p.db.commit()
    with self.assertRaises(ValueError):p.predict(ident,[1])
   finally:p.close()
