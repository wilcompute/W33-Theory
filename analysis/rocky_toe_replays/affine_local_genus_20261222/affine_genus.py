"""Positive affine sl2 nilradical in principal (1,2) specialization; compare scalar Hodge theorem."""
from collections import defaultdict,Counter
from functools import lru_cache
from itertools import combinations
from math import comb
import json,numpy as np
@lru_cache(None)
def parts(w,lo=1):
    if not w:return ((),)
    return tuple((i,)+p for i in range(lo,w+1) for p in parts(w-i,i+1))
# Use normalized loop Chevalley basis, common sqrt2 stripped from all nonzero brackets.
C={(1,2):1,(2,1):-1,(0,1):1,(1,0):-1,(0,2):-1,(2,0):1}
def coeff(i,j):return C.get((i%3,j%3),0)
def charge(p):return sum(1 if i%3==2 else -1 if i%3==1 else 0 for i in p)
def P(j):return j*(3*j+1)//2
def expected_prefix(j):return tuple(range(2,3*j,3)) if j>0 else tuple(range(1,-3*j,3))
def d(p):
    out=defaultdict(int)
    for a,b in combinations(range(len(p)),2):
        i,j=p[a],p[b];c=coeff(i,j)
        if not c or i+j in p:continue
        t=p[:a]+p[a+1:b]+p[b+1:];s=(-1)**(a+b+sum(x<i+j for x in t))
        out[tuple(sorted(t+(i+j,)))]+=c*s
    return {q:v for q,v in out.items() if v}
checks=0;identity_entries=0;states=0;results=[];prefix_tests=0
for W in range(49):
    pp=parts(W); by=defaultdict(list)
    for p in pp:by[(charge(p),len(p))].append(p)
    DD={}
    for (j,k),ps in by.items():
        dst=by.get((j,k-1),[])
        ix={p:l for l,p in enumerate(dst)}
        A=np.zeros((len(dst),len(ps)),dtype=np.int64)
        for c,p in enumerate(ps):
            for q,v in d(p).items():A[ix[q],c]=v
        DD[j,k]=A
    spec=Counter();ground=[]
    for (j,k),ps in by.items():
        A=DD[j,k];B=DD.get((j,k+1),np.zeros((len(ps),0),dtype=np.int64))
        H=2*(A.T@A+B@B.T)
        assert (W-P(j))%3==0;E=2*(W-P(j))//3
        assert E>=0
        assert np.array_equal(H,E*np.eye(len(ps),dtype=np.int64)),(W,j,k,H)
        identity_entries+=H.size;states+=len(ps)
        if (j,k-1) in DD:assert not np.any(DD[j,k-1]@A);checks+=1
        spec[E]+=len(ps)
        if E==0:
            assert ps==[expected_prefix(j)],(j,ps,expected_prefix(j));ground+=ps;prefix_tests+=1
    # existence and multiplicity-free charge sectors controlled by enough neutral H weight.
    allowed=[j for j in range(-W-1,W+2) if P(j)<=W and (W-P(j))%3==0]
    assert sorted({j for j,k in by})==allowed
    results.append({'W':W,'dimension':len(pp),'spectrum':dict(sorted(spec.items())),'zero_states':ground})
# charge-resolved closed-form gap on each pentagonal weight
gaps=[]
for j in range(-300,301):
    if abs(j)<2:continue
    W=P(j)
    # W≥0; interval j in [-k,k] or [-k,k-1]
    k=abs(j);values=[2*(W-P(l))//3 for l in range(-k,k+1) if P(l)<W and (W-P(l))%3==0]
    r=2*k%3
    diff=k*(1+3*r)-(3*r*r+r)//2 if j>0 else k*(3*(r or 3)-1)-(3*(r or 3)**2-(r or 3))//2
    gap=2*diff//3
    assert gap==min(values),(j,gap,min(values))
    if W<=100 and W%2==0:gaps.append({'j':j,'W':W,'genus':W//2,'gap':gap})
print(json.dumps({'states':states,'exact_scalar_matrix_entries':identity_entries,'nilpotence_blocks':checks,'prefix_checks':prefix_tests,'gap_formula_checks':598,'gaps':sorted(gaps,key=lambda x:x['W']),'spectra':results},indent=2))
