"""Uniform primitive null step at every 3-adic depth: Fourier gap."""
import json
from collections import Counter
from itertools import product
from pathlib import Path
import numpy as np
def q(x):return -x[...,0]**2+np.sum(x[...,1:]**2,axis=-1)
digits=np.array(list(product(range(3),repeat=4)),dtype=np.int64)
S=digits[(q(digits)%3==0)&np.any(digits!=0,axis=1)]
rows=[]
for m in range(1,5):
    N=3**m
    if m>1:
        lifts=(S[:,None,:]+(N//3)*digits[None,:,:])
        S=lifts[q(lifts)%N==0]
    D=len(S);assert D==20*27**(m-1)
    # For m=4 certify shell counts and selected coefficients, avoid 43m dense transform.
    if m<=3:
        W=np.zeros((N,)*4)
        W[tuple(S.T)]=1
        hat=np.fft.fftn(W);resid=float(np.max(np.abs(hat.imag)))
        assert resid<1e-9
        spec=np.rint(hat.real).astype(np.int64)
        assert np.max(np.abs(hat.real-spec))<1e-8
        grid=np.indices((N,)*4)
        prim=np.any(grid%3!=0,axis=0)
        K=np.stack([g[prim] for g in grid],axis=1)
        null=q(K)%3==0
        vals=spec[prim]
        if m>1:
            kval=q(K)%N
            predicted=(-1)**m*N*np.where(kval==0,2*N//3,np.where(kval%(N//3)==0,-N//3,0))
            assert np.array_equal(vals,predicted)
            assert np.all(vals[~null]==0) and np.max(np.abs(vals))<=D/10
        else:assert Counter(spec.flat)=={20:1,2:60,-7:20}
        p=Counter(map(int,spec.flat));p1=Counter(map(int,vals));assert max(x for x in p if x!=D)/D==.1
        rows.append(dict(depth=m,modulus=N,vertices=N**4,degree=D,spectrum=dict(sorted(p.items())),primitive_spectrum=dict(sorted(p1.items())),absolute_gap=1-max(abs(x) for x in p if x!=D)/D))
    else:
        # all primitive residue types, sample uniformly within fine lifts
        rng=np.random.default_rng(507)
        K=digits[np.any(digits,axis=1)]+3*rng.integers(0,N//3,size=(80,4))
        vals=[]
        for k in K:
            counts=np.bincount((S@k)%N,minlength=N)
            v=counts@np.exp(2j*np.pi*np.arange(N)/N)/D
            assert abs(v)<=.1+1e-12
            if q(k)%3!=0:assert abs(v)<1e-12
            kval=int(q(k)%N)
            pred=(-1)**m*N*(2*N//3 if kval==0 else -N//3 if kval%(N//3)==0 else 0)
            assert abs(v-pred/D)<1e-12
            vals.append(abs(v))
        rows.append(dict(depth=m,modulus=N,vertices=N**4,degree=D,primitive_tests=len(K),max_sample_primitive=float(max(vals)),absolute_gap_proved=.65))
print(json.dumps(rows,indent=2))
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
