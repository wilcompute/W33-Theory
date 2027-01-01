"""Exact A4xA4 E8 grading + Wilson and mediator selection."""
from itertools import product,combinations
from collections import Counter
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
import json
def e(i,a):return tuple(a if j==i else 0 for j in range(8))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
roots={add(e(i,2*a),e(j,2*b)) for i,j in combinations(range(8),2)for a,b in product((-1,1),repeat=2)}|{r for r in product((-1,1),repeat=8) if r.count(-1)%2==0}
# A4 subalgebra differences among first five. Center grade distinguishes the
# four 50-dimensional mixed irreps, each by SU5 bundle N-ality.
g=lambda r:(3*sum(r[:5]))%5
cnt=Counter(map(g,roots));assert cnt=={0:40,1:50,2:50,3:50,4:50}
eq=set();n=0
for a,b in product(roots,repeat=2):
 t=add(a,b)
 if t in roots:c=g(t)
 elif t==(0,)*8:c=0
 else:continue
 x,y=g(a),g(b);assert (x+y-c)%5==0
 eq.add(tuple((x==i)+(y==i)-(c==i)for i in range(1,5)));n+=1
d=smith_normal_form(Matrix(sorted(eq)),domain=ZZ)
snf=[abs(int(d[i,i]))for i in range(4)];assert snf==[1,1,1,5]
# Actual visible gauge Wilson SU5 diag(w,w,w,1,1).
# bundle grading is 1 for 10,2 for bar5,-2 for 5.
chars=dict(Q=2,u=1,e=0,d=1,L=0,Hd=0,Hu=0,T=2,Tbar=1)
grades=dict(Q=1,u=1,e=1,d=2,L=2,Hd=2,Hu=3,T=3,Tbar=2)
ops=['Q Q Q L','u u d e','Q u Hu','Q d Hd','e L Hd','u d d','Q d L','e L L','Q Q T','Q L Tbar','u e T','u d Tbar','T Tbar']
out={s:dict(deck_charge=sum(chars[x]for x in s.split())%3,bundle_grade=sum(grades[x]for x in s.split())%5)for s in ops}
assert all(v==dict(deck_charge=0,bundle_grade=0)for v in out.values())
q=[1,1,-2,0,0];assert sum(q)==0
print(json.dumps(dict(root_grades=cnt,brackets_including_Cartan=n,scalar_grading_snf=snf,visible_wilson_pure=(-sum(x*x for x in q)//2)%3,operators=out),indent=2))
