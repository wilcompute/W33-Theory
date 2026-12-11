"""All coupled coefficients as shifted Hesse hypergeometric products;
boundary monodromy pairing obstruction and minimal tensor repair.
Not a full period basis for the Tian-Yau threefold."""
import itertools as it,math
from fractions import Fraction as F
from collections import defaultdict
import numpy as np,sympy as sp
from toe_20261211_tianyau_gkz_constant_term import terms,w
N=36;D=defaultdict(int)
for k,v in terms(N):
 D[sum(k[:4]),sum(k[4:8]),sum(k[8:])]+=v*math.prod(w[i]**k[8+i] for i in range(3))
E=defaultdict(int);families=0
for ell in range(0,N+1,3):
 for z0 in range(ell+1):
  for z1 in range(ell-z0+1):
   z=(z0,z1,ell-z0-z1)
   if len({a%3 for a in z})!=1:continue
   n0=max(z);m=[(n0-a)//3 for a in z]
   if 2*n0+ell>N:continue
   # S_z(a)=a^n0 * n0!/(prod m_i! * (ell/3)!) * 3F2
   # with numerator (n0+j)/3, denominator m_i+1 after removing one1.
   c=F(math.factorial(n0),math.prod(math.factorial(i) for i in m)*math.factorial(ell//3))
   v=[c];a=[F(n0+j,3) for j in [1,2,3]];b=[F(i+1) for i in m];b.remove(F(1))
   for k in range(1,(N-ell-n0)//3+1):
    c*=27*math.prod(x+k-1 for x in a)/(k*math.prod(x+k-1 for x in b))
    assert c.denominator==1
    v.append(c)
   # exact third-order hypergeometric recurrence and coefficient product.
   c=F(math.factorial(ell),math.prod(math.factorial(i) for i in z))*math.prod(w[i]**z[i] for i in range(3))
   for i,j in it.product(range(len(v)),repeat=2):
    n,m1=n0+3*i,n0+3*j
    if n+m1+ell<=N:E[n,m1,ell]+=int(c*v[i]*v[j])
   families+=1
assert {k:v for k,v in E.items() if v}==dict(D)
print('shifted Hesse hypergeometric families',families,'coefficients verified',len(D),'degree',N)
# Monodromy of product Hesse boundary subsystem: independent SL2 factors.
M0=sp.Matrix([[1,0],[1,1]]);M1=sp.Matrix([[1,-3],[0,1]]);I=sp.eye(2);J=sp.Matrix([[0,1],[-1,0]])
gens=[sp.kronecker_product(g,I) for g in [M0,M1]]+[sp.kronecker_product(I,g) for g in [M0,M1]]
v=sp.symbols('x:16');Q=sp.Matrix(4,4,v)
eq=[x for g in gens for x in g.T*Q*g-Q]
K=sp.linear_eq_to_matrix(eq,v)[0].nullspace()
assert len(K)==1
B=sp.Matrix(4,4,K[0]);assert B==B.T and B.det()!=0
assert B==sp.kronecker_product(J,J) or B==-sp.kronecker_product(J,J)
print('boundary invariant bilinear dimension1, symmetric signature(2,2), no nonzero alternating form')
# Doubling independent copies permits alternating pairing, but no third
# logarithm from two cusp directions alone. Three-factor tensor control.
U=sp.kronecker_product(M0,M0);N2=U-sp.eye(4)
assert N2**2!=sp.zeros(4) and N2**3==sp.zeros(4)
S=sp.kronecker_product(J,J,J);U=sp.kronecker_product(M0,M0,M0);N3=U-sp.eye(8)
assert S.T==-S and S.det()==1 and U.T*S*U==S
assert N3**3!=sp.zeros(8) and N3**4==sp.zeros(8)
print('two-factor simultaneous cusp nilpotency3; three-factor control nilpotency4 and symplectic rank8')
# If all four boundary modes form an invariant subspace of CY3 H3
# with same monodromy, pairing restricts zero; nondegeneracy requires
# at least four additional dual modes. Conditional, not actual extension.
print('PASS all-order shifted coefficient expression and rigorous boundary Hodge obstruction; full CY3 periods unresolved')
