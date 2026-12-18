"""Parallel Hermitian generators and link compensation on the Petersen module."""
from pathlib import Path
import json,numpy as np
from itertools import combinations
P=list(combinations(range(5),2))
H=np.array([[9 if a==b else -3 if set(a)&set(b) else 3 for b in P] for a in P])
V=np.linalg.eigh(H)[1][:,-5:]
def R(h):
    return V[[P.index(tuple(sorted((h[i],h[j])))) for i,j in P]].T@V
def basis(skew):
    A=[]
    for i,j in combinations(range(5),2):
        m=np.zeros((5,5));m[i,j]=1;m[j,i]=(-1 if skew else 1)
        A.append(m/np.sqrt(2))
    if not skew:
        for j in range(1,5):
            A.append(np.diag([1]*j+[-j]+[0]*(4-j))/np.sqrt(j*(j+1)))
    return np.array(A)
links=json.loads(Path(__file__).with_name('toe_20261218_schlafli_transport.json').read_text())['links']
out={}
for skew in [False,True]:
    B=basis(skew)
    n=len(B)
    A=np.zeros((27,n,27,n))
    for i,j,h in links:
        r=R(h)
        A[j,:,i,:]=np.einsum('iab,jab->ij',B,r@B@r.T)
    A=A.reshape(27*n,-1)
    assert np.allclose(A,A.T)
    vals,c=np.unique(np.linalg.eigvalsh(A).round(7),return_counts=True)
    print(vals,c)
    out['imaginary' if skew else 'real']=list(zip(vals.tolist(),c.tolist()))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
# Rational integer representation on End(V) including the scalar trace.
import sympy as sp
rows=list(sp.Matrix(H).rref()[1])
G=sp.Matrix(H)[rows,rows]
N=np.zeros((675,675),dtype=np.int64)
for i,j,h in links:
    cols=[P.index(tuple(sorted((h[a],h[b])))) for a,b in (P[k] for k in rows)]
    r=G.inv()*sp.Matrix(H)[rows,cols]
    assert all(x.is_Integer for x in r)
    N[25*j:25*j+25,25*i:25*i+25]=np.kron(np.array(r,dtype=int),np.array(r.inv().T,dtype=int))
I=np.eye(675,dtype=np.int64)
from scipy.sparse import csr_matrix
L=csr_matrix(N)
D=I
scale=1
for t in [-8,-4,-2,-1,1,2,4,8]:
    D=L@D-t*D
    scale*=16-t
print(rows,scale,D.max())
assert np.array_equal(135*D,scale*np.outer(np.tile(np.eye(5,dtype=int).ravel(),27),np.tile(np.eye(5,dtype=int).ravel(),27)))
# Alternating best response. Correct the connection by minimal principal rotations.
rays=[(i,j,R(h)) for i,j,h in links]
rng=np.random.default_rng(980)
def projector(m):
    a=np.linalg.eigh(m)[1][...,-2:]
    return a@a.swapaxes(-1,-2)
best=1e9
adj=[[ (j,r) for i,j,r in rays if i==a] for a in range(27)]
for trial in range(10):
    q=rng.normal(size=(27,5,5))
    p=projector(q+q.transpose(0,2,1))
    for k in range(200):
        old=p.copy()
        for i in rng.permutation(27):
            p[i]=projector(sum(r.T@p[j]@r for j,r in adj[i]))
        if np.linalg.norm(p-old)<1e-9:break
    energy=sum(np.linalg.norm(p[j]-r@p[i]@r.T)**2 for i,j,r in rays if i<j)
    if energy<best:best=energy;opt=p.copy()
print(best,8*27*1.2)
p=opt
angles=0
for i,j,r in rays:
    if i>j:continue
    a=r@p[i]@r.T;b=p[j]
    F=np.linalg.eigh(a)[1]; G=np.linalg.eigh(b)[1]
    rotations=[]
    for sl in [slice(0,3),slice(3,5)]:
        U,d,V=np.linalg.svd(G[:,sl].T@F[:,sl])
        rotations.append((d,G[:,sl]@U,F[:,sl]@V.T))
    O=sum(u@v.T for d,u,v in rotations)
    if np.linalg.det(O)<0:
        d,u,v=min(rotations,key=lambda z:z[0][-1])
        O-=2*np.outer(u[:,-1],v[:,-1])
    assert np.linalg.det(O)>0 and np.allclose(O@a@O.T,b)
    angles+=np.linalg.norm(O-np.eye(5))**2
out.update(lower=259.2,witness=best,rotation_cost=angles,projectors=p.tolist())
Path(__file__).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
