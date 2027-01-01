"""Five registers and one coherent port. The record is the permutation itself."""
import itertools as it,json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
A=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]],float)
P=list(it.permutations(range(5)))
def swap(x,a):
    y=list(x); y[0],y[a+1]=y[a+1],y[0]
    return P.index(tuple(y))
t=np.array([[swap(x,a) for a in range(4)] for x in P])
def walk(C,n=400):
    def step(v):return (v@C.T)[t,np.arange(4)]
    v=np.zeros((120,4),dtype=C.dtype);v[0,0]=1
    init=v.copy()
    rows=[]
    for i in range(1,n+1):
        v=step(v)
        w=np.linalg.eigvalsh(v.conj().T@v)
        e=-w@np.log2(w.clip(1e-16))
        rows.append([i,float(e),float(abs(v[0,0])**2),int((abs(v)**2>1e-14).any(1).sum())])
    for _ in range(n):v=v[t,np.arange(4)]@C.conj()
    assert np.linalg.norm(v-init)<1e-10
    return rows
C=A/np.sqrt(3)
r=walk(C)
assert abs(r[71][2]-(.866860280246306))<1e-10
U=np.zeros((480,480))
for a in range(4):
    for j in range(120):U[4*t[j,a]+a,4*j:4*j+4]=A[a]

# Integral minimal polynomial certificate for the symmetrized step
from scipy.sparse import csr_matrix,eye
D=csr_matrix((U+U.T).astype(np.int64))
K=D@D
Id=eye(480,dtype=np.int64,format='csr')
roots=[0,4,6,9,10,12]
mult=[]
for u in roots:
    M=Id;v=1
    for q in roots:
        if q!=u:
            M=M@(K-q*Id);v*=u-q
    assert (M@(K-u*Id)).nnz==0
    mult.append(int(M.diagonal().sum())//v)
assert mult==[112,96,80,64,48,80]
# A no-repeat trajectory can move the blank away but net direct transfer telescopes.
X=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
V=U/np.sqrt(3)
w,R=np.linalg.eigh(V+V.T)
Z=R[:,abs(w)<1.e-8]
v,F=np.linalg.eigh(1j*Z.T@V@Z)
B=Z@F[:,v>0]
speeds=[]
for y in ([1,0,0],[1,1,1],[1,1,0]):
    q=y/np.linalg.norm(y)
    speeds.append(np.linalg.eigvalsh(B.conj().T@(np.tile(X@q,120)[:,None]*B)).tolist())
assert not np.allclose(speeds[0],speeds[1])
print(mult,r[71])
(p/'memory.json').write_text(json.dumps(dict(mult=mult,speeds=speeds,history=r),indent=1)+'\n')
