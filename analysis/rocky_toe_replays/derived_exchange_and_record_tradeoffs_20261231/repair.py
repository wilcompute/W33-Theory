"""Physical heralded interference repair versus normalized stochastic rule."""
from itertools import product,combinations,permutations
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import sympy as sp
import json
EDGES=list(combinations(range(5),2))
def rootdata():
    base=list(combinations(range(4),2));labels={}
    for i,e in enumerate(base):labels[e]=np.eye(6,dtype=int)[i if i<3 else 8-i]
    for i in range(4):labels[i,4]=sum(labels[e]for e in base if i in e)%2
    reps=[sum(1<<i for i in I)for I in combinations(range(7),4)]
    def choose(S):
        if len(S)==6:return S
        for r in reps:
            if all(((r&t).bit_count()%2)==(j==len(S)-3)for j,t in enumerate(S)):
                ans=choose(S+[r])
                if ans:return ans
    basis=choose([])
    def root(v):
        m=0
        for j in range(6):
            if v[j]:m^=basis[j]
        if m.bit_count()>4:m^=255
        J=[i for i in range(8)if m>>i&1]
        if len(J)==2:return 2*(np.eye(8,dtype=int)[J[0]]-np.eye(8,dtype=int)[J[1]])
        return np.array([1 if i in J else -1 for i in range(8)],int)
    R=np.array([root(labels[e])for e in EDGES])
    assert np.array_equal(abs(R@R.T)//4,np.array([[2 if e==f else int(not set(e)&set(f))for f in EDGES]for e in EDGES]))
    def closure(S):
        A={tuple(x)for x in S}|{tuple(-x)for x in S}
        while True:
            B=np.array(sorted(A));N=set(A)
            for r in B:N.update(map(tuple,B-(B@r//4)[:,None]*r))
            if N==A:return B
            A=N
    A=closure(R);assert len(A)==72
    U=[]
    for i,j in combinations(range(8),2):
        v=2*(np.eye(8,dtype=int)[i]-np.eye(8,dtype=int)[j]);U.extend([v,-v])
    for S in combinations(range(8),4):U.append(np.array([1 if i in S else -1 for i in range(8)]))
    null=sp.Matrix(R).nullspace();N=np.array([np.array(v*sp.ilcm(*[x.q for x in v]),dtype=int).ravel()for v in null])
    v=next(v for v in U if np.any(N@v))
    W=np.array([u for u in U if np.array_equal(N@u,N@v)])
    assert len(W)==27 and not np.any(W@R.T%4)
    return R,A,W,closure

def lawdata():
    R,A,W,closure=rootdata();idx={tuple(r):i for i,r in enumerate(A)};ip=A@A.T//4
    planes=set()
    for i,j in product(range(72),repeat=2):
        if ip[i,j]==-1:
            k=idx[tuple(-A[i]-A[j])]
            planes.add(frozenset([i,j,k,idx[tuple(-A[i])],idx[tuple(-A[j])],idx[tuple(-A[k])]]))
    planes=list(planes)
    def ort(a,b):return not ip[np.ix_(sorted(a),sorted(b))].any()
    S=set()
    for a in planes:
        near=[b for b in planes if ort(a,b)]
        for b,c in combinations(near,2):
            if ort(b,c):S.add(a|b|c)
    S=sorted(S,key=sorted);assert len(S)==40
    perms=np.array([[idx[tuple(v-(v@r//4)*r)]for v in A]for r in R])
    si={s:i for i,s in enumerate(S)}
    pp=np.array([[si[frozenset(p[list(s)])]for s in S]for p in perms])
    w=np.array([2 if 4 not in e else 1 for e in EDGES],int)/16
    mu=np.array([sum(w*(pp[:,i]!=i))for i in range(40)])
    tet=int(np.argmin(mu));assert mu[tet]==.25
    return pp,w,tet
def canon(n=6):
    # Set partitions of six input paths, canonical labels.
    def rec(p):
        if len(p)==n:yield tuple(p);return
        for v in range(max(p)+2):yield from rec(p+[v])
    return list(rec([0]))
def instrument():
    n=6;F=np.exp(2j*np.pi*np.arange(n)[:,None]*np.arange(n)[None,:]/n)/np.sqrt(n)
    patterns=canon();assert len(patterns)==203
    maxres=0.;bounds=[]
    for g in (0.,.1,.3,1.):
        E=np.c_[np.full(n,np.sqrt(g)),np.sqrt(1-g)*np.eye(n)]
        assert np.allclose(E@E.T,(1-g)*np.eye(n)+g*np.ones((n,n)))
        for pat in patterns:
            W=np.eye(max(pat)+1)[list(pat)]
            psi= np.einsum('fi,ia,ib->fab',F,W,E)/np.sqrt(n)
            probs=np.sum(abs(psi)**2,axis=2)
            count=W.sum(0);weights=(1-g)*count+g*count**2
            expected=weights/n**2
            res=max(np.max(abs(probs[0]-expected)),np.max(abs(probs.sum(0)-count/n)),abs(np.sum(probs)-1))
            maxres=max(maxres,float(res))
        bounds.append(dict(g=g,success_all_same=(1+5*g)/6,success_all_distinct=1/6,
                  wrong_single_neighbor_conditional=1/(6+20*g),physical_attempt_wrong_neighbor=1/36,
                  normalized_branching_ratio=6/(6+20*g),heralded_birth_death_approx=1/(1+5*g)))
    assert maxres<1e-12
    return dict(patterns=len(patterns),checks=4*len(patterns),max_residual=maxres,bounds=bounds)
def simulate(L,steps,seed,g,eps,herald,start='faithful'):
    P,w,tet=lawdata();rng=np.random.default_rng(seed);par=np.indices((L,)*3).sum(0)%2
    x=np.full((L,)*3,tet,dtype=int)if start=='faithful'else rng.integers(40,size=(L,)*3)
    cs=np.cumsum(w);accepted=attempted=0;tr=[]
    for step in range(steps):
        for q in (0,1):
            nb=np.stack([np.roll(x,s,a) for a in range(3)for s in (-1,1)])
            n=(nb[:,None]==nb[None,:]).sum(1); weights=(1-g)+g*n
            c=np.cumsum(weights,axis=0);total=c[-1]
            u=rng.random(x.shape)*total
            chosen=np.take_along_axis(nb,np.sum(c<u,axis=0)[None,...],axis=0)[0]
            mutation=rng.random(x.shape)<eps
            repair=(par==q)&~mutation
            if herald:success=rng.random(x.shape)<total/36
            else:success=np.ones(x.shape,bool)
            attempted+=int(repair.sum());accepted+=int((repair&success).sum())
            k=np.minimum(np.searchsorted(cs,rng.random(x.shape)),9)
            x=np.where(par!=q,x,np.where(mutation,P[k,x],np.where(success,chosen,x)))
        if step>=steps//2:tr.append(float(np.mean(x==tet)))
    count=np.bincount(x.flatten(),minlength=40)
    return dict(L=L,steps=steps,seed=seed,g=g,eps=eps,herald=herald,start=start,average_faithful=float(np.mean(tr)),final_faithful=float(np.mean(x==tet)),max_share=float(count.max()/x.size),winner=int(count.argmax()),acceptance=accepted/attempted)
def main():
    rows=[]
    for g in (.0,.3,1.):
        for eps in (.05,.2):
            for h in (False,True):
                for seed in (17,31):
                    rows.append(simulate(10,120,seed,g,eps,h))
    return dict(instrument=instrument(),dynamics=rows)
if __name__=='__main__':print(json.dumps(main(),indent=2))
