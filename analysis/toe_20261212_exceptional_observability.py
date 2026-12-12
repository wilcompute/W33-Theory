"""Exact graph observability and virtual exchange gaps on W33 and E8."""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
import numpy as np
import sympy as sp
import json

def geom():
    V=[v for v in product(range(3),repeat=4) if any(v) and next(x for x in v if x)==1]
    J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
    X=np.array(V);A=((X@J@X.T)%3==0).astype(int)-np.eye(40,dtype=int)
    assert np.array_equal(A@A,8*np.eye(40,dtype=int)-2*A+4*np.ones((40,40),int))
    return V,A

def modular_rank(A,p=1009):
    A=np.array(A,dtype=np.int64)%p;r=0
    for j in range(A.shape[1]):
        ix=np.flatnonzero(A[r:,j])
        if not len(ix):continue
        k=r+int(ix[0]);A[[r,k]]=A[[k,r]]
        A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r])%p;r+=1
        if r==A.shape[0]:break
    return r

def ports(A,vals,pool=None):
    n=len(A);I=np.eye(n,dtype=np.int64)
    # Integral numerator of spectral projector (same column space).
    Ps=[]
    for v,m in vals:
        P=I.copy()
        for w,_ in vals:
            if w!=v:P=P@(A-w*I)
        assert np.array_equal(A@P,v*P)
        assert modular_rank(P)==m
        Ps.append(P)
    k=max(m for v,m in vals)
    rng=np.random.default_rng(20261212+n)
    for trial in range(1000):
        S=sorted(map(int,rng.choice(n if pool is None else pool,k,replace=False)))
        if all(modular_rank(P[S])==m for P,(v,m) in zip(Ps,vals)):break
    else:return dict(minimum_lower=k,witness=None)
    return dict(minimum_ports=k,witness=S,modular_ranks=[modular_rank(P[S]) for P in Ps],trials=trial+1)

def roots():
    R=[]
    for i,j in combinations(range(8),2):
        for a,b in product((-2,2),repeat=2):
            v=[0]*8;v[i]=a;v[j]=b;R.append(v)
    R += [v for v in product((-1,1),repeat=8) if v.count(-1)%2==0]
    R=np.array(R);A=(R@R.T==4).astype(np.int64)
    # Distinct eigenvalues integer; verify annihilating polynomial and traces.
    ev=np.linalg.eigvalsh(A);vals=sorted(Counter(np.rint(ev).astype(int)).items())
    assert np.max(abs(ev-np.rint(ev)))<1e-10
    assert vals==[(-4,84),(-2,112),(8,35),(28,8),(56,1)]
    I=np.eye(240,dtype=np.int64);P=I.copy()
    for v,m in vals:P=P@(A-int(v)*I)
    assert not P.any()
    return R,A,[(int(v),m) for v,m in vals]
def distances(A):
    n=len(A);D=np.full((n,n),n,dtype=int);D[A!=0]=1;np.fill_diagonal(D,0)
    for k in range(n):D=np.minimum(D,D[:,k,None]+D[None,k,:])
    return D

def run():
    V,A=geom();vals=[(-4,15),(2,24),(12,1)]
    w=ports(A,vals);assert w['minimum_ports']==24
    R,B,rv=roots()
    pool=[i for i,r in enumerate(R) if next(x for x in r if x)>0]
    assert len(pool)==120
    e=ports(B,rv,pool);assert e.get('minimum_ports')==112,e
    # Generic signed edges break full transitive symmetry. An exact cyclic
    # port witness suffices to eliminate dark modes (not to prove a gap).
    signed=[]
    for G in (A,B):
        n=len(G);rng=np.random.default_rng(212+n)
        for trial in range(20):
            Q=np.triu(G*rng.choice([-1,1],size=(n,n)),1);Q=Q+Q.T
            v=np.eye(n,dtype=np.int64)[:,0];K=[]
            for _ in range(n):
                K.append(v);v=Q@v%1009
            rank=modular_rank(np.array(K).T)
            if rank==n:break
        assert rank==n,(n,rank)
        signed.append(dict(n=n,rank=rank,trial=trial+1,seed=212+n,prime=1009))

    D=distances(A);E=distances(B)
    # Single-root coupling to independent probes: adjacency eigenspace dark
    # dim m-1 (vertex transitive gives nonzero projection to all eigenspaces).
    # Gap transfer on an engineered acyclic hierarchy with t=alpha a;
    # graph distance alone does NOT establish this in uniform hopping.
    alpha=F(1,10);ratio=F(147,8)*alpha**4
    levels=[str(ratio**k) for k in range(int(E.max())+1)]
    return dict(W33=dict(spectrum=vals,ports=w,contact_points=[V[i] for i in w['witness']],
        distance_shells=dict(Counter(map(int,D[0]))),single_port_dark=37),
        E8=dict(spectrum=rv,ports=e,distance_shells=dict(Counter(map(int,E[0]))),single_port_dark=235),
        signed_one_port=signed,engineered_scale_ratio=str(ratio),engineered_level_scales=levels,
        scope='exact spectral-projector rank certificates over finite field imply real rank; lower bound max eigenspace multiplicity. Scale-separated quartet chain is comparator, not uniform W33/E8 mass spectrum.')
if __name__=='__main__':print(json.dumps(run(),indent=2))
