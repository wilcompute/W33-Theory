"""Exact conic intertwiner from original trace quotient to binary forms."""
import sympy as sp
from plucker_repair import quotient,qb
from finite_ternary_helicity import p
from pascal_operator_algebra import rank
u,v=sp.symbols('u v')
X=[u*u+u*v-v*v,u*u-u*v-v*v,u*u+v*v]
assert sp.Poly(sum(t*t for t in X),u,v,modulus=3).is_zero
def C(s):
 rows=[[int(sp.Poly(sp.prod(x**a for x,a in zip(X,b)),u,v,modulus=3).coeff_monomial(u**(2*s-j)*v**j)) for b in qb(s)] for j in range(2*s+1)]
 assert rank(rows)==2*s+1
 return sp.Matrix(rows)
out=[]
for s in range(1,13):
 g=quotient(s); a=C(s); b=C(s-1);t=sp.zeros(2*s+1,2*s-1)
 cs=[p[0]+p[1]+p[2],p[0]-p[1],-p[0]-p[1]+p[2]]
 for j in range(t.cols):
  for i,c in enumerate(cs):t[i+j,j]=c
 z=a*g-t*b
 assert all(sp.Poly(w,*p,modulus=3).is_zero for w in z)
 out.append(dict(spin=s,ranks=[a.rows,b.rows],exact_entries=z.rows*z.cols))
print(__import__('json').dumps(out,indent=2))
