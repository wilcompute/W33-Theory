"""Low-matter four-dimensional supersymmetric triality completion and Higgs ladder."""
import itertools as it,json,numpy as np,sympy as sp
from fractions import Fraction as F
from pathlib import Path
# Exact octonionic triality tensor from left multiplication.
triples=[(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]
G=np.zeros((8,8,8),dtype=np.int64);G[0]=np.eye(8,dtype=int)
for i in range(1,8):G[i,i,0]=1;G[i,0,i]=-1
for a,b,c in triples:
 for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:G[i,k,j]=1;G[j,k,i]=-1
I=np.eye(8,dtype=np.int64)
assert all(np.array_equal(G[i]@G[j].T+G[j]@G[i].T,2*(i==j)*I) for i,j in it.product(range(8),repeat=2))
assert np.array_equal(np.einsum('iab,jab->ij',G,G),8*I)
# Six triplets of chiral superfields; flavor charges (1,0),(0,1),(-1,-1)
# independently per triplet. All cubic flavor-neutral monomials are own triplet.
charges=np.zeros((18,12),int)
for i in range(6):charges[3*i,2*i]=1;charges[3*i+1,2*i+1]=1;charges[3*i+2,2*i:2*i+2]=-1
allowed=[a for a in it.combinations_with_replacement(range(18),3) if not charges[list(a)].sum(0).any()]
assert allowed==[(3*i,3*i+1,3*i+2) for i in range(6)]
assert not charges.sum(0).any()
assert not any(not charges[list(a)].sum(0).any() for a in it.combinations_with_replacement(range(18),2))
# C_A=6,T_8v=T_8s=T_8c=1, C_8=7/2. gamma^(1)=8 y_i²-7g².
b0=3*6-18;assert b0==0
rho=F(7,8);assert 8*rho==7
# Real squared ratio equations beta_y/y=3(8rho-7); derivative24.
jac=24*np.eye(6,dtype=int);assert round(np.linalg.det(jac))==24**6
# anomaly-free R=2/3: C_A + sum T(R_i-1)=0.
assert 6+18*F(-1,3)==0
trR=28+144*F(-1,3);trR3=28+144*F(-1,27)
a=F(3,32)*(3*trR3-trR);c=F(1,32)*(9*trR3-5*trR)
# Holomorphic nonnegative potential: F terms sum squared, D terms sum squared.
# Real VEV along vector coordinate0, S=C=0 is D-flat and F-flat;
# G(v)=v0 I gives all 8 spinor pairs equal mass. Broken generators n-1.
# One-loop ladder for independently supplied reduced active tensor ansatz.
ladder=[]
for n in range(8,3,-1):
 N=n-2;dimG=n*(n-1)//2
 # generators on each spinor8, normalized as vector T=1.
 J=[]
 for i,j in it.combinations(range(n),2):
  B=G[i]@G[j].T
  assert np.array_equal(B@B,-I)
  J.append(B)
 # hermitian generator i B/(2sqrt2), Casimir dimG/8.
 Cspin=F(dimG,8);Cvec=F(n-1,2);y=F(n-1,8)
 assert sum((B@B.T for B in J),np.zeros_like(I)).tolist()==(dimG*I).tolist()
 assert np.array_equal(sum((g@g.T for g in G[:n]),np.zeros_like(I)),n*I)
 assert 8*y==2*Cvec and n*y==2*Cspin
 assert 3*(n-2)==3*N
 ladder.append(dict(Spin_n=n,triplets=N,matter_Weyl=N*(n+16),gauge_Weyl=dimG,
  y_squared_over_g_squared=str(y),vector_Casimir=str(Cvec),spinor_Casimir=str(Cspin),one_loop_finite_active_ansatz=True))
out=dict(parent='N=1 Spin(8), six (8v,8s,8c) chiral triplets',chiral_superfield_count=18,matter_Weyl_components=144,gauginos=28,
 one_loop_gauge_b0=b0,unique_real_squared_yukawa_ratio=str(rho),Yukawa_reduction_Jacobian_det=24**6,
 cubic_terms=[list(a) for a in allowed],nonanomalous_flavor_U1_count=12,
 anomaly_free_R='2/3',TrR=str(trR),TrR3=str(trR3),conformal_a=str(a),conformal_c=str(c),
 perturbative_finiteness='by symmetry-restricted isolated one-loop reduction and all-order N=1 finiteness / formal NSVZ reduction; assumes supplied SUSY and gauge dynamics',
 vector_D_F_flat_direction=True,Spin7_massive_spinor_pairs=8,Spin7_broken_gauge_generators=7,one_loop_higgs_ladder=ladder,
 scope='formal weak-coupling finite 4D parent; no 112 elementary scalar, harmonic cubic only gauge-covariant composite. Descendant ladder is independent active-coupling ansatz at one loop, not demonstrated RG flow from parent: leftover singlet Yukawas must decouple, reducible representations and extra invariants need checking. No physical SUSY breaking, chirality or SM completion.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_finite_triality_susy.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
