"""Gauge quotient and exact complementary-minor curvature checks."""
from finite_ternary_helicity import *
from functools import lru_cache
import numpy as np
def f3(v):return sp.Poly(v,*p,modulus=3).as_expr()
def qb(s):return [x for x in basis(s) if x[2]<2]
@lru_cache(None)
def reduce_mon(b):
    a,c,d=b
    if d<2:return {b:1}
    out=defaultdict(int)
    for m in [(a+2,c,d-2),(a,c+2,d-2)]:
        for k,v in reduce_mon(m).items():out[k]-=v
    return out
def quotient(s):
    B=qb(s);idx={b:i for i,b in enumerate(B)};G=sp.zeros(len(B),len(qb(s-1)))
    for j,b in enumerate(qb(s-1)):
        for i in range(3):
            c=list(b);c[i]+=1
            for d,v in reduce_mon(tuple(c)).items():G[idx[d],j]+=p[i]*v
    return G
def plucker(G):
    n=G.rows;H=sp.zeros(n)
    for i in range(n):
        for j in range(i+1,n):
            H[i,j]=f3((-1)**(i+j)*G[[k for k in range(n) if k not in [i,j]],:].det(method='domain-ge'))
            H[j,i]=-H[i,j]
    assert (H*G).applyfunc(f3)==sp.zeros(n,G.cols)
    return H
def rref(A):
    A=np.array(A,dtype=np.int64)%3;r=0;piv=[]
    for j in range(A.shape[1]):
        t=np.flatnonzero(A[r:,j])
        if not len(t):continue
        k=r+t[0];A[[r,k]]=A[[k,r]];row=A[r]*A[r,j]%3
        A=(A-A[:,j,None]*row[None,:])%3;A[r]=row;r+=1;piv.append(j)
        if r==A.shape[0]:break
    return A,piv
def coeffrows(M,d):
    B=basis(d)
    return np.array([[int(sp.Poly(M[i,j],*p).coeff_monomial(b))%3 for j in range(M.cols) for b in B] for i in range(M.rows)])
def analyze(s):
    G=quotient(s);H=plucker(G);K,F=symbol(s);reprs=[basis(s).index(v) for v in qb(s)];Kq=K[:,reprs].applyfunc(f3)
    R=coeffrows(H,2*s-1);Q=coeffrows(Kq,2*s-1)
    r=len(rref(R)[1]);k=len(rref(Q)[1]);union=len(rref(np.vstack([R,Q]))[1]);assert union==r
    # exact identity over F3 and output matrices as strings;
    return G,H,Kq,dict(spin=s,quotient_dimension=G.rows,plucker_constant_generators=r,original_constant_generators=k,missing=r-k,union=union,
        G=[[str(v) for v in G.row(i)] for i in range(G.rows)],H=[[str(v) for v in H.row(i)] for i in range(H.rows)])
if __name__=='__main__':
    out=[]
    for s in [1,2,3,4]:
        G,H,Kq,row=analyze(s);rows=[]
        for m in [1,3]:
            N=15*m**3;rk=rank_matrix(H,m);rg=rank_matrix(G,m)
            rows.append(dict(m=m,sites=N,n=G.rows*N,rank_H=rk,rank_G=rg,k=G.rows*N-rk-rg))
        row['periods']=rows;out.append(row);print({k:v for k,v in row.items() if k not in ['G','H']},file=sys.stderr,flush=True)
    print(json.dumps(out,indent=2))
