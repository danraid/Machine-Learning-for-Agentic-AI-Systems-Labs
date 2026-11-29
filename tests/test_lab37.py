import unittest,runpy
m=runpy.run_path("labs/37/solution.py")
class TestLab(unittest.TestCase):
 def test_reference(self):
  a=m["Context"]("a","alice");b=m["Context"]("b","bob")
  r=m["Registry"]([a,b])
  try:
   r.put(a,"model-1",{"w":2})
   self.assertEqual(r.get(a,"model-1"),{"w":2})
   with self.assertRaises(PermissionError):r.get(b,"model-1")
   self.assertEqual(r.audit[-1]["status"],"DENY")
   r.put(b,"model-1",{"w":3})
   self.assertEqual(r.get(b,"model-1"),{"w":3})
   self.assertEqual(r.get(a,"model-1"),{"w":2})
  finally:r.close()
