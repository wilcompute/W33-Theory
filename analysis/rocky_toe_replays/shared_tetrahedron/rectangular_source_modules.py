"""Exact finite-field rank replay for tensor source modules on sheared period lattices."""
from collections import deque
from math import comb
import numpy as np
pairs=[(a,b) for a in range(3) for b in range(a,3)]
def rank(A,p):
    A=A.copy()%p;r=0
    for j in range(A.shape[1]):
        nz=np.flatnonzero(A[r:,j])
        if not len(nz):continue
        t=r+nz[0];A[[r,t]]=A[[t,r]]
        A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        x=A[:,j].copy();x[r]=0
        A=(A-x[:,None]*A[r])%p;r+=1
        if r==A.shape[0]:break
    return r
def run(P,p):
    rows=[tuple(map(int,r)) for r in P]
    adj=np.array([np.cross(rows[i],rows[j]) for i,j in ((1,2),(2,0),(0,1))]).T
    det=int(sum(rows[0][i]*adj[i,0] for i in range(3)));N=abs(det)
    assert N and np.max(np.abs(adj@P-det*np.eye(3)))==0
    vec=[tuple(map(int,adj[:,i])) for i in range(3)]
    def inc(key,i):return tuple((x+y)%N for x,y in zip(key,vec[i]))
    index={(0,0,0):0}; queue=deque(index)
    while queue:
        x=queue.popleft()
        for i in range(3):
            y=inc(x,i)
            if y not in index:index[y]=len(index);queue.append(y)
    assert len(index)==N
    X=[]
    for i in range(3):
        A=np.zeros((N,N),dtype=np.int32)
        for x,j in index.items():A[index[inc(x,i)],j]=1
        X.append(A)
    Id=np.eye(N,dtype=np.int32);D=[A-Id for A in X];H=[2*Id-X[i]-X[i].T for i in range(3)]
    C=np.concatenate([X[i]@sum(H[a] for a in range(3) if a!=i) if i==j else 2*D[i]@D[j] for i,j in pairs],axis=1)
    Z=np.zeros_like(Id)
    R=np.concatenate([np.concatenate([(D[i] if k==j else Z)+(D[j] if k==i else Z)
                                       for k in range(3)]) for i,j in pairs],axis=1)
    c=N-rank(C,p);r=3*N-rank(R,p);j=3-rank(P,p)
    assert (c,r)==(1+j,3+comb(j,2))
    k=2*N+c+r
    print(P.tolist(),p,'source codims',c,r,'tensor CSS logical count',k)
for p,Ls in [(3,((2,2,2),(3,2,2),(2,3,2),(3,3,2),(3,3,3),(6,4,3))),
             (5,((3,4,2),(5,3,2),(5,5,2),(5,5,5)))]:
    for L in Ls:run(np.diag(L),p)
for P,p in [([[3,1,0],[0,3,0],[0,0,2]],3),([[3,3,0],[0,6,0],[0,0,2]],3),
            ([[3,1,0],[0,3,1],[0,0,3]],3),([[5,2,0],[0,5,0],[0,0,2]],5)]:
    run(np.array(P),p)
