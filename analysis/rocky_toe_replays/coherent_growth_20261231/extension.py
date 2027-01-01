"""Explicit neighboring creation map on exterior coordinates."""
import numpy as np
from itertools import combinations,product
from global_channel import matrix,expand


def test():
    # The old register is a four-spoke
    # insertion below on a four-site seed; wedge is kept at manageable size.
    seed = [(0,1),(1,2),(2,3)]
    star1 = [(i,4) for i in range(4)]
    star2 = [(i,5) for i in (0,1,2,4)]
    old = seed+star1
    n = 5
    B = matrix(n,old)
    m = len(B)
    target = m+1+len(star2)
    L = np.eye(target,m)
    for j,(u,_) in enumerate(star2):
        L[m+1+j,u] = 1
    # Exterior extension by a sparse list of substitutions for occupied roots.
    rows = list(combinations(range(m),n))
    new = list(combinations(range(target),n+1))
    lookup = {r:i for i,r in enumerate(new)}
    ops = []
    for j,r in enumerate(rows):
        for term in product(*[np.flatnonzero(L[:,i]) for i in r]):
            for k in range(m,target):
                if k in term:
                    continue
                u = term+(k,)
                sign = (-1)**sum(a>b for a,b in combinations(u,2))
                ops.append((lookup[tuple(sorted(u))],j,k-m,sign))
    dst,src,extra,sign = np.array(ops).T
    def minors(A,idx):
        return np.linalg.det(A[np.array(idx)])
    rng = np.random.default_rng(37)
    err = []
    for _ in range(4):
        C = B.astype(complex)
        C[-3:,4] *= np.exp(2j*np.pi*rng.integers(3,size=3)/3)
        b = np.r_[1.,-1.,-np.exp(2j*np.pi*rng.integers(3,size=3)/3)]
        oldvec = minors(C,rows)
        updated = np.zeros(len(new),complex)
        np.add.at(updated,dst,sign*oldvec[src]*b[extra])
        expected = minors(np.column_stack([L@C,np.r_[np.zeros(m),b]]),new)
        err.append(float(np.linalg.norm(updated-expected)))
    assert max(err)<1e-10
    # Average norm on the code from Fourier components, independent of common sign.
    _,W = expand(n,old,[star1])
    _,v = expand(n+1,old+star2,[star1,star2])
    ratio = float(v.sum()/np.sum(W**2))
    p = ratio/(2**len(star2)*(1+len(star2)))
    assert 0<p<=1
    return dict(old_dim=len(rows),new_dim=len(new),max_error=max(err),norm_ratio=ratio,
                herald_probability=p)
if __name__=='__main__':
    print(test())
