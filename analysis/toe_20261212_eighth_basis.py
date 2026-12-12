"""Construct explicit highest-weight intertwiners for degree-eight CAR invariants."""
import json
from pathlib import Path
from itertools import combinations,product
from collections import defaultdict
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from functools import reduce
from math import gcd
# 16 positive-chirality spinor weights, realized with 5 fermion modes
B=[m for m in range(32) if m.bit_count()%2==1]
W=[tuple(2*((m>>j)&1)-1 for j in range(5))+(s,) for m in B for s in (-1,1)]
ix={(m,s):2*i+(s==1) for i,m in enumerate(B) for s in (-1,1)}
def act(m,i,c):
 if bool(m>>i&1)==c:return None
 return m^(1<<i),(-1)**((m&((1<<i)-1)).bit_count())
def root_ops():
 out=[]
 for j in range(5):
  D={}
  for m,s in ix:
   seq=[(j+1,False),(j,True)] if j<4 else [(4,True),(3,True)]
   z=m;a=1
   for i,c in seq:
    u=act(z,i,c)
    if u is None:break
    z,sg=u;a*=sg
   else:D[ix[m,s]]=(ix[z,s],a)
  out.append(D)
 out.append({ix[m,-1]:(ix[m,1],1) for m in B})
 return out
def weight(mask):
 return tuple(map(sum,zip(*(W[i] for i in mask))))
def highest(k,w,lists,ops):
 cols=lists[k][w];rows={};M={}
 for j,op in enumerate(ops):
  for c,I in enumerate(cols):
   for a,i in enumerate(I):
    if i not in op:continue
    z,sg=op[i]
    if z in I:continue
    J=list(I);J[a]=z;sg*=(-1)**sum(x>y for h,x in enumerate(J) for y in J[h+1:])
    key=(j,tuple(sorted(J)));r=rows.setdefault(key,len(rows))
    M[r,c]=M.get((r,c),0)+sg
 A=sp.MutableSparseMatrix(len(rows),len(cols),M)
 N=DomainMatrix.from_Matrix(A).nullspace().to_Matrix()
 ans=[]
 for row in N.tolist():
  g=gcd(*map(int,row));v=[int(x)//g for x in row]
  assert A*sp.Matrix(v)==sp.zeros(A.rows,1)
  ans.append({str(sum(1<<i for i in I)):x for I,x in zip(cols,v) if x})
 return ans,len(cols),len(rows)
def run(root):
 data=json.loads((root/'data/toe_20261212_eighth_invariants_results.json').read_text(encoding='utf-8-sig'))
 ds={r['p']:{tuple(a['weight']):a['multiplicity'] for a in r['irreps']} for r in data['exterior_decompositions']}
 common=sorted(ds[2].keys()&ds[6].keys());wanted={2:set(common),4:set(ds[4]),6:set(common),8:{(0,)*6}}
 # weight screening with vectorized batches for large exterior powers
 lists={k:defaultdict(list) for k in wanted}
 # p=8 singlet has many combinations; construct from Qdag wedge Qdag instead.
 for k in (2,4,6):
  for I in combinations(range(32),k):
   w=weight(I)
   if w in wanted[k]:lists[k][w].append(I)
 ops=root_ops();rows=[]
 for k in (2,4,6):
  for w in sorted(wanted[k]):
   v,n,m=highest(k,w,lists,ops)
   assert len(v)==ds[k][w],(k,w,len(v),ds[k][w])
   rows.append(dict(p=k,weight=w,dimension=n,raising_rows=m,vectors=v))
 # central Casimir coordinates for 11 multiplicity-free Λ4 projectors
 rho=(8,6,4,2,0)
 keys=[]
 for w in sorted(ds[4]):
  x=[a+b for a,b in zip(w,rho)]
  keys.append((sum(a*a for a in x),w[-1],sum(a**4 for a in x)))
 assert len(set(keys))==11
 # Degree8 charge8 invariant: Qdag^2 is nonzero using highest singlet
 # from Λ4 (weight zero); exterior product exact integer.
 v=next(x['vectors'][0] for x in rows if x['p']==4 and x['weight']==(0,)*6)
 z=defaultdict(int)
 for a,c in v.items():
  a=int(a)
  for b,d in v.items():
   b=int(b)
   if a&b:continue
   sg=(-1)**sum((b&((1<<i)-1)).bit_count() for i in range(32) if a>>i&1)
   z[a|b]+=sg*c*d
 z={m:c for m,c in z.items() if c};assert z
 # Verify all raising operators kill wedge square directly.
 for op in ops:
  res=defaultdict(int)
  for m,c in z.items():
   for i,(j,s) in op.items():
    if m>>i&1 and not m>>j&1:
     lo,hi=sorted((i,j));sg=(-1)**((m&((1<<hi)-(1<<(lo+1)))).bit_count())
     res[m^(1<<i)^(1<<j)]+=sg*s*c
  assert not any(res.values())
 return dict(highest_weight_vectors=rows,projector_central_keys=keys,charge8_singlet_support=len(z),
   charge8_singlet_norm_squared=sum(c*c for c in z.values()),charge4_intertwiner_count=sum(ds[6][w] for w in common),
   basis_count=11+sum(ds[6][w] for w in common)+1,
   scope='explicit highest-weight vectors in real Chevalley occupation basis; lowering defines charge4 maps, central interpolation defines conserving projectors, PH symmetrization supplies lower terms; no generated H8 coefficients')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
