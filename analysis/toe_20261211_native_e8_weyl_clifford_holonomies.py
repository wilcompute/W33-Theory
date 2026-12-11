"""Weyl reflections as native four-rebit Clifford rotations, and
all forty E6 x A2 holonomies from the reconstructed Cartan."""
import numpy as np,itertools as it
from scipy.linalg import expm
from sympy.combinatorics import Permutation,PermutationGroup
from toe_20261211_native_e8_cartan_root_planes import A,H,S
from toe_20261211_w33_native_e8_halfspin_jacobi import R
from toe_20261211_w33_partition_so16_algebra import U,M,T
from toe_20261211_native_w33_e8_orthogonality import labels
G=np.rint(A@A.T).astype(int);ix={tuple(u):i for i,u in enumerate(U)}
perms=[]
for i in range(120):
 p=[ix[tuple((u+M[i,j]*U[i])%2)] for j,u in enumerate(U)]
 perms.append(Permutation(p))
 # vector Clifford conjugation exp(pi T_i/4)=(I+T_i)/sqrt2
 C=(np.eye(16)+T[i])/np.sqrt(2)
 for j,k in enumerate(p):
  v=C@T[j]@C.T;assert np.allclose(v,T[k]) or np.allclose(v,-T[k])
 # Spin lift exp(pi rho(T_i)/4) acts on neutral Cartan by reflection.
 O=expm(np.pi*R[i].astype(float)/8)
 assert np.allclose(O@(H/256),H/256-np.outer(A[i],A[i]),atol=1e-10)
 B=A@O.T;assert np.allclose(B,A-G[:,i,None]*A[i])
 assert np.allclose(abs(B@A.T)[np.arange(120),p],2)
W=PermutationGroup(perms);assert W.order()==348364800
print('120 native Clifford reflections; projective Weyl group order',W.order())
# Native point pencils give three root lines forming A2. Choose a,b with
# dot=-1, h=(a-b)/3. On A2 roots h pairing integer; on orthogonal E6
# roots zero; on other roots noninteger. This is an order3 holonomy.
for p in range(40):
 inds=[i for i,(r,t) in enumerate(labels) if r==p];assert len(inds)==3
 i,j,k=inds;s=-G[i,j];assert abs(s)==1
 assert np.isclose(abs((A[i]+s*A[j])@A[k]),2)
 charge=G[:,i]-s*G[:,j] # three times root frequency
 fixed=(charge%3==0);orth=(G[:,i]==0)&(G[:,j]==0)
 assert sum(fixed)==39 and sum(orth)==36
 assert set(np.flatnonzero(fixed&~orth))==set(inds)
 print('pencil',p,'E6 root lines',sum(orth),'A2 root lines',sum(fixed&~orth),'mixed lines',sum(~fixed)) if p in [0,39] else None
print('PASS all forty native E6xA2 holonomies in internally recovered Cartan, and Weyl reflections as logical Clifford rotations')
