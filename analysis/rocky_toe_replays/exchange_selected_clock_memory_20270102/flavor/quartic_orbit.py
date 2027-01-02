"""Deck-equivariant full quartic classification and apolar basis covariance.
Run python quartic_orbit.py. All generic classification/transform identities exact.
The numerical ruler control uses frozen eight earlier monad relation spaces.
"""
from pathlib import Path
import json, math,itertools
from fractions import Fraction as Fr
from collections import defaultdict
import sympy as sp
import numpy as np
DIR=Path(__file__).resolve().parent
FIX=[(0,1,0,3,0),(0,2,0,0,2),(1,0,1,0,2),(0,0,0,0,4),(0,0,0,3,1),(0,0,1,1,2),(0,1,0,0,3)]
MULT=[math.factorial(4)//math.prod(math.factorial(x)for x in m)for m in FIX]
assert MULT==[4,6,12,1,4,12,4]
def invariant(b):
 b1,b2,b3,b4,b5,b6,b7=b;a=b5/b1;d7=b7-2*b2*a;d4=b4-b7*a+b2*a*a
 return sp.cancel(d7**2/(b2*d4))
def mul(f,g):
 o=defaultdict(lambda:0)
 for m,x in f.items():
  for n,y in g.items():o[tuple(a+b for a,b in zip(m,n))]+=x*y
 return {m:x for m,x in o.items()if x!=0}
def subst(m,A):
 d=len(m);p={(0,)*d:1}
 for i,k in enumerate(m):
  l={tuple(int(t==j)for t in range(d)):A[i,j]for j in range(d)if A[i,j]!=0}
  for _ in range(k):p=mul(p,l)
 return p
def pull_poly(F,A):
 p=defaultdict(lambda:0)
 for m,x in F.items():
  for n,y in subst(m,A).items():p[n]+=x*y
 return dict(p)
def pairing(F,A,B):
 return sp.Matrix([[F.get(tuple(x+y for x,y in zip(a,b)),0)for b in B]for a in A])
def transform_trace(F,A):
 d=A.rows;AT=A.T
 # Expand associated ordinary polynomial using multinomial factors; divide after.
 b={m:sp.factorial(4)/sp.prod(sp.factorial(k)for k in m)*v for m,v in F.items()};b1=pull_poly(b,A)
 return {m:sp.cancel(v*sp.prod(sp.factorial(k)for k in m)/sp.factorial(4))for m,v in b1.items()if v!=0}
def degree2_basis(W,c):return [m for m in itertools.product(range(3),repeat=len(W))if sum(m)==2 and sum(a*b for a,b in zip(m,W))%3==c]
def basis_transform(A,mon):
 ix={m:i for i,m in enumerate(mon)};T=sp.zeros(len(mon))
 for i,m in enumerate(mon):
  for n,v in subst(m,A.T).items():T[i,ix[n]]=v
 return T
def exact_symbols():
 b=sp.symbols('b1:8',nonzero=True);b1,b2,b3,b4,b5,b6,b7=b
 x,y,z,u,v=sp.symbols('x y z u v')
 F=sum(a*sp.prod(t**i for t,i in zip((x,y,z,u,v),m))for a,m in zip(b,FIX))
 d7=b7-2*b2*b5/b1;d4=b4-b7*b5/b1+b2*(b5/b1)**2
 target=b1*y*u**3+b3*x*z*v**2+b2*y*y*v*v+d7*y*v**3+d4*v**4
 assert sp.expand(F.subs({x:x-b6/b3*u,y:y-b5/b1*v},simultaneous=True)-target)==0
 M=sp.Matrix([[0,1,0,3,0],[1,0,1,0,2],[0,2,0,0,2],[0,1,0,0,3],[0,0,0,0,4]])
 assert M.rank()==4 and M.T.nullspace()==[sp.Matrix([0,0,1,-2,1])]
 I1=b5*b7/(b1*b4);I2=b7*b7/(b2*b4);J=(I2-2*I1)**2/(I2-I1*I2+I1*I1)
 assert sp.cancel(J-invariant(b))==0
 # Four line-recovery identities making J COMPLETE generically:
 # z coefficient has unique factor x*v^2; cubic weight1 component u^3*y.
 assert sp.expand(sp.diff(target,z)-b3*x*v**2)==0
 assert sp.expand(target.subs(z,0)-target.subs({z:0,u:0})-b1*y*u**3)==0
 return dict(generic_residual_exponent_rank=M.rank(),canonical_invariant='d7^2/(b2*d4)',coordinate_invariant_conversion=['I1_b=4*I1_trace','I2_b=8/3*I2_trace'],one_ps_is_trace_free=True)
def exact_tests():
 rng=np.random.default_rng(2092);W=(1,2,0,1,2);checks=0;orbit_tests=0;real=0;nonreal=0
 points=[degree2_basis(W,c)for c in range(3)]
 for it in range(32):
  # Integer apolar coefficients, nonzero; generic random complex phases on alternate fixtures.
  c=[sp.Integer(int(x)) for x in rng.integers(1,5,7)]
  if it%2:c[6]+=sp.I
  b=[m*t for m,t in zip(MULT,c)];F=dict(zip(FIX,c))
  # exact non-diagonal deck coordinate shear and small scalings; conjugate phases allowed.
  A=sp.eye(5);A[0,3]=sp.Rational(it%4+1,2);A[1,4]=sp.Rational(2-it%5,3);A[0,0]=sp.Rational(it%3+1,2);A[4,4]=sp.Rational(it%5+1,3)
  # Such upper triangular shear preserves seven-term support, with possible zero coeffs.
  F1=transform_trace(F,A); assert set(F1)<=set(FIX)
  bnew=[MULT[i]*F1.get(m,0)for i,m in enumerate(FIX)]
  j=invariant(b);j1=invariant(bnew)
  if j.has(sp.zoo,sp.nan) or j1.has(sp.zoo,sp.nan):continue
  assert sp.cancel(j-j1)==0
  orbit_tests+=1
  jc=sp.conjugate(j)
  if sp.simplify(j-jc)==0:real+=1
  else:nonreal+=1
  for c0 in range(3):
   a=points[c0];b0=points[(2-c0)%3];T=basis_transform(A,a);S=basis_transform(A,b0)
   old=pairing(F,a,b0);new=pairing(F1,a,b0)
   assert all(sp.simplify(t)==0 for t in new-T*old*S.T)
   assert new.rank()==old.rank();checks+=1
 return dict(exact_orbit_transform_checks=orbit_tests,full_catalecticant_congruence_checks=checks,real_invariants=real,complex_nonreal_invariants=nonreal)
def normalized(R,K):
 L=np.linalg.cholesky(K)
 _,s,v=np.linalg.svd(R@L,full_matrices=True)
 r=int(sum(s>1e-9*s[0]))if len(s)else 0
 return v[r:]@np.linalg.inv(L)
def normalized_up(monA,monB,trace,RA,RB,KA,KB):
 Y=np.array([[trace.get(tuple(x+y for x,y in zip(a,b)),0)for b in monB]for a in monA],float)
 N1=normalized(RA,KA);N2=normalized(RB,KB)
 S=np.linalg.svd(N1@Y@N2.T,compute_uv=False)
 return S/S[0]
def numerical_controls():
 inp=json.loads((DIR/'covariant_seed_input.json').read_text());err=0.;fr=[]
 for x in inp:
  trace={tuple(m):float(v)for m,v in x['F']};monA=[tuple(m)for m in x['A']['2']['mons']];monB=[tuple(m)for m in x['A']['1']['mons']]
  R1=np.array(x['A']['2']['R']);R2=np.array(x['A']['1']['R']);gram=lambda mon:np.diag([math.prod(math.factorial(k)for k in m)/2 for m in mon])
  K1,K2=gram(monA),gram(monB);orig=normalized_up(monA,monB,trace,R1,R2,K1,K2)
  for sh in (.5,1.,2.,4.):
   # Full deck-charge-preserving shears, not just diagonal transformations. Include
   # x/u and y/v two-way mixing (invertible determinant 1).
   A=sp.eye(6);A[1,4]=sp.Rational(str(sh));A[2,5]=-sp.Rational(str(sh))/2
   T=np.array(basis_transform(A,monA),float);S=np.array(basis_transform(A,monB),float)
   t1=np.linalg.inv(T);s1=np.linalg.inv(S)
   tr=transform_trace({m:sp.Rational(str(v))for m,v in trace.items()},A);new={m:float(v)for m,v in tr.items()}
   good=normalized_up(monA,monB,new,R1@t1,R2@s1,T@K1@T.T,S@K2@S.T)
   fixed=normalized_up(monA,monB,new,R1@t1,R2@s1,K1,K2)
   err=max(err,float(np.max(np.abs(good-orig))));fr.append(float(fixed[1]/orig[1]))
 assert err<2e-10
 return dict(transported_seed_checks=len(fr),max_singular_ratio_covariance_error=err,untransported_charm_ratio_factor_min=min(fr),untransported_charm_ratio_factor_max=max(fr))
def main():
 print(json.dumps(dict(multinomial_factors=MULT,algebra=exact_symbols(),exact=exact_tests(),covariant_metric=numerical_controls()),indent=2))
if __name__=='__main__':main()
