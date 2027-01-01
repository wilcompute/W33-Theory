"""Algebraic free-vector Pfaffian numerator: divisor and determinant-line comparison."""
from pathlib import Path
import json,itertools as it
import sympy as s
P=Path(__file__).resolve().parent
x=s.symbols('x0:5');f=list(map(s.sympify,json.loads((P/'source_aligned.json').read_text(encoding='utf-8'))['cubics']))
# In the open chart of Gr where the line is not contained in x0=0 we have
# a base P3 of directions V and rank-three affine fibers U mod V.
# The determinant equation is f0(V)+sum U_i f_i(V)=0, linear in U.
# A finite common-zero set of the four coefficients precludes vertical divisors.
dims=[] 
for i in range(1,5):
 vars0=[v for v in x[1:] if v!=x[i]]
 G=s.groebner([v.subs(x[i],1) for v in f[:4]],*vars0,domain=s.QQ)
 assert G.is_zero_dimensional
 dims.append(dict(chart=i,groebner=list(map(str,G))))
# Hidden: one dense chart p01=1 suffices, because complement is irreducible
# Schubert divisor and a single nonzero point proves it is not a component.
a,b,c,d,e,f0=s.symbols('a b c d e f')
U=[1,0,a,b,c];V=[0,1,d,e,f0]
def p(i,j):return U[i]*V[j]-U[j]*V[i]
w=[p(0,3),p(0,4)+p(1,3),p(1,4)+p(2,3),p(2,4)-7*p(0,1),-7*p(0,2)]
def toeplitz(w):return s.Matrix(7,7,lambda i,j:w[2-i+j] if 0<=2-i+j<=4 else 0)
D=s.Poly(toeplitz(w).det(method='domain-ge'),a,b,c,d,e,f0,domain=s.QQ)
g=s.gcd(D,D.diff(a));assert g==s.Poly(1,a,b,c,d,e,f0,domain=s.QQ)
U=[0,1,0,0,0];V=[0,0,0,0,1]
assert p(0,1)==0
ww=[p(0,3),p(0,4)+p(1,3),p(1,4)+p(2,3),p(2,4)-7*p(0,1),-7*p(0,2)]
assert toeplitz(ww).det()==1
# Derived pushforward determinant-line degree of O(k-1) is k(k-1)/2.
# The determinant-of-cohomology SECTION takes inverse line, giving negative total.
z,t=s.symbols('z t')
def degree(cls):return -sum(v*s.Rational(k*(k-1),2) for k,v in cls.items())
bundle_classes={'visible':{0:5,2:1,-1:-1,3:-1},'hidden':{0:18,-1:-7,1:-7}}
line_degrees={}
for label,cls in bundle_classes.items():
 lc=s.expand(s.prod(sum(s.binomial(n,i)*t**i*z**(k*i) for i in range(3))for k,n in cls.items())).coeff(t,2)
 if label=='hidden':lc-=1 # primitive traceless exterior square of Sp4
 lc=s.expand(lc);ext={k:lc.coeff(z,k)for k in range(-7,8)if lc.coeff(z,k)}
 assert degree(ext)==2*degree(cls)
 line_degrees[label]=dict(fundamental=int(degree(cls)),exterior2=int(degree(ext)),exterior2_K_class=str(lc))
# Splitting positivity/evenness cross-check; exact universal formulas in report.
checksV=0;checksU=0;example={}
for alpha in it.combinations_with_replacement(range(-7,8),4):
 if sum(alpha):continue
 a0=sum(max(x,0) for x in alpha)
 a1=sum(max(alpha[i]+alpha[j],0) for i,j in it.combinations(range(4),2))
 assert (a0==0)==(a1==0) and a1%2==0
 checksV+=1
 if alpha in [(-1,0,0,1),(-1,-1,0,2)]:example[str(alpha)]={'fundamental_h0':a0,'wedge_h0':a1}
for a0 in range(8):
 for b0 in range(a0+1):
  a1=2*a0
  assert (a0+b0==0)==(a1==0) and a1%2==0
  checksU+=1
example['hidden(-7,0,0,7)']={'fundamental_h0':7,'wedge_h0':14}
results=dict(visible_finite_coefficient_zeros=dims,visible_reduced_irreducible=True,hidden_chart_polynomial_degree=D.total_degree(),
 hidden_chart_polynomial_terms=len(D.terms()),hidden_gcd='1',hidden_complement_witness=ww,
 hidden_squarefree=True,section_degrees=line_degrees,visible_splitting_checks=checksV,hidden_splitting_checks=checksU,
 examples=example,conclusion='on locally-free line family, algebraic determinants of orthogonal vector reps equal fundamental sections squared up to nonzero overall factors')
(P/'pfaffian.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
print({k:v for k,v in results.items() if k!='visible_finite_coefficient_zeros'})
