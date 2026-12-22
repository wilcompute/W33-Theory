"""Exact maximum consecutive perfectly distinguishable ticks of the E8 flag Grover clock."""
from fractions import Fraction as F
from math import isqrt
import json
import sympy as s
x=s.symbols('x')
# Derive inherited phase cosine nodes from exact joint sectors and rank-one matrices.
sectors=[(-14,0),(-5,0),(-2,18),(3,8),(10,36),(13,18),(28,63)]
polys=[]
for a,b in sectors:
 w4=F(b,63);w1=(2+F(a,7)-6*w4)/3;w=[w4,w1,1-w4-w1]
 keep=[i for i,y in enumerate(w) if y];v=s.Matrix([s.sqrt(s.Rational(w[i].numerator,w[i].denominator)) for i in keep])
 M=s.diag(*[[3,0,-3][i] for i in keep])+7*v*v.T
 polys.append(s.factor(M.charpoly(x).as_expr()))
assert polys==[x-4,x*x-4*x-9,x*(x-7),(x-7)*(x*x-5),x*x-7*x-12,x*x-10*x+15,x-10]
# Include dark adjacency eigenvalues and the arc-cycle minus-one phase.
# x in all tests is cos(omega) = adjacency/10.
nodes=set([-s.Integer(1),s.Integer(1),s.Rational(4,10),s.Rational(3,10),s.Rational(-3,10),s.Integer(0),s.Rational(7,10)])
for expr in polys:
 for z in s.solve(expr,x):nodes.add(s.simplify(z/10))
assert len(nodes)==15
assert sum(z not in (-1,1) for z in nodes)==13
# dual Chebyshev witness: p strictly positive on all nodes, constant Cheb coefficient -1.
coeff=[-1,50,-20,-22,50]
p=s.expand(sum(a*s.chebyshevt(i,x) for i,a in enumerate(coeff)))
# Prove each sign using exact root intervals. rational part + rational times sqrt(integer).
def interval(z):
 z=s.expand(z);a,b=s.collect(z,[s.sqrt(5),s.sqrt(10),s.sqrt(13),s.sqrt(97)],evaluate=False).get(1,0),None
 if z.is_Rational:
  q=F(int(z.p),int(z.q));return q,q
 for d in (5,10,13,97):
  u=z.coeff(s.sqrt(d));r=s.expand(z-u*s.sqrt(d))
  if u.is_Rational and u!=0 and r.is_Rational:
   a=F(int(r.p),int(r.q));b=F(int(u.p),int(u.q));scale=10**8
   L=F(isqrt(d*scale*scale),scale);H=L+F(1,scale)
   return (a+b*L,a+b*H) if b>0 else (a+b*H,a+b*L)
 raise AssertionError(z)
witness=[]
for z in sorted(nodes,key=float):
 a,b=interval(s.expand(p.subs(x,z)));assert a>0
 witness.append({'node':str(z),'lower':str(a),'upper':str(b)})
# Construct exactly four pairwise orthogonal consecutive states, symmetrizing conjugate phases.
weights={F(-1):F(7,34),F(-3,10):F(5,13),F(7,10):F(5,17),F(1):F(3,26)}
assert sum(weights.values())==1
def T(z,k):
 a,b=F(1),z
 if not k:return a
 for j in range(1,k):a,b=b,2*z*b-a
 return b
mom=[sum(w*T(z,k) for z,w in weights.items()) for k in range(9)]
assert mom[:5]==[1,0,0,0,F(4,25)]
# Any five orthogonal consecutive clock states would give m1=m2=m3=m4=0,
# so E[p]= -1, contradicting positive spectral witness.
# Even without orthogonality, max of first 4 overlaps >= 1/sum(abs coeff[1:]).
print(json.dumps({'adjacency_block_polys':list(map(str,polys)),'distinct_arc_phases':28,'cosine_nodes':[str(z) for z in sorted(nodes,key=float)],'positive_polynomial':str(p),'chebyshev_coefficients':coeff,'certified_intervals':witness,'max_consecutive_perfect_ticks':4,'four_tick_weights':{str(z):str(w) for z,w in weights.items()},'autocorrelations':[str(z) for z in mom],'five_tick_overlap_lower_bound':str(F(1,sum(map(abs,coeff[1:])))),'four_tick_history_stationarity_residual_squared_lower_bound':str((1-abs(mom[4]))/2)},indent=2))
