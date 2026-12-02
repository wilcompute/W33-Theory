"""Independent reduced Cotton-algebra stroboscopic check.
Imports the pinned parallel commit's matrices (the import runs its original replay).
"""
import numpy as np
from itertools import product
from scipy.linalg import null_space
from toe_20261202f_dual_prepotential_lattice import matrices, B, vec
dt = .25
def shear(k):
    q,K,D,G,U,V=matrices(k); r=float(q@q)
    x,y,z=q
    Cq=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
    L=np.column_stack([.5j*vec(Cq@H+(Cq@H).T) for H in B])
    I=np.eye(6); Z=np.zeros_like(I)
    L12=U.conj().T@L@V; L21=L12.conj().T
    F=np.block([[I,dt*L12],[-dt*L21,I-dt*dt*L21@L12]])
    X=U.conj().T@D@V
    J=np.block([[Z,X],[-X.conj().T,Z]])
    E1=U.conj().T@K@U; E2=V.conj().T@K@V
    C=.5*dt*(E1@L12)
    S=np.block([[E1,C],[C.conj().T,E2]])
    T=null_space(G.T)
    Q=np.block([[U.conj().T@T,np.zeros((6,2))],[np.zeros((6,2)),V.conj().T@T]])
    eig=np.linalg.eigvals(Q.conj().T@F@Q)
    target=2*np.arcsin(dt*np.sqrt(r)/2)
    err=np.max(np.abs(np.sort(np.angle(eig))-target*np.array([-1,-1,1,1])))
    assert np.min(np.linalg.eigvalsh(Q.conj().T@S@Q))>0
    return err,np.linalg.norm(F@J@F.conj().T-J),np.linalg.norm(F.conj().T@S@F-S),L12
rng=np.random.default_rng(2030)
ks=[np.array([.01,0,0]),np.array([.1,.2,.3]),np.array([np.pi]*3),*rng.uniform(-np.pi,np.pi,(100,3))]
err=[shear(k)[:3] for k in ks]
print("max errors in eigenphase, Poisson, energy:",np.max(err,axis=0))
assert np.max(err)<1e-10
n=7
def sample(k):
    if np.max(np.abs(k))==0: return np.zeros((6,6),complex)
    return shear(k)[3]
co=np.fft.fftn(np.array([sample(2*np.pi*np.array(k)/n) for k in product(range(n),repeat=3)]).reshape(n,n,n,6,6),axes=(0,1,2))/n**3
idx=[tuple((i+n//2)%n-n//2 for i in k) for k in product(range(n),repeat=3) if np.max(abs(co[k]))>1e-10]
print("L12 Laurent displacements",idx)
assert max(sum(map(abs,k)) for k in idx)==2
