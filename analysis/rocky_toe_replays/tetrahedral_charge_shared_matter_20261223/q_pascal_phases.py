"""Gaussian binomial root-of-unity controls in exact integer cyclotomic rings."""
import sympy as s,json
q=s.symbols('q')
out=[]
for h in (1,2,3):
 order=3**h;phi=s.Poly(s.cyclotomic_poly(order,q),q)
 def red(a):return s.rem(s.Poly(a,q),phi).as_expr()
 # VU=q UV, coefficient recurrence for (U+V)^n
 row=[s.Integer(1)]
 for n in range(1,28):
  new=[s.Integer(0)]*(n+1)
  for k,c in enumerate(row):
   new[k]+=red(c*q**k)
   new[k+1]+=c
  row=[red(c) for c in new]
  if n in (3,9,27):
   out.append(dict(root_order=order,n=n,nonzero_coefficients={str(k):str(c) for k,c in enumerate(row) if c!=0}))
   if n==order:assert all(c==0 for c in row[1:-1])
   if n%order==0:
    import math
    assert row==[math.comb(n//order,k//order) if k%order==0 else 0 for k in range(n+1)]
print(json.dumps(out,indent=2))
