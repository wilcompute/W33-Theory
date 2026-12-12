"""Exact representation multiplicities, E6 optimality and projective triple-erasure encodings."""
from collections import Counter
from itertools import product,combinations,permutations
from math import comb,sqrt
from fractions import Fraction as F
import numpy as np
import sympy as sp
from scipy.sparse import coo_matrix,csr_matrix,eye
from scipy.optimize import brentq

def cartan(n):
    C=[[2*(i==j) for j in range(n)] for i in range(n)]
    for i,j in [(i,i+1) for i in range(n-2)]+[(2,n-1)]:C[i][j]=C[j][i]=-1
    return C
def orbit(w,C):
    seen={w};todo=[w]
    for a in todo:
        for i,x in enumerate(a):
            if x:
                b=tuple(y-x*z for y,z in zip(a,C[i]))
                if b not in seen:seen.add(b);todo.append(b)
    return seen
def tensor(A,W,C):
    out=Counter()
    for a,ma in A.items():
        for b,mb in W.items():
            x=[i+j+1 for i,j in zip(a,b)];s=1
            while min(x)<0:
                i=next(i for i,v in enumerate(x) if v<0);v=x[i];x=[y-v*z for y,z in zip(x,C[i])];s=-s
            if 0 not in x:out[tuple(y-1 for y in x)]+=s*ma*mb
    assert min(out.values())>=0
    return +out
def reps(n):
    C=cartan(n)
    if n==6:
        w=(1,0,0,0,0,0);W=Counter({a:1 for a in orbit(w,C)});assert len(W)==27
    else:
        rt=orbit(tuple(C[0]),C);assert len(rt)==240
        w=next(a for a in rt if min(a)>=0);W=Counter({a:1 for a in rt});W[(0,)*n]=n
    A={(0,)*n:1};rows=[]
    for i in range(1,5):
        A=tensor(A,W,C);rows.append(dict(power=i,distinct_irreps=len(A),logical_multiplicity=A[w],singlets=A[(0,)*n]))
    assert A[w]=={6:6,8:16}[n]
    return rows

