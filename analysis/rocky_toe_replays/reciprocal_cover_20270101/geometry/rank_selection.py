"""Exact enumeration of binary-voltage subspaces and static rank penalty."""
from itertools import combinations
from pathlib import Path
import json, numpy as np, sympy as sp, math
from collections import Counter
from cover import exact
from quantum_lift import ground
from vacuum import plane
def subspaces(n,r):
 for piv in combinations(range(n),r):
  free=[(i,j) for i,p in enumerate(piv) for j in range(p+1,n) if j not in piv]
  base=[1<<p for p in piv]
  for bits in range(1<<len(free)):
   rows=base.copy()
   for k,(i,j) in enumerate(free):
    if bits>>k&1:rows[i]|=1<<j
   code=[0]
   for a in rows:code+= [x^a for x in code]
   yield rows,code
def run():
 B=plane(2);edges,D,C,F,k,chords,info=exact(B,6);r=len(chords);E0,_=ground(B);e=[];types=[];bounds={};Q=10**15
 for x in range(1<<r):
  A=B.copy()
  for j,i in enumerate(chords):
   if x>>j&1:
    u,v=edges[i];A[u,v-len(B)]*=-1
  E,_=ground(A);e.append(E-E0)
  poly=sp.Matrix(A@A.T).charpoly();key=tuple(int(z) for z in poly.all_coeffs());types.append(key)
  if key not in bounds:
   lo=hi=0
   for (a,b),mult in poly.intervals(eps=sp.Rational(1,10**22)):
    a,b=1+a/4,1+b/4
    floor=lambda x:math.isqrt(int(x.p)*Q*Q//int(x.q))
    lo+=mult*floor(a);hi+=mult*(floor(b)+1)
   bounds[key]=(-hi,-lo)
  assert bounds[key][0]/Q-1e-12<=E<=bounds[key][1]/Q+1e-12
 # Each physical edge produces a binary cohomology functional by gauge fixing.
 nbr=[[] for _ in range(D.shape[0])]
 tree=set(range(len(edges)))-set(chords)
 for i,(u,v) in enumerate(edges):
  if i in tree:nbr[u].append((v,i));nbr[v].append((u,i))
 edge_labels=[]
 for i in range(len(edges)):
  g={0:0};Q=[0]
  for u in Q:
   for v,j in nbr[u]:
    if v not in g:g[v]=g[u]^(i==j);Q.append(v)
  edge_labels.append(sum((g[u]^g[v]^(i==j))<<k for k,j in enumerate(chords) for u,v in [edges[j]]))
 def span(labels):
  C={0}
  for x in labels:C|={y^x for y in C}
  return tuple(sorted(C))
 def star_span(vs):return span([edge_labels[i] for i,(u,v) in enumerate(edges) if u in vs or v in vs])
 candidates={1:{span([e]) for e in edge_labels},2:{star_span({u}) for u in range(D.shape[0])},3:{star_span({u,v}) for u,v in edges}}
 paths=set()
 for v in range(D.shape[0]):
  ns=[u if w==v else w for u,w in edges if v in (u,w)]
  for u,w in combinations(ns,2):paths.add(star_span({u,v,w}))
 candidates[4]=paths
 paths4=set()
 for v in range(D.shape[0]):
  ns=[u if w==v else w for u,w in edges if v in (u,w)]
  for u in ns:
   for w in ns:
    if u==w:continue
    for z,t in edges:
     if w not in (z,t):continue
     a=t if z==w else z
     if a!=v:paths4.add(star_span({u,v,w,a}))
 candidates[5]=paths4
 out=[]
 for k in range(r+1):
  n=0;b=1e9;w=-1e9;best=[];avg=0
  for basis,code in subspaces(r,k):
   s=sum(e[x] for x in code)/len(code)
   avg+=s;n+=1;w=max(w,s)
   if s<b-1e-11:b=s;best=[basis]
   elif abs(s-b)<1e-11:best.append(basis)
  if k>0: assert out[-1]['minimum'] < b
  # All numerical winners are then compared by rigorous algebraic intervals.
  target=Counter(types[i] for i in span(best[0]))
  upper=sum(bounds[p][1]*v for p,v in target.items())
  exact_min_count=0
  for basis,code in subspaces(r,k):
   h=Counter(types[i] for i in code)
   if h==target:exact_min_count+=1
   else:assert sum(bounds[p][0]*v for p,v in h.items())>upper
  assert exact_min_count==len(best)
  if k in candidates:
   cert={span(a) for a in best}
   assert cert==candidates[k],(k,len(cert),len(candidates[k]),len(cert&candidates[k]))
  # Gaussian count by integer arithmetic
  num=den=1
  for i in range(k):num*=2**r-2**i;den*=2**k-2**i
  assert n==num//den
  ann=[]
  if k in (6,7):
   # Edge labels map a functional on voltage characters to its primal cycle.
   for rows in best:
    a=[x for x in range(1,1<<r) if all((x&y).bit_count()%2==0 for y in rows)]
    ann.append(tuple(sorted(sum((x&y).bit_count()%2 for y in edge_labels) for x in a)))
   assert set(ann)=={(6,6,6) if k==6 else (6,)}
   short={sum(1<<j for j in np.flatnonzero(c)) for c in C}
   triples={tuple(sorted((a,b,a^b))) for a,b in combinations(short,2) if a^b in short}
   assert len(best)==(len(triples) if k==6 else len(short))==28
   if k==6:
    antiflags=set()
    for ucode,vcode,wcode in triples:
     es=[i for i in range(len(edges)) if ((ucode|vcode|wcode)>>i)&1]
     deg=Counter(v for i in es for v in edges[i])
     ends=tuple(sorted(v for v,d in deg.items() if d==3))
     assert len(es)==9 and len(deg)==8 and len(ends)==2 and sorted(deg.values())==[2]*6+[3]*2
     u,v=ends;assert u<len(B)<=v and not B[u,v-len(B)]
     antiflags.add(ends)
    assert len(antiflags)==28
   print('annihilator weights',k,Counter(ann))
  out.append(dict(rank=k,subspaces=n,minimum=b,maximum=w,mean=avg/n,minimizers=len(best),first_minimum_basis=best[0],localized_minima_exact=(k in candidates or k in (6,7)),exact_integer_interval_certificate=True,spectral_types=len(bounds),annihilator_cycle_weights=sorted(set(ann))))
 return out
if __name__=='__main__':
 a=run();Path(__file__).with_suffix('.json').write_text(json.dumps(a,indent=2)+'\n',encoding='utf-8');print(a)
