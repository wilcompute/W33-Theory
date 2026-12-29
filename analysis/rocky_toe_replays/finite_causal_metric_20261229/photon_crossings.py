#!/usr/bin/env python3
"""Continuous-time compact gauge excursion bound and wrapped Gaussian quantum control."""
import numpy as np
from itertools import permutations, product
from scipy.sparse import coo_matrix, csr_matrix, diags
from scipy.sparse.linalg import eigsh
import json
pi=np.pi
def build(L):
    V=L**3
    ts=list(product(range(L),repeat=3)); ix={x:i for i,x in enumerate(ts)}
    bits=lambda a: np.array([(a>>i)&1 for i in range(3)])
    ab=[(a,b) for a in range(1,8) for b in range(1,8) if a&b==0]
    assert len(ab)==12
    triix={(x,a,b):12*ix[x]+j for x in ts for j,(a,b) in enumerate(ab)}
    nxt=lambda x,a:tuple((np.array(x)+bits(a))%L)
    e=lambda x,a:7*ix[x]+a-1
    rr=[]; cc=[]; vv=[]
    for (x,a,b),p in triix.items():
        for c,v in [(e(x,a),1),(e(nxt(x,a),b),1),(e(x,a|b),-1)]:
            rr.append(p);cc.append(c);vv.append(v)
    C=csr_matrix((vv,(rr,cc)),shape=(12*V,7*V))
    rr=[]; cc=[]; vv=[]
    for i,x in enumerate(ts):
        for j,(a,b,c) in enumerate(permutations([1,2,4])):
            for k,v in [(triix[nxt(x,a),b,c],1),(triix[x,a|b,c],-1),
                        (triix[x,a,b|c],1),(triix[x,a,b],-1)]:
                rr.append(6*i+j);cc.append(k);vv.append(v)
    D=csr_matrix((vv,(rr,cc)),shape=(6*V,12*V))
    assert (D@C).nnz==0
    assert np.all(np.sum(abs(D),axis=0)==2)
    m=np.asarray(np.sum(abs(C),axis=0)).ravel()
    assert list(m[:7])==[6,6,4,6,4,4,6]
    return C,D

C,D=build(3)
F=C.shape[0]
A=abs(C)@abs(C).T
A.setdiag(0);A.eliminate_zeros()
degree=np.diff(A.indptr)
assert degree.max()<=15
rng=np.random.default_rng(20261229)
max_ratio=0.;tests=0
for m in [1,2,4,8,16,32,64,128,256,324]:
    for i in range(50):
        w=np.zeros(F);indices=rng.choice(F,m,replace=False)
        w[indices]=rng.uniform(-1,1,m)
        ratio=np.linalg.norm(C.T@w)**2/m
        assert ratio<=18+1e-12
        max_ratio=max(max_ratio,ratio);tests+=1
delta=47
threshold=(2304*(2*np.log(delta)+1.5*np.log(2)))**2
results=[]
for k in [1e6,1e8,1e9,1e10]:
    h=1/np.sqrt(k);alpha=1/(2304*h)-1.5*np.log(2)
    results.append(dict(K_over_U=k,alpha=alpha,cluster_decay_exponent=alpha-2*np.log(delta),
        log_bounds={str(m):min(0,1.5*np.log(2)+2*(m-1)*np.log(delta)-alpha*m) for m in [1,4,16,64]}))
print(json.dumps(dict(actual_face_degree_max=int(degree.max()),spacetime_degree_bound=47,
    bracket_tests=tests,maximum_tested_ratio=max_ratio,conservative_K_over_U_threshold=float(threshold),cluster_bound_examples=results,
    scope="Checks graph and arithmetic for exact joint martingale inequality; does not simulate rare path events."),indent=2))

