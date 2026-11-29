import random

def sample(seed=42,n=10):
 if n<1: raise ValueError('n must be positive')
 rng=random.Random(seed)
 return [rng.random() for _ in range(n)]

if __name__=='__main__':
 print(sample())
