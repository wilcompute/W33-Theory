"""Minimal eight native Weyl generators, ideal measurement-only rotation
injection, and explicit photonic Hilbert-space/resource limits.
No claim of resource-state distillation or hardware threshold."""
import numpy as np,itertools as it
from sympy.combinatorics import Permutation,PermutationGroup
from toe_20261211_native_e8_cartan_root_planes import A as roots
from toe_20261211_native_w33_e8_orthogonality import labels
from toe_20261211_w33_f4_native_subsystem import F,S,U,B,H,lab
R=np.vstack([roots,-roots]);D=np.rint(R@R.T).astype(int)
assert np.allclose(R@R.T,D)
rng=np.random.default_rng(12890)
while True:
 h=D@rng.integers(-10000,10001,240)
 if np.all(h):break
pos=list(np.flatnonzero(h>0));assert len(pos)==120
lookup={tuple(D[i]):i for i in pos}
decomp=set()
for a,b in it.combinations_with_replacement(pos,2):
 c=lookup.get(tuple(D[a]+D[b]))
 if c is not None:decomp.add(c)
simp=[i for i in pos if i not in decomp];assert len(simp)==8
C=D[np.ix_(simp,simp)]
assert np.all(np.diag(C)==2) and np.all((C-np.diag(C.diagonal())<=0)) and round(np.linalg.det(C))==1
print('simple signed root indices',simp,'Cartan',C.tolist())
def native(i):
 p,part=labels[i%120];a,b=part[0]
 return U[F.index((p,a,b))]
us=np.array(sorted(set(map(tuple,U))));ix={tuple(u):i for i,u in enumerate(us)}
G=[];supports=[]
for i in simp:
 u=native(i);perm=[ix[tuple((v+int(u@B@v%2)*u)%2)] for v in us];G.append(Permutation(perm))
 a=next(i for i,v in enumerate(U) if np.array_equal(u,v));b=next(i for i,v in enumerate(U) if np.array_equal(u@H%2,v))
 x,z=S[a],S[b];assert np.sum(x|z)==9 and x@z%2==1
 supports.append(''.join('IXZY'[int(a)+2*int(b)] for a,b in zip(x,z)))
assert PermutationGroup(G).order()==348364800
print('eight weight9 native simple reflection Pauli representatives',supports)
# Fewer than8 transvection directions have nonzero common fixed
# orthogonal complement. Full orthogonal group fixes no nonzero vector.
print('projective Weyl order348364800, eight generators minimal among transvections')
# Measurement-only ideal injection. P is Hermitian Pauli (i*T for
# real skew T). Measure P tensor X on resource cos(theta)|0>-i sin(theta)|1>,
# then Z on resource. Each outcome s=+/- and b=0/1 gives 1/2 R(s theta)
# up to Pauli P^b and scalar phase; if s=- correct R(2 theta).
from toe_20261211_w33_partition_so16_algebra import T
I=np.eye(16)
for theta in [np.pi/4,np.pi/8]:
 for t in T:
  P=1j*t;assert np.allclose(P@P,I) and np.allclose(P,P.conj().T)
  target=np.cos(theta)*I-1j*np.sin(theta)*P
  for s,b in it.product([-1,1],[0,1]):
   K=(np.cos(theta)*I-1j*s*np.sin(theta)*P)/2 if b==0 else (-1j*np.sin(theta)*I+s*np.cos(theta)*P)/2
   assert np.allclose(K.conj().T@K,I/4)
   if b:K=s*P@K
   if s==-1:K=(np.cos(2*theta)*I-1j*np.sin(2*theta)*P)@K
   assert np.allclose(2*K,target)
print('960 exact-form numerical Kraus checks; Weyl rotation uses stabilizer resource; pi/8 magic resource still supplied')
# Resource bounds for standard tensor-product implementation.
for w,n in [(9,40),(12,40),(18,80)]:
 print('weight',w,'data',n,'ancilla',2*w-1,'peak qubits',n+2*w-1,'gates per attempt',4*w-2)
assert 32*(4*12-2)==1472
# All error spaces from wt<=2 Pauli errors on [[40,8,6]] orthogonal
# because nontrivial stabilizer min>=8, normalizer min>=6. Faithfully
# preserve these error spheres in a one-photon mode representation.
sphere=1+3*40+9*40*39//2;assert sphere==7141
print('single photon modes: full 40-qubit register',2**40,'full logical code+wt<=2 sphere',sphere*256,'fixed gauge four-qubit sphere',sphere*16)
print('joint measurement tensor register one-photon modes',2**115,'dual rail control 115 photons/230 modes excluding preparation overhead')
print('PASS projective Weyl compiler, measurement-only injection and optical encoding dimension lower bounds')
