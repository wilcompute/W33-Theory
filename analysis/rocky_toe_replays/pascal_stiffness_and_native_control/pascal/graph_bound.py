"""Finite numerical checks of the DFS/path comparison and sharp path exponent."""
import json
import numpy as np
from math import pi, sin
rng=np.random.default_rng(214)
def compare(n, kind):
    edges=set()
    for j in range(1,n):
        i=j-1 if kind=='path' else (0 if kind=='star' else int(rng.integers(j)))
        edges.add((i,j))
    if kind=='sparse-extra':
        for _ in range(n):
            i,j=sorted(rng.choice(n,2,replace=False))
            edges.add((i,j))
    L=np.zeros((n,n))
    for i,j in sorted(edges):
        c=1.0 if kind in {'path','star'} else 1+float(rng.random())
        L[i,i]+=c; L[j,j]+=c; L[i,j]-=c; L[j,i]-=c
    eig=np.linalg.eigvalsh(L)
    dfspath=2-2*np.cos(pi*np.arange(n)/(2*n-1))
    assert min(2*eig-dfspath)>-1e-11
    return float(min(2*eig[1:]/dfspath[1:]))
rows={k:min(compare(n,k) for n in (7,21,64,128,256)) for k in ('path','star','random-tree','sparse-extra')}
# On Z, law lambda=2-2 cos k, k uniform on [-pi,pi].
# It has E(X)=sqrt(X/(X+4)); this reaches the general bound's exponent.
levels=[(X,(1/(X+4))**.5) for X in (1,1e-2,1e-4,1e-8)]
print(json.dumps({"min_comparison_ratios":rows,"path_response_div_sqrt_X":levels},indent=2))

def comb(n):
    t=((np.arange(1,n+1)*np.sqrt(2))%1)**13
    L=np.zeros((2*n,2*n))
    weights=[(i,i+1,1.0) for i in range(n-1)]+[(i,i+n,v) for i,v in enumerate(t)]
    for i,j,v in weights:
        L[i,i]+=v; L[j,j]+=v; L[i,j]-=v; L[j,i]-=v
    E=np.linalg.eigvalsh(L)
    direct=np.sort(np.r_[2-2*np.cos(pi*np.arange(n)/n),t])
    cm,cp=(3-np.sqrt(5))/2,(3+np.sqrt(5))/2
    assert np.min(E-direct/cp)>-1e-11 and np.max(E-direct/cm)<1e-11
    return [n,*[float(np.mean(E<x)) for x in (1e-8,1e-6,1e-4)]]
print(json.dumps({"comb_bulk_counts": [comb(n) for n in (32,64,128,256)]}))
