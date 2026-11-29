from dataclasses import dataclass
import sqlite3,json
@dataclass(frozen=True)
class Context:
 tenant:str
 subject:str
class Registry:
 def __init__(self,contexts):
  self.contexts=frozenset(contexts);self.audit=[]
  self.db=sqlite3.connect(":memory:")
  self.db.execute("CREATE TABLE models (tenant TEXT,id TEXT,value TEXT,PRIMARY KEY(tenant,id))")
 def check(self,ctx):
  if type(ctx) is not Context or ctx not in self.contexts:raise PermissionError("unknown caller")
 def put(self,ctx,ident,value):
  self.check(ctx)
  with self.db:self.db.execute("INSERT INTO models VALUES (?,?,?)",(ctx.tenant,ident,json.dumps(value,allow_nan=False)))
  self.audit.append({"tenant":ctx.tenant,"subject":ctx.subject,"operation":"register","status":"ALLOW"})
 def get(self,ctx,ident):
  self.check(ctx)
  row=self.db.execute("SELECT value FROM models WHERE tenant=? AND id=?",(ctx.tenant,ident)).fetchone()
  self.audit.append({"tenant":ctx.tenant,"subject":ctx.subject,"operation":"read","status":"ALLOW" if row else "DENY"})
  if not row:raise PermissionError("unknown or inaccessible model")
  return json.loads(row[0])
 def close(self):self.db.close()
