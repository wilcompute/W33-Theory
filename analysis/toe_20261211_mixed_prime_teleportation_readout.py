"""Mixed-prime teleportation, exact Pauli-correction acceptance and
concatenated classical Bell-readout protection. Resource verification
and circuit-level correlated faults remain open."""
import numpy as np,itertools as it
from collections import Counter
d=6;om=np.exp(2j*np.pi/3)
X2=np.array([[0,1],[1,0]]);Z2=np.diag([1,-1]);X3=np.roll(np.eye(3),1,axis=0);Z3=np.diag(om**np.arange(3))
U=np.zeros((d,d),complex)
for a,b in it.product(range(2),range(3)):U[3*a+(b+a)%3,3*a+b]=1
P={}
for a,b,c,e in it.product(range(2),range(2),range(3),range(3)):
 P[a,b,c,e]=np.kron(np.linalg.matrix_power(X2,a)@np.linalg.matrix_power(Z2,b),np.linalg.matrix_power(X3,c)@np.linalg.matrix_power(Z3,e))
accept={}
for key,p in P.items():
 q=U@p@U.conj().T
 hits=[k for k,v in P.items() if abs(np.trace(v.conj().T@q))>d-1e-8]
 if hits:accept[key]=hits[0]
assert len(accept)==6 and all(k[0]==k[3]==0 for k in accept)
print('Pauli-only correction branches',len(accept),'of36, success',len(accept)/36)
# Standard teleportation resource (I x U)|Phi>. Explicit Bell bra on
# input and first resource system, state independent branch probability.
rng=np.random.default_rng(12881)
for _ in range(5):
 psi=rng.normal(size=d)+1j*rng.normal(size=d);psi/=np.linalg.norm(psi)
 resource=U.T/np.sqrt(d);state=np.einsum('i,jk->ijk',psi,resource)
 for k,p in P.items():
  bell=p.T/np.sqrt(d);out=np.einsum('ij,ijk->k',bell.conj(),state)
  assert np.isclose(np.vdot(out,out),1/d**2)
  # bell convention (I x P)|Phi>, output U P* psi.
  q=U@p.conj()@U.conj().T;assert np.allclose(q.conj().T@out,U@psi/d)
  if k in accept:
   v=P[accept[k]];q=U@p@U.conj().T
   assert np.isclose(abs(np.trace(v.conj().T@q)),d)
# Binary Steane classical [7,4,3] readout.
H=np.array([[j>>i&1 for j in range(1,8)] for i in range(3)])
B=np.array([v for v in it.product(range(2),repeat=7) if not np.any(H@v%2)])
assert len(B)==16
for b in B:
 for i in range(7):
  v=b.copy();v[i]^=1;s=H@v%2;j=sum(int(x)<<k for k,x in enumerate(s))-1;v[j]^=1;assert np.array_equal(v,b)
# Concatenated ternary polynomial code: outer logical j, outer a;
# each of 3 inner logical coordinates t_i encoded by local b_i.
C=[];lab=[]
for j,a,b0,b1,b2 in it.product(range(3),repeat=5):
 t=[a,(a+j)%3,(a+2*j)%3];v=[(b+r*u)%3 for b,u in zip([b0,b1,b2],t) for r in range(3)]
 C.append(v);lab.append(j)
C=np.array(C);lab=np.array(lab);dist=np.sum(C[:,None]!=C[None,:],axis=2)
# Classical within same logical label min2, across labels min4.
assert np.min(dist[lab[:,None]!=lab[None,:]])==4
for i,v in enumerate(C):
 for j in range(9):
  for a in [1,2]:
   w=v.copy();w[j]=(w[j]+a)%3;d=np.sum(C!=w,axis=1);assert np.all(lab[d==min(d)]==lab[i])
print('all',len(C)*18,'single-symbol ternary readout faults corrected; logical label distance4')
# Postselection is destructive to unknown data when branch rejected:
# no repeat-until-success assertion. A known input/resource preparation
# can be repeated, but for unknown input use full logical correction
# or teleportation into a recovery-capable resource.
print('PASS encoded readout control and exact injection branches; not a complete FT non-Clifford protocol')
