"""Native genus-6 CSS distances and exact A4 harmonic character."""
from pathlib import Path
from itertools import combinations,permutations
from collections import Counter,defaultdict
import json,sympy as s
P=Path(__file__).parent
def span(rows):
 piv={}
 for x in rows:
  while x:
   i=x.bit_length()-1
   if i not in piv:piv[i]=x;break
   x^=piv[i]
 return piv
def reduce(x,piv):
 for i,v in sorted(piv.items(),reverse=True):
  if x>>i&1:x^=v
 return x
def canon(t):return min(t,t[1:]+t[:1],t[2:]+t[:2])
def auts(T):
 R={(i,j):k for t in T for i,j,k in (t,t[1:]+t[:1],t[2:]+t[:2])}
 def lab(i,j,G):
  l={i:0,j:1};queue=[i,j];base={i:j,j:i};k=0
  while k<len(queue):
   a=queue[k];k+=1;z=base[a]
   for _ in range(11):
    if z not in l:l[z]=len(l);queue.append(z);base[z]=a
    z=G[a,z]
  return l
 L=lab(0,1,R); rg=defaultdict(list);f0=set(T)
 for rev in [False,True]:
  F=[(a,c,b) for a,b,c in T] if rev else T
  r={(i,j):k for t in F for i,j,k in (t,t[1:]+t[:1],t[2:]+t[:2])}
  for i,j in permutations(range(12),2):
   z=lab(i,j,r);iv={v:k for k,v in z.items()};g=tuple(iv[L[a]] for a in range(12))
   if set(canon(tuple(g[x] for x in t)) for t in T)==set(canon(tuple(t)) for t in F):rg[rev].append(g)
 return rg[False],rg[True]
def cycles(n,edges,piv,maxlen=12):
 neigh=[[] for _ in range(n)]
 for k,(i,j) in enumerate(edges):neigh[i].append((j,k));neigh[j].append((i,k))
 out=[]
 for k in range(3,maxlen+1):
  allc=0;nonzero=0;labels=set()
  for root in range(n):
   def rec(v,visited,mask,depth,first):
    nonlocal allc,nonzero
    for j,e in neigh[v]:
     if j==root and depth==k-1 and first<v:
      allc+=1;r=reduce(mask^(1<<e),piv)
      if r:nonzero+=1;labels.add(r)
     elif j>root and j not in visited and depth<k-1:
      rec(j,visited|{j},mask^(1<<e),depth+1,first if depth else j)
   rec(root,{root},0,0,-1)
  out.append(dict(length=k,cycles=allc,nontrivial=nonzero,distinct_nontrivial_homology=len(labels)))
  if nonzero:return out
 raise AssertionError("distance > limit")
def go():
 T=[canon(tuple(t)) for t in json.loads((P/'input.json').read_text())];E=list(combinations(range(12),2));idx={e:i for i,e in enumerate(E)}
 B=[sum(1<<k for k,e in enumerate(E) if i in e) for i in range(12)]
 F=[sum(1<<idx[tuple(sorted((a,b)))] for a,b in zip(t,t[1:]+t[:1])) for t in T]
 assert all((a&b).bit_count()%2==0 for a in B for b in F)
 assert len(span(B))==11 and len(span(F))==43
 DE=[]
 for k,e in enumerate(E):
  a=[i for i,f in enumerate(F) if f>>k&1];assert len(a)==2;DE.append(tuple(a))
 p=cycles(12,E,span(F));d=cycles(44,DE,span(B))
 plus,minus=auts(T);assert len(plus)==12 and len(minus)==0
 # cellular Lefschetz character from oriented action and trace(H2)=1
 def order(g):
  a=tuple(range(12));k=0
  while True:
   a=tuple(g[i] for i in a);k+=1
   if a==tuple(range(12)):return k
 rows=[]
 for g in plus:
  c0=sum(g[i]==i for i in range(12)); c1=sum((1 if g[i]<g[j] else -1) for i,j in E if set((g[i],g[j]))=={i,j})
  c2=sum(set(g[i] for i in t)==set(t) for t in T)
  chi=2-c0+c1-c2
  rows.append(dict(order=order(g),C0=c0,C1=c1,C2=c2,H1_character=chi))
 hist=Counter((r['order'],r['H1_character']) for r in rows)
 assert hist=={(1,12):1,(2,-4):3,(3,0):8}
 assert sum(r['H1_character'] for r in rows)==0
 out=dict(physical_edges=66,logical_qubits=12,primal_distance=p[-1]['length'],dual_distance=d[-1]['length'],primal_cycle_census=p,dual_cycle_census=d,orientation_preserving=len(plus),orientation_reversing=len(minus),characters=rows,standard_triplet_copies=4,commuting_endomorphism_dimension=16,invariant_symmetric_form_dimension=10,invariant_alternating_form_dimension=6)
 (P/'results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':go()
