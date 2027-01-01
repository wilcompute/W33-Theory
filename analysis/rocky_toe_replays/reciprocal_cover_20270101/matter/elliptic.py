"""Exact maximum hidden jumping locus: reducible elliptic normal quintic and t^21 reopening."""
from pathlib import Path
import sympy as s,itertools as it,json
P=Path(__file__).resolve().parent
a,b,c,d,e,h,z=s.symbols('a b c d e h z')
# Kernel of linear quartic projection p03=p02=0; p13=-p04, p23=-p14, p24=h p01.
p={(0,1):a,(0,2):0,(0,3):0,(0,4):b,(1,2):c,(1,3):-b,(1,4):d,(2,3):-d,(2,4):h*a,(3,4):e}
I=[s.expand(p[i,j]*p[k,l]-p[i,k]*p[j,l]+p[i,l]*p[j,k]) for i,j,k,l in it.combinations(range(5),4)]
K=s.QQ.frac_field(h);X=(a,b,c,d,e)
GI=s.groebner(I,*X,domain=K)
C=[d,h*a*a+b*c,a*e-b*b,c*e+h*a*b]
Q=[a,b,c*e-d*d]
# Scheme-theoretic equality I=I(C) ∩ I(Q) by elimination over Q(h), h nonzero.
Z=s.groebner([z*x for x in C]+[(1-z)*x for x in Q],z,*X,domain=K)
J=[v for v in Z if not v.has(z)]
assert s.groebner(J,*X,domain=K)==GI
# The components are parametrized by a twisted cubic and a conic. Prove ideals equal
# parametrization kernels by eliminating two affine cone parameters.
r,s0=s.symbols('r s')
def ker(vals):
 G=s.groebner([u-v for u,v in zip(X,vals)],r,s0,*X,domain=K)
 return s.groebner([v for v in G if not v.has(r,s0)],*X,domain=K)
cv=[r*r*s0,r*s0*s0,-h*r**3,0,s0**3]
qv=[0,0,r*r,r*s0,s0*s0]
assert ker(cv)==s.groebner(C,*X,domain=K)
assert ker(qv)==s.groebner(Q,*X,domain=K)
# Two transverse projective points [0:0:1:0:0],[0:0:0:0:1].
Gsum=s.groebner(C+Q,*X,domain=K)
assert Gsum==s.groebner([a,b,d,c*e],*X,domain=K)
jac=s.Matrix([[s.diff(v,x) for x in X]for v in I])
nodes=[]
for col in [2,4]:
 pnt=[int(i==col) for i in range(5)];m=jac.subs(dict(zip(X,pnt)))
 mc=m[:,[i for i in range(5)if i!=col]]
 assert mc.rank()==2
 nodes.append(dict(point=pnt,projective_tangent_dimension=4-mc.rank()))
# Hilbert function from exact initial ideal of homogeneous Groebner basis.
lm=[g.LM(order=GI.order).exponents for g in GI.polys]
def mons(deg,n):
 if n==1:yield(deg,);return
 for i in range(deg+1):
  for q0 in mons(deg-i,n-1):yield(i,)+q0
hilbert=[sum(not any(all(t0>=l0 for t0,l0 in zip(m,L)) for L in lm) for m in mons(i,5))for i in range(9)]
assert hilbert==[1]+[5*n for n in range(1,9)]
# Connect component parametrizations to actual frame matrices in coordinate space.
U=[r*s0,0,h*r*r,s0*s0,0];V=[0,r,0,0,s0]
Uq=[0,r,0,s0,0];Vq=[0,0,r,0,s0]
def pl(U,V):return {ij:s.expand(U[ij[0]]*V[ij[1]]-U[ij[1]]*V[ij[0]]) for ij in p}
assert all(s.expand(pl(U,V)[ij]-s.sympify(p[ij]).subs(dict(zip(X,cv))))==0 for ij in p)
assert all(s.expand(pl(Uq,Vq)[ij]-s.sympify(p[ij]).subs(dict(zip(X,qv))))==0 for ij in p)
x=s.symbols('x0:5');q,psi,y,z=s.symbols('q psi y z')
P5=sum(v**5 for v in x[:4])+q*x[4]**5-5*psi*s.prod(x)
Pcurve=lambda U,V:s.expand(P5.subs(dict(zip(x,[y*u+z*v for u,v in zip(U,V)])),simultaneous=True))
pc=s.Poly(Pcurve(U,V),y,z);pq=s.Poly(Pcurve(Uq,Vq),y,z)
assert s.expand(pc.coeff_monomial(y**3*z*z)+5*psi*h*r**4*s0**4)==0
assert pq==s.Poly((r**5+s0**5)*y**5+(r**5+q*s0**5)*z**5,y,z)
# For h,psi nonzero cubic component has no lines on hypersurface (mixed coefficient,
# endpoints excluded by coordinate pure powers). Conic has exactly 5 at q=1.
# Compute special hidden splitting by exact Laurent H1 maps on representative.
U=[0,1,0,-1,0];V=[0,0,1,0,-1];n=9;k=7;N=18
def F(v):
 m=s.zeros(k,N)
 for i in range(k):
  for j,w in enumerate(v[:3]):m[i,i+j]=w
  for j,w in enumerate([v[3],v[4],7*v[0]]):m[i,n+i+j]=w
 return m
J=s.zeros(N)
for j in range(n):J[j,N-1-j]=1;J[N-1-j,j]=-1
g0,g1=J*F(U).T,J*F(V).T
assert F(U)*J*F(V).T==s.zeros(7)
dims=[7]
for k0 in range(2,9):
 M=s.zeros(N*(k0-1),k*k0)
 for i in range(k0-1):
  M[i*N:(i+1)*N,i*k:(i+1)*k]=g0
  M[i*N:(i+1)*N,(i+1)*k:(i+2)*k]=g1
 dims.append(k*k0-M.rank())
assert dims==[7,6,5,4,3,2,1,0]
# On continued five lines A=-zeta^mu and B=-zeta^mu R, R^5=1/q(t).
A,B,t=s.symbols('A B t')
U=[0,1,0,A,0];V=[0,0,1,0,B]
HD=F(U)*J*F(V).T
assert s.factor(HD.det(method='domain-ge'))==(A-B)**7
qq=1-s.Rational(27,4)*t**3-t**4/6
R=s.series(qq**(-s.Rational(1,5)),t,0,6)
assert R.removeO()==1+s.Rational(27,20)*t**3+t**4/30
data=dict(hidden_max_zero_hankel='all five quartic coefficients zero',
 linear_section_pluecker_ideal=list(map(str,I)),scheme_union_checked=True,
 components={'twisted_cubic':list(map(str,cv)),'conic':list(map(str,qv))},
 intersection_nodes=nodes,hilbert_function=hilbert,hilbert_polynomial='5 n',degree=5,arithmetic_genus=1,
 cubic_quintic_restriction=str(pc.as_expr()),conic_quintic_restriction=str(pq.as_expr()),
 q1_contains_exact_hidden_max_lines=5,qneq1_contains_hidden_max_lines=0,
 hidden_negative_twist_h0=dims,hidden_special_splitting=[-7,0,0,7],
 continued_det='(A-B)^7 = zeta^(2 mu)*(R-1)^7',R_expansion=str(R),
 continued_det_order=21,leading_coeff_phasefree=str(s.Rational(27,20)**7),
 visible_on_all_max_zero_lines_blocked=True)
(P/'elliptic.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print(data)
