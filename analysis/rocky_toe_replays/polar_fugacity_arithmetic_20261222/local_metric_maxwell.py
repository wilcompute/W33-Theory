"""Independent exact symbolic check of ordinary-gradient metric escape."""
import sympy as s, json, math
p=s.symbols('p1:4',real=True); v=s.Matrix(p); S=sum(t*t for t in p)
G=s.diag(*[1-t*t/4+S/12 for t in p])
C=s.Matrix([[0,-p[2],p[1]],[p[2],0,-p[0]],[-p[1],p[0],0]])
a=s.expand((v.T*G*v)[0]); target=s.expand(sum(t*t*(1-t*t/4) for t in p)+S*S/12)
assert s.expand(a-target)==0
M=C.T*G.adjugate()*C-(a*G-G*v*v.T*G)
assert all(s.expand(x)==0 for x in M)
# G has affine dependence on w in [0,2]^3 and exact endpoint bounds.
import itertools
corners=[tuple(s.Rational(1)-s.Rational(w[i],2)+s.Rational(sum(w),6) for i in range(3)) for w in itertools.product([0,2],repeat=3)]
assert min(min(r) for r in corners)==s.Rational(1,3) and max(max(r) for r in corners)==s.Rational(5,3)
rows=[{'range_R':r,'inverse_tail_norm_bound':3*(2/3)**r} for r in (5,10,20,30,40,50,80)]
# Verify modified gradient obstructions in Q(sqrt(17)), independent of rounding.
r=(3+s.sqrt(17))/2
z=[r,-1/r,-1/r]
gg=[3*(z[i]-1/z[i])+sum(t+1/t-2 for t in z) for i in range(3)]
assert all(s.simplify(t)==0 for t in gg)
assert all(s.simplify(t-1)!=0 for t in z)
print(json.dumps({'symbolic_matrix_identity_entries':9,'dispersion_identity':str(a),'metric_bounds':['1/3','5/3'],'inverse_tail_bounds':rows,'modified_gradient_zero':[str(s.simplify(t)) for t in z],'scope':'free ordinary-gradient Maxwell action; inverse canonical kinetic operator exponentially local, no interacting cone-selection theorem'},indent=2))
