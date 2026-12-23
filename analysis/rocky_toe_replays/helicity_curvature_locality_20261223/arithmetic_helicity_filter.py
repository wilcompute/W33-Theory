"""Integrality content of symmetric-spin helicity filters, beyond matching dispersion."""
import sympy as s, math,json
from functools import reduce
from fractions import Fraction
p=s.symbols('x y z');p2=sum(a*a for a in p);R=s.Matrix([[0,-p[2],p[1]],[p[2],0,-p[0]],[-p[1],p[0],0]])
def basis(j):return [(a,b,j-a-b) for a in range(j+1) for b in range(j+1-a)]
def mat(j):
 B=basis(j);idx={b:i for i,b in enumerate(B)};A=s.zeros(len(B))
 for col,b in enumerate(B):
  for k in range(3):
   if not b[k]:continue
   for i in range(3):
    if i==k:continue
    x=list(b);x[k]-=1;x[i]+=1;A[idx[tuple(x)],col]+=b[k]*R[i,k]
 return A
rows=[]
for j in range(1,5):
 A=mat(j);n=A.rows;C=A
 for m in range(1,j):C=(C*(A*A+m*m*p2*s.eye(n))).applyfunc(s.expand)
 gcd=0
 for v in C:
  for coeff in s.Poly(v,*p).coeffs():gcd=math.gcd(gcd,int(coeff))
 assert gcd>0
 primitive=C.applyfunc(lambda v:s.expand(v/gcd))
 norm=math.factorial(2*j-1);ratio=Fraction(norm,gcd)
 # rank and square of primitive filter on all F3 momenta; exact mod3 elimination.
 def rank_mod(M,q):
  a=[[int(v)%q for v in M.row(i)] for i in range(M.rows)];r=0
  for j in range(M.cols):
   k=next((k for k in range(r,M.rows) if a[k][j]),None)
   if k is None:continue
   a[r],a[k]=a[k],a[r];v=pow(a[r][j],-1,q);a[r]=[(v*x)%q for x in a[r]]
   for k in range(M.rows):
    if k!=r and a[k][j]:
     u=a[k][j];a[k]=[(x-u*y)%q for x,y in zip(a[k],a[r])]
   r+=1
  return r
 from collections import Counter
 from itertools import product
 hist=Counter()
 for v in product(range(3),repeat=3):
  if v==(0,0,0):continue
  M=primitive.subs(dict(zip(p,v)));r=rank_mod(M,3);hist[(sum(t*t for t in v)%3,r)]+=1
 rows.append({'spin':j,'factorial_normalization':norm,'integer_polynomial_content':gcd,'primitive_extreme_eigen_coefficient':str(ratio),'F3_rank_by_norm':[{ 'norm_mod3':k[0],'rank':k[1],'count':v} for k,v in sorted(hist.items())]})
print(json.dumps(rows,indent=2))
