def loss(w):return (w-3)**2
def optimise(start=0.,lr=.1,steps=100):
 if not 0<lr<=2 or steps<1:raise ValueError("invalid optimisation")
 w=float(start);history=[loss(w)]
 for _ in range(steps):
  w-=lr*2*(w-3)
  history.append(loss(w))
 return w,history
