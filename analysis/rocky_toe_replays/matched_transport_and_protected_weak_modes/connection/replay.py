import numpy as np
import json
from itertools import combinations
g=np.random.default_rng(614)

def uq(d):
    q,r=np.linalg.qr(g.normal(size=(d,d))+1j*g.normal(size=(d,d)))
    return q @ np.diag(np.diag(r)/abs(np.diag(r)))

def make(n,d,edges):
    H=np.zeros((n*d,n*d),complex)
    eye=np.eye(d)
    for v,u,c,U in edges:
        a,b=slice(v*d,(v+1)*d),slice(u*d,(u+1)*d)
        H[a,a]+=c*eye;H[b,b]+=c*eye
        H[a,b]-=c*U;H[b,a]-=c*U.conj().T
    return np.linalg.eigvalsh(H)
checks=0;maxring=0.;minslack=1.;biggest_zero=0
for d in (1,2,3,4):
    for n in (5,9,17,31):
        tree={(v,int(g.integers(v))) for v in range(1,n)}
        for ex in (False,True):
            es=tree|({(v,u) for u,v in combinations(range(n),2) if g.random()<.22} if ex else set())
            edges=[(v,u,1+g.random(),uq(d)) for v,u in sorted(es)]
            ev=make(n,d,edges)
            path=np.repeat(2-2*np.cos(np.pi*np.arange(2*n-1)/(2*n-1)),d)[:d*n]
            slack=2*ev-path
            assert min(slack)>-1e-11
            minslack=min(minslack,float(min(slack)))
            zeros=int(sum(abs(ev)<1e-10))
            assert zeros<=d
            if not ex: assert zeros==d
            biggest_zero=max(biggest_zero,zeros)
            checks+=len(ev)
        M=uq(d)
        ev=make(n,d,[(v,v-1,1,np.eye(d)) for v in range(1,n)]+[(0,n-1,1,M)])
        ref=np.sort((2-2*np.cos((2*np.pi*np.arange(n)[:,None]+np.angle(np.linalg.eigvals(M))[None,:])/n)).ravel())
        maxring=max(maxring,float(np.max(abs(ev-ref))))
assert maxring<1e-11
print(json.dumps({"depth_first_eigenvalue_checks":checks,"ring_spectrum_max_abs_error":maxring,
                  "largest_zero_mode_multiplicity":biggest_zero,"minimum_minmax_slack":minslack},
                 indent=2))
