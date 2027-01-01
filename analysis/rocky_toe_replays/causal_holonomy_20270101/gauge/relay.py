"""Exactly gauge-invariant vertex relay on one degree-two four-edge cycle."""
from fractions import Fraction as F
from itertools import product
import numpy as np, json
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from pathlib import Path
P=Path(__file__).parent

def neigh(x,N):
    for i in range(4):
        for s in (-1,1):
            if 0<=x[i]+s<N: yield x[:i]+(x[i]+s,)+x[i+1:]
def cost(x):return sum(x[i]!=x[(i+1)%4] for i in range(4))
def n(j,N):return int(j>0)+int(j<N-1)
def d2(x,N):return F(sum(n(j,N) for j in x),2)
def coeffs(N):
    T=[[F(0) for _ in range(N)] for j in range(N)]
    for j in range(N):
        a=(j,)*4
        for s in neigh(a,N):
            T[j][j]+=d2(s,N)/cost(s)**2
            for z in neigh(s,N):
                if cost(z)==0:continue
                for w in neigh(z,N):
                    if cost(w)==0:continue
                    for b in neigh(w,N):
                        if cost(b)==0:T[j][b[0]]-=F(1,cost(s)*cost(z)*cost(w))
    for j in range(N):
        for k in range(N):
            if j!=k:assert T[j][k]==(-F(5,2) if abs(j-k)==1 else 0)
    return T

def trial(N,t,epsilon):
    C=coeffs(N); labs=list(product(range(N),repeat=4)); D=len(labs); ix={a:i for i,a in enumerate(labs)}
    # E=electric coefficient per edge in S3 Laplacian units. Physical epsilon=t^4*epsilon.
    D4=lambda a:sum(-float(C[j][j])/4 + epsilon*j*(j+2) for j in a)
    diag=np.array([cost(a)+t*t*float(d2(a,N))+t**4*D4(a) for a in labs]); entries=[(i,ix[b]) for i,a in enumerate(labs) for b in neigh(a,N)]
    rr,cc=np.array(entries).T
    H=diags(diag)+coo_matrix((np.full(len(rr),-t),(rr,cc)),shape=(D,D)).tocsr()
    ev,U=eigsh(H,k=N,which='SA',tol=1e-12); ids=np.argsort(ev);ev=ev[ids];U=U[:,ids];
    target=np.diag([4*epsilon*j*(j+2) for j in range(N)])+np.diag(np.full(N-1,-2.5),1)+np.diag(np.full(N-1,-2.5),-1)
    e0=np.linalg.eigvalsh(target); leak=1-np.sum(np.abs(U[[ix[(j,)*4] for j in range(N)],:])**2,axis=0)
    return dict(N=N,t=t,dim=D,scaled_low_energies=(ev/t**4).tolist(),target=e0.tolist(),max_error=float(max(abs(ev/t**4-e0))),max_mismatch_probability=float(max(leak)))

if __name__=='__main__':
    cases=[trial(N,t,.2) for N in (2,3,4,6) for t in (.06,.035,.02)]
    data=dict(coefficients={str(N):[[str(x) for x in row] for row in coeffs(N)] for N in range(2,9)},cases=cases)
    print(json.dumps(data,indent=2));(P/'relay.json').write_text(json.dumps(data,indent=2)+'\n')
