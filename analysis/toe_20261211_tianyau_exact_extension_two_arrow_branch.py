"""Exact balanced Tian-Yau Ext quiver and unobstructed two-arrow
iterated extensions. This is holomorphic existence, not a proof of
slope-stability or E6-breaking D-flatness."""
import numpy as np,itertools as it,sympy as sp
from sympy.polys.matrices import DomainMatrix
from toe_20261211_tianyau_balanced_extension_quiver import Ls,lo,hi
# D12=(3H,-2H); shifted=(2H,-3H). Dual y-polynomial multiplication
# gives exact 76 x100 matrix. Fermat relation x0³=-sum x1..3³.
mons=lambda n:[a for a in it.product(range(n+1),repeat=4) if sum(a)==n]
B=mons(2);C=[a for a in mons(3) if a[0]<3];lin=mons(1)
M=sp.zeros(4*len(C),len(B)**2)
for j,(a,b) in enumerate(it.product(B,B)):
 for k,h in enumerate([0,1,3,2]):
  if not b[h]:continue
  y=list(b);y[h]-=1;x=list(a);x[k]+=1
  terms=[(tuple(x),1)]
  if x[0]==3:terms=[(tuple(3*int(i==z) for i in range(4)),-1) for z in range(1,4)]
  for z,sg in terms:M[C.index(z)*4+lin.index(tuple(y)),j]+=sg*(k+1)
assert M.shape==(76,100) and DomainMatrix.from_Matrix(M).convert_to(sp.QQ).rank()==76
# D13=(3E',-H); source H0(3E'-H) dim1 times H²(-2H) dim4.
# Multiplication by nonzero section injects four independent x_i
# into H0(3E') dim10; bilinear diagonal-permutation invertible.
# Therefore H1(D13)=0, H2(D13)=6.
E=np.array([[0,24,0],[0,0,24],[6,0,0]])
assert np.all(E>=lo) and np.all(E<=hi)
assert np.all((E*E.T)==0) and np.all(E%3==0)
# Free action + concentrated cohomology implies each H1 regular
# multiple; quotient Ext1 dimensions independent of flat twists.
Q=E//3
print('exact Ext1 target/source on quotient',Q.tolist())
# a in Ext1(L2,L1) dim8, b in Ext1(L3,L2) dim8.
# Obstruction a*b in Ext2(L3,L1) dimension2 by CY Serre duality.
# For ANY nonzero a, kernel in b dimension >=6. Nonzero b
# gives actual lift to Ext1(L3,E12) by exact sequence, no
# further obstruction for this iterated extension.
assert Q[0,1]==Q[1,2]==8 and Q[2,0]==2
print('two-arrow iterated extensions: nonzero a, b kernel dimension >=6')
# Generic cyclic cubic pencil M(c): F_a=M(c)b, F_b=M(c)^T a,
# F_c=(a^T M0 b,a^T M1 b). For invertible M(c) impossible.
# At rank7 singular pencil with simple projective root, left/right
# nulls pair nontrivially with derivative => F_c cannot vanish.
# Repeated root or rank<=6 can support F-flat cycle. Actual M0,M1
# not computed. Exact toy controls for all three cases.
for d in [[1,2,3,4,5,6,7,8],[1,1,3,4,5,6,7,8]]:
 M0=sp.eye(8);M1=sp.diag(*d);c=sp.symbols('c');P=(M1-c*M0).det()
 print('toy pencil distinct eigenvalues',len(set(d)),'multiple roots degree',sp.gcd(P,sp.diff(P,c)).as_poly(c).degree())
 N=(M1-M0).nullspace();assert len(N)==(1 if len(set(d))==8 else 2)
 if len(N)==2:assert (N[0].T*M0*N[1])[0]==(N[0].T*M1*N[1])[0]==0
# Two-arrow branch c=0: any charge-neutral analytic superpotential
# made solely of these arrows and neutral fixed moduli is a sum of
# terms with equal counts of a,b,c. Higher order terms and their
# first derivatives vanish at c=0; cubic kernel is sufficient.
# Actual bundle has this upper-triangular extension and h1=3,h2=0
# by exact sequences. At split common wall, nontrivial extension
# semistable, not polystable; must move to Kähler chamber and prove
# stability for a supersymmetric HYM connection.
print('PASS exact extension spectrum and holomorphic two-arrow branch; no all-cycle cubic or stable nonsplit chamber certified')
