"""Six independent single photons, eight measured modes, six unmeasured data rails."""
import numpy as np,itertools,math,json
from scipy.linalg import hadamard
from collections import Counter
from functools import lru_cache
W=hadamard(8)[:,:6]
@lru_cache(None)
def perm(rows,cols):
    if not cols:return 1
    return sum(int(W[rows[0],j])*perm(rows[1:],cols[:i]+cols[i+1:]) for i,j in enumerate(cols))
def norm(rows):return math.prod(math.factorial(x) for x in Counter(rows).values())
def pattern(rows):
    pairs={ij:perm(rows,tuple(i for i in range(6) if i not in ij)) for ij in itertools.combinations(range(6),2)}
    return {ij:a for ij,a in pairs.items() if a}
def good(d):
    return len(d)==3 and len(set(abs(x) for x in d.values()))==1 and len(set(sum(d.keys(),())))==6
if __name__=='__main__':
    best=[]
    for rows in itertools.combinations_with_replacement(range(8),4):
        d=pattern(rows)
        if good(d):best.append((rows,d,sum(x*x for x in d.values())/norm(rows)))
    print(len(best),sum(x[2] for x in best)/8**4*16/729,best[:3])
    print(Counter((tuple(d.keys()),s) for _,d,s in best))