def e6():
    d=27;D=np.zeros((d,d,d),dtype=np.int64)
    for b in range(3):
        for p in permutations(range(3)):
            t=tuple(b*9+3*i+p[i] for i in range(3));s=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            for v in permutations(t):D[v]=s
    for i,j,k in product(range(3),repeat=3):
        for v in permutations((3*i+j,9+3*j+k,18+3*k+i)):D[v]=-1
    support=np.argwhere(D);arr=[]
    for r in range(4):
        coords=[];vals=[]
        for t in support:
            for a in range(d):
                x=list(t);x.insert(r,a);coords.append(x+[a]);vals.append(D[tuple(t)])
        arr.append((np.array(coords),np.array(vals)))
    for pairing in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
        coords=[];vals=[]
        for a,x,y in support:
            for i,j in np.argwhere(D[:,:,x]):
                for k,l in np.argwhere(D[:,:,y]):
                    u=np.zeros(5,int);u[list(pairing)]=[i,j,k,l];u[4]=a;coords.append(u);vals.append(D[a,x,y]*D[i,j,x]*D[k,l,y])
        arr.append((np.array(coords),np.array(vals)))
    def mat(a,site):
        coords,vals=a;row=coords[:,site]*d+coords[:,4];col=np.ravel_multi_index(coords[:,[i for i in range(4) if i!=site]].T,(d,)*3)
        return coo_matrix((vals,(row,col)),shape=(d*d,d**3)).tocsr()
    A=csr_matrix(np.einsum('ibl,jal->iajb',D,D).reshape(d*d,d*d));I=eye(d*d,dtype=np.int64,format='csr')
    v=np.eye(d,dtype=np.int64).ravel();P=csr_matrix(np.outer(v,v));P78=(A-I)@(A-10*I)
    assert ((A+5*I)@(A-I)@(A-10*I)).nnz==0
    B=np.array([[1,1,1,1,0,0,0],[0,0,0,0,1,-2,1]],dtype=np.int64).T
    G0=None;out=[]
    for site in range(4):
        W=[mat(a,site) for a in arr];G=np.array([[x.multiply(y).sum() for y in W] for x in W],dtype=np.int64)
        assert sp.Matrix(G.tolist()).rank()==6
        if G0 is None:G0=G
        assert np.array_equal(G,G0)
        M=[]
        for proj,den in [(P,27),(P78,90)]:
            m=np.array([[(proj@x).multiply(y).sum() for y in W] for x in W],dtype=np.int64)
            assert np.all(m%den==0);M.append(m//den)
        M.append(G-M[0]-M[1])
        g=B.T@G@B;ms=[B.T@m@B for m in M]
        assert g[0,1]==0 and all(m[0,1]==0 for m in ms)
        p=[[F(int(m[i,i]),int(g[i,i])) for m in ms] for i in range(2)]
        assert p==[[F(5,18),F(0),F(13,18)],[F(0),F(5,6),F(1,6)]]
        out.append(dict(site=site,gram=g.tolist(),sector_grams=[m.tolist() for m in ms]))
    T=np.zeros((7,7),int)
    for i in range(4):T[(i+1)%4,i]=1
    T[6,4]=T[5,5]=T[4,6]=1
    assert np.array_equal(T@B,B) and np.array_equal(T.T@G0@T,G0)
    r=np.array([1,78,650])/729;c=np.array([1,4/13,-1/26])
    # C_78=12, C_650=18, C_R=26/3 gives c=[1,4/13,-1/26].
    def p(t):
        v=r/(1-t*c)**2;return v/v.sum()
    t=brentq(lambda t:p(t)@c-.25,0,.99999);target=p(t);w=target[0]*18/5
    assert 0<w<1 and np.allclose(target,w*np.array([5/18,0,13/18])+(1-w)*np.array([0,5/6,1/6]))
    # Exact attainment: normalized distributions satisfying charge1/4 lie on this line.
    # Optimizer lies on segment iff p0 in [0,5/18]; enclose using rational root bracket.
    rr=[F(i,729) for i in (1,78,650)];cc=[F(1),F(4,13),F(-1,26)]
    def ww(t):return [a/(1-t*b)**2 for a,b in zip(rr,cc)]
    def ch(t):
        v=ww(t);return sum(a*b for a,b in zip(v,cc))/sum(v)
    lo,hi=F(932760225979,10**12),F(932760225980,10**12)
    assert ch(lo)<F(1,4)<ch(hi)
    wl,wh=zip(*(sorted(v) for v in zip(ww(lo),ww(hi))))
    assert wh[0]/sum(wl)<F(5,18)
    return dict(gram=G0.tolist(),rank=6,cyclic_sector_dimension=2,weight=w,theta=t,sector_probabilities=target.tolist(),fidelity=float(np.sum(np.sqrt(target*r))**2),site_certificates=out)

def group(r,poly):
    q=2**r
    def mul(a,b):
        z=0
        while b:
            if b&1:z^=a
            b>>=1;a<<=1
            if a&q:a^=poly
        return z
    inv={a:next(b for b in range(1,q) if mul(a,b)==1) for a in range(1,q)}
    G=[]
    for a,b,c,d in product(range(q),repeat=4):
        if next((x for x in (a,b,c,d) if x),0)!=1 or mul(a,d)==mul(b,c):continue
        v=[]
        for x in range(q+1):
            u,w=(a,c) if x==q else (mul(a,x)^b,mul(c,x)^d)
            v.append(mul(u,inv[w]) if w else q)
        G.append(tuple(v))
    assert len(G)==q*(q*q-1)==len(set(G))==len({(g[0],g[1],g[2]) for g in G})
    return G
def cycles(g):
    seen=set();out=[]
    for i in range(len(g)):
        if i in seen:continue
        n=0
        while i not in seen:seen.add(i);n+=1;i=g[i]
        out.append(n)
    return tuple(sorted(out))
def mult(n,j):
    if j<0 or j>n or (n-j)%2:return 0
    k=(n-j)//2;return comb(n,k)-(comb(n,k-1) if k else 0)
def bound(n,t):
    z=mult(n+1,0)
    return sum(sum(sqrt((J+1)*mult(t,j)*mult(n-t,J)/(2*(j+1)*z)) for J in (j-1,j+1) if J>=0)**2 for j in range(t%2,t+1,2))
def counts(G):
    n=len(G[0]);m=(n-1)//2;hist=Counter(map(cycles,G));a=b=0
    for cyc,c in hist.items():
        f=[1]+[0]*n
        for k in cyc:
            for i in range(n,k-1,-1):f[i]+=f[i-k]
        a+=c*f[m];b+=c*f[m-1]
    assert a%len(G)==b%len(G)==0
    return a//len(G),b//len(G)
def construct(G):
    n=len(G[0]);m=(n-1)//2;seen={};orbs=[]
    for s in combinations(range(n),m):
        if s in seen:continue
        orb={tuple(sorted(g[i] for i in s)) for g in G};i=len(orbs);orbs.append(orb);seen.update({v:i for v in orb})
    rows=[];targets=set()
    for s in combinations(range(n),m-1):
        if s in targets:continue
        targets.update(tuple(sorted(g[i] for i in s)) for g in G)
        v=[0]*len(orbs)
        for j in range(n):
            if j not in s:v[seen[tuple(sorted(s+(j,)))]]+=1
        rows.append(v)
    B=sp.Matrix(rows);ns=B.nullspace();assert len(ns)==1
    x=ns[0];x=x*sp.ilcm(*[v.q for v in x]);x=np.array(x,dtype=np.int64).ravel()
    A=np.zeros(2**n,dtype=np.int64)
    for i,orb in enumerate(orbs):
        for s in orb:A[sum(1<<j for j in s)]=x[i]
    C=np.zeros_like(A)
    for i in np.flatnonzero(A):
        for j in range(n):
            if not i>>j&1:C[i|(1<<j)]+=A[i]
    assert A@A==C@C==30600 and A@C==0
    V=np.stack([A,C],axis=-1).reshape((2,)*n+(2,));rho=None
    for subset in [(0,1,2),(0,3,7),(2,5,n-1)]:
        W=V.transpose((n,)+subset+tuple(i for i in range(n) if i not in subset)).reshape(16,-1);R=W@W.T
        if rho is None:rho=R
        assert np.array_equal(R,rho)
    # Verify spectrum of reference+three erased spins agrees with singlet projector.
    ev=np.linalg.eigvalsh(rho/(2*(A@A)));expected=[]
    for J in range(0,5,2):
        expected += [mult(n-3,J)/((J+1)*mult(n+1,0))]*((J+1)*mult(4,J))
    assert np.allclose(ev,sorted(expected))
    return dict(coefficients=x.tolist(),norm_squared=int(A@A),orbits=len(orbs),target_orbits=len(rows),dimension=len(ns),explicit_triples_checked=3,all_triples_by_transitivity=comb(n,3),fidelity=bound(n,3))
def projective():
    out=[]
    for r,p in [(2,7),(3,11),(4,19),(5,37)]:
        G=group(r,p);a,b=counts(G);n=len(G[0])
        row=dict(N=n,group_order=len(G),subset_orbits=[a,b],spin_half_invariants=a-b)
        if a>b:row['achievable_F3']=bound(n,3)
        if n==17:row['explicit_code']=construct(G)
        out.append(row)
    assert [r['spin_half_invariants'] for r in out]==[0,0,1,3991]
    return out
if __name__=='__main__':
    import json
    print(json.dumps(dict(E6_multiplicities=reps(6),E8_multiplicities=reps(8),E6_optimal=e6(),projective=projective()),indent=2))
