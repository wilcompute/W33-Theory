"""Transposition holonomies, full conjugation quotient and the sign control."""
from itertools import permutations,product
from collections import Counter
import numpy as np
from pathlib import Path
import json

def mul(x,y):
    return (x[0]+x[1]*y[0])%3,x[1]*y[1]
def inv(x):return (-x[1]*x[0]%3,x[1])
def conj(h,x):return mul(mul(h,x),inv(h))
G=list(product(range(3),(1,-1)))
T=[x for x in G if x[1]==-1]
def brute(n):
    out=Counter()
    for a,b in product(G,repeat=2):
        c=mul(mul(a,b),inv(mul(b,a)))
        for v in product(T,repeat=n):
            r=c
            for x in v:r=mul(r,x)
            if r!=(0,1):continue
            w=(a,b)+v
            if w==min(tuple(conj(g,x) for x in w) for g in G):
                out[str((a[1],b[1]))]+=1
    return out

def rules():
    # Enumerate all product-preserving bijections. Every difference fiber has size three.
    good=[]
    for maps in product(permutations(range(3)),repeat=3):
        def r(a,b):
            d=(a-b)%3
            c=maps[d][a]
            return c,(c-d)%3
        if not all(r(p[a],p[b])==tuple(p[x] for x in r(a,b))
                   for p in permutations(range(3)) for a,b in product(range(3),repeat=2)):continue
        def u(a,b,c):return (*r(a,b),c)
        def v(a,b,c):return (a,*r(b,c))
        assert all(u(*v(*u(*w)))==v(*u(*v(*w))) for w in product(range(3),repeat=3))
        good.append(r(0,1))
    assert len(good)==3
    return good

def main():
    small=[brute(n) for n in (0,2,4,6)]
    assert sum(small[0].values())==8
    for n,row in zip((2,4,6),small[1:]):
        assert len(row)==4 and set(row.values())=={(3**n+1)//2}
    # sign-sector mixing in the equal-amplitude four-sector effective model
    A=np.ones((4,4))-np.eye(4)
    samples=[]
    for g in [0,.01,.1,1]:
        E,U=np.linalg.eigh(np.diag([1.,0.,0.,0.])-g*A)
        samples.append([g,E.tolist(),float(U[0,0]**2)])
    from eta_flags import build
    R=build()[-1]
    descent=[sum(r[R[3][i]]!=R[3][r[i]] for i in range(192)) for r in R]
    assert descent==[0,0,192,0]
    print(json.dumps(dict(images=rules(),direct=small,per_sector=(3**12+1)//2,
        total=2*(3**12+1),flag_descent_failures=descent,tunneling=samples)))

if __name__=='__main__': main()
