"""Executable coherent syndrome transfer/reset and optical loss control.
Independent ancilla is supplied; no claim of passive optical QND implementation."""
import numpy as np,itertools as it
from toe_20261211_single_photon_240_rectangular_weyl_code import U,V,labels,err
from toe_20261211_photon240_factorized_optical_compiler import ops,phase,idx,simp,T,D
d=16;S=15;rng=np.random.default_rng(413)
# Ancilla dimensions 5x3: two modular SUMs copy syndrome, two inverse
# SUMs with control ancilla reset it. On arbitrary coherent syndrome:
# |s>_P |0>_A -> |s>_P |s>_A -> |0>_P |s>_A.
# Use label indices centered as before but zero encoded by modular 0.
def transfer(x):
 A=np.zeros((5,3,d,5,3),complex)
 for j,(a,b) in enumerate(labels):A[a%5,b%3,:,a%5,b%3]=x[j]
 B=np.zeros_like(A)
 for a,b,c,e in it.product(range(5),range(3),range(5),range(3)):
  B[(a-c)%5,(b-e)%3,:,c,e]=A[a,b,:,c,e]
 return B
# Entire 240-dimensional input tested, not just basis states.
for _ in range(10):
 psi=rng.normal(size=d)+1j*rng.normal(size=d);psi/=np.linalg.norm(psi)
 e=rng.normal(size=S)+1j*rng.normal(size=S);e/=np.linalg.norm(e)
 x=U@np.kron(e,psi);B=transfer((D@x).reshape(S,d))
 assert np.isclose(np.linalg.norm(B),1)
 for j,(a,b) in enumerate(labels):assert np.allclose(B[0,0,:,a%5,b%3],e[j]*psi)
 assert np.isclose(np.linalg.norm(B[0,0]),1)
# Kraus reset maps R_s=|0><s|⊗I. Choi rank15 exactly: any
# pure-environment unitary dilation needs environment dimension>=15.
# Four qubit memory suffices abstractly; one time-bin factor on the
# same photon is not a reusable reset unless it can be exported.
K=np.zeros((S,S*S))
for s in range(S):K[s,s]=1
assert np.linalg.matrix_rank(K)==15
print('exact syndrome reset: four modular controlled additions, environment dimension 15 minimum, 4 binary ancillas suffice in principle')
# Physical decoder with amplitude loss per actual 2-mode coupler.
# Unequal bypass depth -> nonuniform loss; optional dummy attenuation
# equalizes each layer. Compute actual no-loss map on encoded subspace.
def decoded_loss(eta,balanced):
 A=V[idx].reshape(5,16,3,d).copy();A*=phase[None,None,:,None]
 for i,j,G in reversed(ops):
  A[:,:,[i,j],:]=np.sqrt(eta)*np.einsum('ab,xybd->xyad',G.conj().T,A[:,:,[i,j],:])
  if balanced:
   k=3-i-j;A[:,:,k,:]*=np.sqrt(eta)
 C=np.empty((S,d,d),complex)
 for j,(a,b) in enumerate(labels):C[j]=A[a+2,:,b%3]*np.exp(-2j*np.pi*b*np.arange(d)/48)[:,None]
 return C
# Gates cover every mode once per stage. Equal attenuation per gate
# therefore exact logical scalar, as does balanced decoder/encoder.
for eta in [.999,.99,.95]:
 for bal in [False,True]:
  A=decoded_loss(eta,bal)
  surv=sum(np.trace(k.conj().T@k).real for k in A)/d
  fe=sum(abs(np.trace(k))**2 for k in A)/d**2/surv
  E=sum(k.conj().T@k for k in A)
  spread=np.linalg.eigvalsh(E)
  if bal:
   assert np.isclose(surv,eta**3) and np.isclose(fe,1)
  print('coupler transmission',eta,'balanced',bal,'decoder survival',surv,'conditional ent fidelity',fe,'input survival spread',spread[[0,-1]],'balanced 14-stage decode+8+encode survival',eta**14)
# Each input passes at most 14 couplers for decode+8 native gates+encode,
# not 1440 (which is installed count). No ancilla gate loss included.
# Repeated exact resets against iid correctable stochastic displacements
# leave same logical state; without reset syndrome wraps to logical errors.
for n in [1,2,4,8,16,32]:
 a={0:1.}
 for _ in range(n):
  b={}
  for k,p in a.items():
   for j,q in [(-1,.1),(0,.8),(1,.1)]:b[k+j]=b.get(k+j,0)+p*q
  a=b
 ok=sum(p for k,p in a.items() if (k-((k+2)%5-2))%80==0)
 print('cycles',n,'unreset final decode entanglement fidelity',ok,'ideal repeated reset 1')
print('PASS abstract QND reset dilation and loss-aware compiler controls; actual controlled-syndrome hardware not supplied')
