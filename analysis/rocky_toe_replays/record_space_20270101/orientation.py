"""Sector orientation, tomography controls, local Pauli decomposition and reversal."""
import numpy as np,json
from reconstruct import exchange
from cone import coin,X
from pathlib import Path
I=np.eye(4,dtype=complex)
C=[coin(p) for p in np.eye(3)]
D=[np.diag(row) for row in X.T]
R=[C[i]@D[i] for i in range(3)]
for i in range(3):
    for j in range(3):
        assert np.allclose(R[i]@C[j],C[j]@R[i])
        assert np.allclose(R[i]@R[j]+R[j]@R[i],2*(i==j)*I)
        assert np.allclose(C[i]@C[j]+C[j]@C[i],2*(i==j)*I)
assert np.allclose(R[0]@R[1]@R[2],1j*I) or np.allclose(R[0]@R[1]@R[2],-1j*I)
rng=np.random.default_rng(33)
n=np.sqrt([.1,.35,.55])
Q=sum(a*b for a,b in zip(n,C))
def vel(U):
    V=np.linalg.eigh(U)[1][:,2:]
    A=[V.conj().T@d@V for d in D]
    return float(np.trace(A[0]@A[1]@A[2]).imag/2)
assert abs(vel(Q)+vel(-Q))<1.e-12 and np.isclose(abs(vel(Q)),np.prod(n))
# Reversible sign record with a blank qubit. Measuring a sector requires phase sensitivity.
P=(I+Q)/2
Z=np.diag([1,-1])
flip=np.array([[0,1],[1,0]])
rec=np.kron(P,np.eye(2))+np.kron(I-P,flip)
assert np.allclose(rec@rec,np.eye(8))
psi=np.kron(I[:,0],[1,0])
r=(rec@psi).reshape(4,2)
assert np.allclose(abs(r.conj().T@r),np.eye(2)/2)
# Label-only propagation at all sites fails to distinguish signs.
v=np.zeros((97,4),complex)
v[48,0]=1
u=v.copy()
for k in range(30):
    coins=np.array([coin(x) for x in rng.dirichlet(np.ones(3),size=97)])
    def walk(a,Y):
        b=np.einsum('xij,xj->xi',Y,a)
        return np.column_stack([np.roll(b[:,j],X[j,0]) for j in range(4)])
    v=walk(v,coins)
    u=walk(u,coins.conj())
    assert np.allclose(u,(-1)**(k+1)*v)
# Compare sector-conditioned three-label phase to its conjugate
z=P[0,1]*P[1,2]*P[2,0]
assert abs(z.imag)>1.e-5
print('velocity handedness',vel(Q),vel(-Q),'loop',z)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(sectors=[vel(Q),vel(-Q)],phase=str(z),blank=[.5,.5],reverse_error=float(np.linalg.norm(rec@rec@psi-psi))),indent=1)+'\n')
