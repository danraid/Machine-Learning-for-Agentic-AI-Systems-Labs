import concurrent.futures,multiprocessing,math,random
def partial(rows):
 return (len(rows),sum(x for x,y in rows),sum(y for x,y in rows),sum(x*x for x,y in rows),sum(x*y for x,y in rows))
def combine(parts):
 n,sx,sy,sxx,sxy=map(sum,zip(*parts))
 den=n*sxx-sx*sx
 if n<2 or den<=0:raise ValueError("degenerate data")
 w=(n*sxy-sx*sy)/den
 return {"intercept":(sy-w*sx)/n,"coefficient":w,"n":n}
def demo(seed=42,workers=2):
 if type(workers) is not int or not 1<=workers<=4:raise ValueError("invalid workers")
 r=random.Random(seed);rows=[(x,1+2*x+r.gauss(0,.1)) for x in [r.uniform(-3,3) for _ in range(240)]]
 blocks=[rows[i::workers] for i in range(workers)]
 # The fork context is intentionally Linux/POSIX only for the teaching runner.
 with concurrent.futures.ProcessPoolExecutor(max_workers=workers,mp_context=multiprocessing.get_context("fork")) as pool:
  result=combine(list(pool.map(partial,blocks)))
 serial=combine([partial(rows)])
 return {"parallel":result,"serial":serial,"partitions":len(blocks),"hardware":"CPU"}
