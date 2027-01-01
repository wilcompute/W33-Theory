"""Signed port permutations and an exact midpoint form. No continuum fit."""
import numpy as np,itertools as it,json
from pathlib import Path
p=Path(__file__).resolve().parent
I=np.eye(4,dtype=int)
A=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])
X=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
def lifts(A):
    v=[]
    for perm in it.permutations(range(4)):
        P=I[list(perm)]
        for d in it.product([1,-1],repeat=4):
            R=np.diag(d)@P
            if np.array_equal(R@A@R.T,A):v.append(R)
    return v
L=lifts(A)
assert len(L)==24
Q=[R for R in L if np.array_equal(R@R,-I)]
assert len(Q)==6
B=np.array([(np.diag(x)@A+A@np.diag(x))//2 for x in X.T])
assert all(any(np.array_equal(b,R) for R in Q) for b in B)
for i,j in it.combinations(range(3),2):
    assert np.array_equal(B[i]@B[j],-B[j]@B[i])
G=1j*B
assert np.allclose(G[0]@G[1]@G[2],1j*I)
# quaternion subgroup times an order-three automorphism
R=next(r for r in L if np.array_equal(r@r@r,I) and not np.array_equal(r,I))
assert len({tuple((np.linalg.matrix_power(R,j)@u).flat) for j in range(3) for u in Q+[I,-I]})==24
rng=np.random.default_rng(101)
err=[]
for _ in range(500):
    n=np.sqrt(rng.dirichlet(np.ones(3)))
    k=rng.uniform(-np.pi,np.pi,3)
    C=1j*A*np.einsum('ia,ja,a->ij',X,X,n)/2+1j*A*n.sum()/2
    U=np.exp(-1j*X@k)[:,None]*C
    assert np.allclose(U.conj().T@U,I)
    D=np.diag(np.exp(-.5j*X@k))
    H=(U.conj().T-U)/(2j)
    err.append(np.linalg.norm(H-D@np.tensordot(n*np.sin(k),G,1)@D.conj().T))
assert max(err)<1e-12
# mixed bracket convergence in the midpoint convention
w=np.array([.52,.31,.17])
samples=rng.normal(size=(120,3,3))
def spin(k,a,b,h):
    def F(k):return np.tensordot(np.sqrt(w)*np.sin(h*k)/h,G,1)
    i,j,l,f=map(F,[k,k+a,k+b,k+a+b])
    return ((f-l)@(l-i)-(f-j)@(j-i))/4
def goal(k,a,b):
    u,v=[np.tensordot(np.sqrt(w)*x,G,1) for x in (a,b)]
    return (u@v-v@u)/4
rms=[np.sqrt(np.mean([np.linalg.norm(spin(*x,h)-goal(*x))**2 for x in samples])) for h in [.1,.05,.025,.0125,.00625]]
assert rms[-1]<.26*rms[-2]
print(len(L),len(Q),max(err),rms)
(p/'spin.json').write_text(json.dumps(dict(lifts=len(L),order4=len(Q),B=B.tolist(),error=max(err),midpoint=rms),indent=1)+'\n')
