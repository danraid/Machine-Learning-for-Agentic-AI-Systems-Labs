import unittest,runpy
m=runpy.run_path("labs/34/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  import tempfile,pathlib
  with tempfile.TemporaryDirectory() as d:
   path=pathlib.Path(d)/"registry.sqlite";receipt={"spec":{"seed":42},"parameters":{"w":2},"metrics":{"mae":.2}}
   r=m["Registry"](path);ident=r.register(receipt);self.assertEqual(ident,r.register(receipt));r.close()
   r=m["Registry"](path);self.assertEqual(r.get(ident),receipt)
   r.db.execute("UPDATE receipts SET body=? WHERE id=?",('{"tampered":true}',ident));r.db.commit()
   with self.assertRaises(ValueError):r.get(ident)
   r.close()
