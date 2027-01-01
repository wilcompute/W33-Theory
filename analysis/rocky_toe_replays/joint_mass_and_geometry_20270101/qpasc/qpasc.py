"""Exact finite Grassmann up-operator, edge stabilizer and common affine lift."""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
import json
import numpy as np
from fractions import Fraction

def spaces(p,n=4):
    out=[]
    for k in range(n+1):
        for piv in combinations(range(n),k):
            free=[(i,j) for i in range(k) for j in range(piv[i]+1,n) if j not in piv]
            for vals in product(range(p),repeat=len(free)):
                A=np.zeros((k,n),dtype=int)
                for i,j in enumerate(piv): A[i,j]=1
                for (i,j),v in zip(free,vals): A[i,j]=v
                members=0
                for c in product(range(p),repeat=k):
                    v=np.array(c,dtype=int)@A%p
                    members|=1<<sum(int(x)*p**j for j,x in enumerate(v))
                out.append((k,members))
    return out

def gb(p,n,k):
    if k<0 or k>n:return 0
    f=Fraction(1)
    for j in range(k):f*=Fraction(p**(n-j)-1,p**(k-j)-1)
    return int(f)

def blocks(p):
    return [[],[p*(p+1)]*2,[(p+1)*(p*p+1),(p*p+p+1)*(p+1),(p*p+p+1)*(p+1),(p+1)*(p*p+1)]]

def gaps(ws,h=1.,lam=1.):
    D=h*np.eye(len(ws)+1)+lam*np.diag(np.sqrt(ws),-1) if ws else np.array([[h]])
    return np.linalg.svd(D,compute_uv=False)

def check(p):
    S=spaces(p); n=len(S); H=(1<<(p*p))-1
    K=[(k,(m&H).bit_count()) for k,m in S]; K=[(k,next(r for r in range(3) if p**r==size)) for k,size in K]
    O=sorted(set(K)); C=Counter(K)
    assert len(O)==9
    for k,r in O: assert C[k,r]==p**((2-r)*(k-r))*gb(p,2,r)*gb(p,2,k-r)
    I={o:i for i,o in enumerate(O)}; U=np.zeros((n,n),dtype=np.int64)
    byrank=[[i for i,(k,_) in enumerate(S) if k==j] for j in range(5)]
    for k in range(4):
        for i in byrank[k]:
            for j in byrank[k+1]:
                if S[i][1]&S[j][1]==S[i][1]: U[j,i]=1
    comm=U.T@U-U@U.T
    diag=[(p**(4-k)-p**k)//(p-1) for k,_ in S]
    assert np.array_equal(comm,np.diag(diag))
    B=np.zeros((n,9))
    for i,o in enumerate(K):B[i,I[o]]=1/np.sqrt(C[o])
    V=B.T@U@B
    inv=float(np.max(np.abs(U@B-B@V))); assert inv<1e-12
    w=blocks(p)
    # exact symmetric chain norm squares from commutator
    for r,ws in enumerate(w[::-1]):
        k=r
        seq=np.cumsum([(p**(4-u)-p**u)//(p-1) for u in range(k,4-k)]).tolist()
        assert seq==ws
    test=[]
    for lam in (1.,3.,9.):
        actual=np.sort(np.linalg.svd(np.eye(9)+lam*V,compute_uv=False))
        model=np.sort(np.concatenate([gaps(v,lam=lam) for v in w]))
        assert np.max(abs(actual-model))<1e-10
        a,b,c=[float(min(gaps(v,lam=lam))) for v in w]
        test.append(dict(lambda_=lam,gaps=[a,b,c],mass_ratio=c*a/b**2))
    if p<=3:
        actual=np.sort(np.linalg.svd(np.eye(n)+U,compute_uv=False))
        mult=[gb(p,4,2)-gb(p,4,1),gb(p,4,1)-1,1]
        model=np.sort(np.concatenate([np.tile(gaps(v),m) for v,m in zip(w,mult)]))
        assert np.max(abs(actual-model))<1e-10
    ratio=Fraction(p*p,gb(p,4,2))
    return dict(field=p,total=n,rank_counts=[len(x) for x in byrank],orbits=[[*o,C[o]] for o in O],incidences=int(U.sum()),chain_squares=w,compression_error=inv,asymptotic_ratio=str(ratio),finite=test)

def symplectic_chart(p):
    # chart consists of graphs of symmetric M on fixed complementary Lagrangian
    points=list(product(range(p),repeat=3))
    rankone=[v for v in points if v!=(0,0,0) and (v[0]*v[2]-v[1]*v[1])%p==0]
    assert len(rankone)==p*p-1
    N=len(points); table={v:i for i,v in enumerate(points)}; A=np.zeros((N,N),dtype=int)
    for i,x in enumerate(points):
        for d in rankone:A[i,table[tuple((a+b)%p for a,b in zip(x,d))]]=1
    assert np.array_equal(A,A.T) and np.all(A.sum(axis=0)==p*p-1)
    ev=np.linalg.eigvalsh(A)
    eig=Counter(round(float(e),7) for e in ev)
    # direct rank-one adjacency equivalently graph planes intersect at dimension 1
    for x,y in combinations(points,2):
        a,b,c=((v-w)%p for v,w in zip(x,y))
        assert bool(A[table[x],table[y]])==((a*c-b*b)%p==0)
    return dict(field=p,chart_size=N,live_directions=len(rankone),spectrum={str(k):v for k,v in sorted(eig.items())})
def main():
    rows=[check(p) for p in (2,3,5)]
    chart=[symplectic_chart(p) for p in (2,3,5,7)]
    # native q3 lift of four projective rank-one matrices
    directions=np.array([[1,0,0],[0,0,1],[1,1,1],[1,-1,1]])
    assert abs(round(np.linalg.det(directions[:3])))==1
    metric=directions.T@directions
    # covariant transport: simultaneous change of L and subspace S maps orbit basis exactly.
    out=dict(rows=rows,charts=chart,q3_lift_metric=metric.tolist(),det_metric=int(round(np.linalg.det(metric))),note="No mass fit. Selected 9-dimensional P2-invariant fiber and affine chart supplied; hopping between fibers must be derived.")
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
