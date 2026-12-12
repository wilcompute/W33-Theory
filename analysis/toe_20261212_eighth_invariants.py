"""Exterior CAR invariant census for Spin10 x SU2 at degrees4,6,8.
D5 weights doubled; SU2 weights integral. Exact Weyl denominator inversion."""
from itertools import product,permutations
from collections import Counter
from math import comb,prod
from fractions import Fraction as F
import json
def run():
 W=[v+(s,) for v in product((-1,1),repeat=5) if v.count(-1)%2==0 for s in (-1,1)]
 rho=(8,6,4,2,0,1);orbit={}
 for p in permutations(range(5)):
  parity=(-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
  for signs in product((-1,1),repeat=5):
   if prod(signs)!=1:continue
   for s in (-1,1):
    v=tuple(signs[i]*rho[p[i]] for i in range(5))+(s,)
    assert v not in orbit
    orbit[v]=parity*s
 assert len(orbit)==3840
 C=[Counter() for _ in range(9)];C[0][(0,)*6]=1
 for i,w in enumerate(W):
  for p in range(min(i+1,8),0,-1):
   for v,m in C[p-1].items():C[p][tuple(a+b for a,b in zip(v,w))]+=m
 def dim(w):
  a=[w[i]+rho[i] for i in range(5)]
  return F(w[5]+1)*prod(F(a[i]**2-a[j]**2,rho[i]**2-rho[j]**2) for i in range(5) for j in range(i+1,5))
 D=[]
 shifts=[(tuple(a-b for a,b in zip(rho,v)),sg) for v,sg in orbit.items()]
 for p,ct in enumerate(C):
  assert sum(ct.values())==comb(32,p)
  out={}
  for v in ct:
   if not(v[0]>=v[1]>=v[2]>=v[3]>=abs(v[4]) and v[5]>=0):continue
   m=sum(sg*ct.get(tuple(a+b for a,b in zip(v,z)),0) for z,sg in shifts)
   assert m>=0
   if m:out[v]=m
  assert sum(dim(v)*m for v,m in out.items())==comb(32,p)
  D.append(out)
 rows=[]
 for n in (4,6,8):
  for p in range(n//2,n+1):
   q=n-p
   if (p-q)%4:continue
   m=sum(v*D[q].get(w,0) for w,v in D[p].items())
   # Real Chevalley matrices in occupation basis imply real intertwiner
   # basis; for equal degrees transpose-symmetric multiplicity matrices.
   real_symmetric=sum(v*(v+1)//2 for v in D[p].values()) if p==q else m
   rows.append(dict(degree=n,creator=p,annihilator=q,complex_Hom_dimension=m,
     real_Hermitian_pair_dimension=real_symmetric,PH_even_top_degree_dimension=real_symmetric if n%4==0 else 0))
 assert sum(r['PH_even_top_degree_dimension'] for r in rows if r['degree']==4)==4
 return dict(rows=rows,exterior_decompositions=[dict(p=p,weight_count=len(C[p]),irreps=[dict(weight=w,multiplicity=m,dimension=int(dim(w))) for w,m in d.items()]) for p,d in enumerate(D)],
 scope='associated graded CAR invariant dimensions; real Chevalley basis assumption for transpose count; PH filter on real Hermitian even operators; no actual H6/H8 coefficients')
if __name__=='__main__':print(json.dumps(run(),indent=2))
