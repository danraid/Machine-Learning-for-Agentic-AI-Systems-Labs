import hashlib,json,sqlite3
def canonical(x):return json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)
def identity(x):return hashlib.sha256(canonical(x).encode()).hexdigest()
class Registry:
 def __init__(self,path):
  self.db=sqlite3.connect(path)
  self.db.execute("CREATE TABLE IF NOT EXISTS receipts (id TEXT PRIMARY KEY, body TEXT NOT NULL)")
 def register(self,receipt):
  if set(receipt)!={"spec","parameters","metrics"}:raise ValueError("invalid receipt")
  ident=identity(receipt)
  with self.db:self.db.execute("INSERT OR IGNORE INTO receipts VALUES (?,?)",(ident,canonical(receipt)))
  if self.get(ident)!=receipt:raise ValueError("conflicting receipt")
  return ident
 def get(self,ident):
  row=self.db.execute("SELECT body FROM receipts WHERE id=?",(ident,)).fetchone()
  if not row:raise ValueError("unknown receipt")
  data=json.loads(row[0])
  if identity(data)!=ident:raise ValueError("integrity mismatch")
  return data
 def close(self):self.db.close()
