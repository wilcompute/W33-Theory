"""Native E8 Cartan from the commuting positive-spin Pauli lifts.
The 128 spin sector is 8 neutral Cartan modes + one partner per
120 native partition generators. Verifies root Gram in this Cartan.
Requires the chosen Clifford half-spin extension; no physical selection."""
import numpy as np,itertools as it
from collections import Counter
from toe_20261211_native_pauli_halfspin_restriction import lifts,chi
from toe_20261211_w33_native_e8_halfspin_jacobi import R
from toe_20261211_w33_partition_so16_algebra import U,M
from toe_20261211_native_w33_e8_orthogonality import N
idx=np.flatnonzero(chi[1]==1);L=np.array([a[np.ix_(idx,idx)] for a in lifts],dtype=np.int32)
I=np.eye(128,dtype=np.int32)
def projector(v):
 P=I.copy()
 for i,b in enumerate(v):P=P@(I+(-1)**int(b)*L[i])
 assert np.array_equal(P@P,256*P)
 return P
H=projector(np.zeros(8,int));assert np.trace(H)==8*256
# Pair character labels using symplectic dual, since conjugation on
# T_u by each Pauli generator is (-1)^<generator,u>.
S=[];roots=[];Ps=[];numerators=[];denoms=[]
for i,u in enumerate(U):
 v=np.r_[u[4:],u[:4]];P=projector(v)
 assert np.trace(P)==256
 j=np.argmax(P.diagonal());s=P[:,j].astype(float)/np.sqrt(256*P[j,j])
 assert np.isclose(s@s,1)
 # rho(T_i)=R_i/2; norm(T_i)=sqrt8.
 alpha=R[i].astype(float)@s/np.sqrt(32)
 assert np.allclose(H@alpha,256*alpha)
 assert np.isclose(alpha@alpha,2)
 S.append(s);roots.append(alpha);Ps.append(P)
 numerators.append(R[i].astype(np.int64)@P[:,j].astype(np.int64));denoms.append(32*256*int(P[j,j]))
S=np.array(S);A=np.array(roots);assert np.allclose(S@S.T,np.eye(120))
assert np.allclose(S.T@S+H/256,I)
D=A@A.T;assert np.allclose(D,np.rint(D)) and np.array_equal(np.rint(D).astype(int)==0,N.astype(bool))
assert np.linalg.matrix_rank(A)==8
G0=np.rint(D).astype(int);V=np.array(numerators,dtype=np.int64);V=V@V.T
for i,j in it.product(range(120),repeat=2):
 assert int(V[i,j])**2==int(G0[i,j])**2*denoms[i]*denoms[j]
 assert np.sign(V[i,j])==np.sign(G0[i,j])
# Check each bracket of two invariant spinors vanishes, since all T_i
# lie in nonzero grades. Use exact H numerator.
for r in R:assert not np.any(H@r.astype(np.int32)@H)
# Centralizer of H has no root-plane directions: alpha !=0.
# Check root reflection closure using exact integral Gram labels.
roots=np.vstack([A,-A]);G=np.rint(roots@roots.T).astype(int)
assert np.allclose(roots@roots.T,G)
lookup={tuple(row):i for i,row in enumerate(G)};assert len(lookup)==240
for i,j in it.product(range(240),repeat=2):
 assert tuple(G[j]-G[i,j]*G[i]) in lookup
print('native Cartan dimension8, 120 two-dimensional real root planes, complete 240 root reflection closure')
print('root norm²2, row Gram distribution',Counter(G[0]),'orthogonality mismatches',np.count_nonzero((G0==0)!=N))
# Show all root planes are rotation pairs under any Cartan h:
# [h,T_i/sqrt8]=-rho(T_i)h/sqrt8 = <alpha_i,h> s_i;
# [h,s_i]=-<alpha_i,h>T_i/sqrt8.
for i in range(120):
 r=R[i].astype(float)/np.sqrt(32)
 assert np.allclose(r@(H/256),-np.outer(S[i],A[i]))
print('PASS Cartan and root system recovered internally from native spin grading; not a derivation of physical fermions')
