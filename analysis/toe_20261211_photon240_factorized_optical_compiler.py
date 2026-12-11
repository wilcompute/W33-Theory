"""Factorized 240-mode optical processor with executable two-mode
operations. Ideal unitary and coherent recovery, not actual photon hardware."""
import numpy as np,itertools as it
from toe_20261211_w33_partition_so16_algebra import T
from toe_20261211_single_photon_240_rectangular_weyl_code import V,U,labels,err
from toe_20261211_native_minimal_weyl_measurement_injection import simp
N=240;d=16
# Physical to (a,l,t) routing, then inverse 3-point DFT, phase correction,
# then reorder to (a,b,l). Each is an explicit mode transformation.
idx=[(5*(l+16*t)+a)%N for a in range(-2,3) for l in range(16) for t in range(3)]
assert sorted(idx)==list(range(N))
F=np.exp(-2j*np.pi*np.arange(3)[:,None]*np.arange(3)/3)/np.sqrt(3)
# QR decompose 3-mode DFT by three Givens rotations and output phases.
def decomp(A):
 A=A.copy();ops=[]
 for c in range(len(A)):
  for j in range(len(A)-1,c,-1):
   i=j-1;x,y=A[i,c],A[j,c];n=np.hypot(abs(x),abs(y))
   if abs(y)<1e-14:continue
   G=np.array([[x.conjugate(),y.conjugate()],[-y,x]])/n
   A[[i,j]]=G@A[[i,j]];ops.append((i,j,G))
 assert np.allclose(A,np.diag(np.diag(A)))
 return ops,np.diag(A)
ops,phase=decomp(F);assert len(ops)==3
def tri(v):
 v=v*0+v # preserve input
 for i,j,G in ops:v[[i,j]]=G@v[[i,j]]
 # ops reduce F to diagonal, so reconstruct F on arbitrary v
 # using inverse order, with diagonal first instead.
 return v
def Fourier(v):
 v=phase[:,None]*v
 for i,j,G in reversed(ops):v[[i,j]]=G.conj().T@v[[i,j]]
 return v
assert np.allclose(Fourier(np.eye(3,dtype=complex)),F)
def decode(A):
 B=A[idx].reshape(5,16,3,-1).copy()
 for a,l in it.product(range(5),range(16)):B[a,l]=Fourier(B[a,l])
 C=np.empty((15,16,A.shape[1]),complex)
 for j,(a,b) in enumerate(labels):
  C[j]=B[a+2,:,b%3]*np.exp(-2j*np.pi*b*np.arange(16)/48)[:,None]
 return C.reshape(240,-1)
D=decode(np.eye(240,dtype=complex));assert np.allclose(D,U.conj().T)
# 80 tritters x3 couplers, <=240 diagonal phases +160 correction phases;
# actual F decomposition phases count (nontrivial modulo2pi).
print('decode tritters',80,'two-mode couplers',240,'tritter output/input phase count',80*sum(abs(phase-1)>1e-12),'phase correction',160-10,'permutations',2)
# T indexed by native root lines; each real skew signed permutation
# decomposes into eight disjoint 2x2 rotations.
for k in simp:
 t=T[k%120];pairs=[(i,j) for i in range(d) for j in range(i+1,d) if t[i,j]]
 assert len(pairs)==8 and len(set(sum(([i,j] for i,j in pairs),[])))==16
 for theta in [np.pi/4,np.pi/8]:
  G=np.eye(d)
  for i,j in pairs:G[np.ix_([i,j],[i,j])]=np.cos(theta)*np.eye(2)+np.sin(theta)*t[np.ix_([i,j],[i,j])]
  assert np.allclose(G,np.cos(theta)*np.eye(d)+np.sin(theta)*t)
  A=np.kron(np.eye(15),G)
  assert np.allclose(D.conj().T@A@D,U@A@U.conj().T)
print('eight minimal root generators: each 120 couplers in decoded basis, eight per syndrome; arbitrary pi/8 direct optical rotation same count')
# Decode and recycle syndrome by *coherent* isometry to external
# 15-state register, not destructive mode detection on photon.
# U† alone does not erase syndrome. A passive unitary cannot map 15
# orthogonal copies into one copy. Transfer to environment is required.
# Independent photon loss: erasure flag, no state recovery.
rng=np.random.default_rng(338);psi=rng.normal(size=d)+1j*rng.normal(size=d);psi/=np.linalg.norm(psi)
for a,b in labels:
 v=err(V@psi[:,None],a,b);z=decode(v).reshape(15,16)
 assert np.allclose(z[labels.index((a,b))],psi)
# Bounds for coherent overrotation per physical logical layer:
# ||R(theta+eps)-R(theta)||=2|sin(eps/2)|.
for eps in [.001,.01,.05]:
 A=np.eye(d);B=A.copy()
 for k in simp:
  t=T[k%120];A=(np.cos(np.pi/4)*np.eye(d)+np.sin(np.pi/4)*t)@A
  B=(np.cos(np.pi/4+eps)*np.eye(d)+np.sin(np.pi/4+eps)*t)@B
 assert np.linalg.norm(A-B,2)<=16*np.sin(eps/2)+1e-12
 print('eight-generator coherent angle error',eps,'process fidelity',abs(np.trace(A.T@B)/d)**2)
print('PASS factorized optical unitary; syndrome extraction/reset and photon loss detection require additional hardware')
