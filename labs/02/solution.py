import math
def dot(a,b):
 if len(a)!=len(b) or not a: raise ValueError("incompatible vectors")
 return sum(x*y for x,y in zip(a,b))
def matvec(m,v):
 if not m:raise ValueError("empty matrix")
 return [dot(row,v) for row in m]
def norm(v):return math.sqrt(dot(v,v))
