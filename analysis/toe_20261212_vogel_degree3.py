"""Full degree-three rational three-leg diagram quotient (seven trivalent vertices).
Independent BFS graph canonicalization, modular rank lower and exact weight upper bounds."""
from itertools import permutations,product
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
import numpy as np
import sympy as sp
import json
import toe_20261212_jacobi_diagrams as base

@lru_cache(None)
def canonical(g):
 E=base.endpoints(g);n=len(g)
 if any(len(v)==2 and v[0]==v[1] for v in E.values()):return None,0
 assert base.connected(g)
 N=[[( -(e+1) if e<3 else next(j for j in E[e] if j!=i),e) for e in v] for i,v in enumerate(g)]
 best=None;sgs=set()
 def walk(order,p,head):
  nonlocal best,sgs
  if head==n:
   a=[];sg=1
   for i in order:
    z=[(p[j] if j>=0 else j,e) for j,e in N[i]]
    sg*=base.parity(z);a.append(tuple(j for j,e in sorted(z)))
   a=tuple(a)
   if best is None or a<best:best=a;sgs={sg}
   elif a==best:sgs.add(sg)
   return
  new=set(j for j,e in N[order[head]] if j>=0 and j not in p)
  for z in permutations(new):
   walk(order+list(z),dict(p,**{})|{v:len(order)+i for i,v in enumerate(z)},head+1)
 root=E[0][0];walk([root],{root:0},0)
 return (best,next(iter(sgs))) if len(sgs)==1 else (None,0)

def flow(g,typ):
 E=base.endpoints(g);n=len(g);tree=[];root=E[0][0];seen={root};q=[root];parent={}
 for i in q:
  for e in g[i]:
   if e<3:continue
   j=next(j for j in E[e] if j!=i)
   if j not in seen:seen.add(j);q.append(j);parent[j]=(i,e);tree.append(e)
 other=sorted(set(E)-set(tree)-{0,1,2});ans=0
 if typ=='A2':
  V=[i for i,v in enumerate(base.V) if i and v[1]==v[3]==0];leaf=[base.vi[(1,0,0,0)],base.vi[(0,0,1,0)],base.vi[(2,0,2,0)]]
  add=lambda a,b:base.A[a][b];neg=lambda a:base.neg[a];f=lambda a,b:base.om[a][b]
 else:
  V=[1,2,3];leaf=[1,2,3];add=lambda a,b:a^b;neg=lambda a:a
  f=lambda a,b:0 if a==b else base.parity((a,b,a^b))
 for vals in product(V,repeat=len(other)):
  col=dict(zip(other,vals));col.update(enumerate(leaf))
  def outgoing(i,e):return col[e] if e<3 or i==E[e][0] else neg(col[e])
  ok=True
  for i in reversed(q[1:]):
   p,e=parent[i];a,b=[outgoing(i,t) for t in g[i] if t!=e];w=neg(add(a,b))
   if not w:ok=False;break
   col[e]=w if i==E[e][0] else neg(w)
  if not ok:continue
  z=1
  for i,t in enumerate(g):
   a,b,c=[outgoing(i,e) for e in t]
   assert add(add(a,b),c)==0
   z*=f(a,b)
   if not z:break
  ans+=z
 return ans
def rankmod(rows,n,p=1009):
 A=np.array(rows,dtype=np.int64)%p;r=0
 for j in range(n):
  t=next((k for k in range(r,len(A)) if A[k,j]),None)
  if t is None:continue
  A[[r,t]]=A[[t,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
  A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r])%p;r+=1
  if r==len(A):break
 return r
def run():
 base.canonical=canonical
 # canonical graph keys may differ but census invariant.
 for n,want in [(1,1),(3,4),(5,21)]:
  k,raw,z=base.enumerate_graphs(n);assert len(k)==want
 keys,raw,z=base.enumerate_graphs(7);gs=[base.fromkey(k) for k in keys];ix={k:i for i,k in enumerate(keys)}
 assert all(canonical(g)==(k,1) for k,g in zip(keys,gs))
 rows=[]
 for g in gs:
  for rr in base.ihx(g):
   row=[0]*len(keys)
   for k,s in rr:
    if s:row[ix[k]]+=s
   if any(row):rows.append(row)
 r=rankmod(rows,len(keys));W=np.array([[flow(g,t) for t in ('A1','A2')] for g in gs],dtype=np.int64)
 assert not (np.array(rows,dtype=np.int64)@W).any()
 assert sp.Matrix(W).rank()==2 and len(keys)-r==2
 # Therefore modular rank lower plus actual weight-system rank upper
 # coincide over Q. The two exact characters separate this quotient.
 tests=0
 for i,g in enumerate(gs):
  for p in permutations(range(3)):
   k,s=canonical(base.permlegs(g,p));a=s*W[ix[k]] if s else np.zeros(2,int)
   assert np.array_equal(a,base.parity(p)*W[i]);tests+=1
 # Find a pair of graph basis representatives with independent values.
 i,j=next((i,j) for i,j in __import__('itertools').combinations(range(len(gs)),2) if int(W[i,0]*W[j,1]-W[i,1]*W[j,0]))
 return dict(trivalent_vertices=7,raw_connected_labeled_graphs=raw,AS_zero_labeled=z,AS_basis_count=len(keys),
  IHX_nonzero_rows=len(rows),rank_lower_mod1009=r,independent_weight_rank=2,rational_quotient_dimension=2,leg_permutation_checks=tests,
  basis_witnesses=[dict(cyclic_edges=gs[k],raw_A1_A2_values=W[k].tolist()) for k in (i,j)],
  diagrams=[dict(cyclic_edges=g,raw_A1_A2_values=v.tolist()) for g,v in zip(gs,W)],
  scope='complete rational connected 3-leg quotient at seven trivalent vertices; weight systems separate this degree only, not high-degree Vogel zero divisors')
if __name__=='__main__':print(json.dumps(run(),indent=2))
