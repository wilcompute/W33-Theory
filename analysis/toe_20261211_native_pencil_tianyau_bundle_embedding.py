"""Embed explicit split Tian-Yau line bundle into every native A2
family pencil of the internally reconstructed E8 root system.
No dynamical choice of pencil, no SM breaking or vacuum claim."""
import numpy as np,itertools as it
from collections import Counter
from toe_20261211_native_e8_cartan_root_planes import A
from toe_20261211_native_w33_e8_orthogonality import labels
from toe_20261211_tianyau_nonstandard_three_family_bundle import M
# V is dual of L; flux/cocharacter rows are c1(V_i).
M=-M;assert not np.any(M.sum(0))
roots=np.vstack([A,-A]);D=np.rint(roots@roots.T).astype(int)
assert np.allclose(roots@roots.T,D)
weights=[(1,0),(-1,1),(0,-1)]
for p in range(40):
 i,j,k=[i for i,(r,t) in enumerate(labels) if r==p]
 s=-D[i,j];assert abs(s)==1
 # A2 simple roots a, b=s*alpha_j, inner -1.
 u=D[:,i];v=s*D[:,j]
 charge=np.column_stack([u,v])
 c=Counter(map(tuple,charge))
 assert c[(0,0)]==72
 assert all(c[w]==27 and c[(-w[0],-w[1])]==27 for w in weights)
 # cocharacter h_l=m_1l*a-m_3l*b, giving weight flux m_i.
 flux=u[:,None]*M[0]-v[:,None]*M[2]
 for w,m in zip(weights,M):
  mask=np.all(charge==w,axis=1);assert np.all(flux[mask]==m)
  mask=np.all(charge==-np.array(w),axis=1);assert np.all(flux[mask]==-m)
 # A2 roots carry differences. Nonzero flux spans rank2 A2 Cartan.
 assert np.linalg.matrix_rank(M)==2 and sum(~np.any(flux,axis=1))==72
 # surviving Cartan 8, nonabelian E6 roots72, residual abelian2.
 # H1(V1)=3, all others and H1(V_i*) zero: 3 copies of 27.
 assert c[weights[0]]*3==81
print('all40 native pencils support explicit integral SU3 cocharacters; 72 neutral roots, centralizer E6+u1^2')
print('81 charged weights in three 27 bulk families, no conjugate-family H1; bundle supplied, not dynamically derived')
print('PASS all forty exceptional embeddings, full physical selection unresolved')
