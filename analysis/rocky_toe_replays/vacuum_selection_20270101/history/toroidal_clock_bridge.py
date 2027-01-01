"""Connect exact Fano echo spectrum with prior integral torus winding ranks and Klein sectors."""
import itertools,json
from collections import Counter,deque
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
from fano_clock import ringmat,ring,adj,characteristic,psl_perms

# Native chart order from prior history_law_20270101/fano/fano.json.
masks=[127,6714,7384,5910,3357,4563,2955,1742]
A=[{i,(i+1)%7,(i+3)%7}for i in range(7)]
edges=[(p,7+a)for a,s in enumerate(A)for p in sorted(s)]
G=[[]for _ in range(14)]
for u,v in edges:G[u].append(v);G[v].append(u)
assert all(x==sorted(x)for x in G)
seen={0};queue=deque([0]);tree=set()
while queue:
 u=queue.popleft()
 for v in G[u]:
  if v not in seen:seen.add(v);queue.append(v);tree.add(tuple(sorted((u,v))))
chords=[e for e in edges if e not in tree];idx={e:i for i,e in enumerate(chords)}
assert len(chords)==8
def face(mask):
 seen=set();darts=[(u,v)for u in range(14)for v in G[u]];out=[]
 for start in darts:
  if start in seen:continue
  dart=start;row=np.zeros(8,dtype=int);k=0
  while dart not in seen:
   u,v=dart;seen.add(dart);k+=1
   a,b=(u,v)if u<7 else(v,u)
   if (a,b)in idx:row[idx[a,b]]+=1 if u<7 else -1
   j=G[v].index(u);dart=(v,G[v][(j+(1 if not((mask>>v)&1)else -1))%3])
  assert dart==start and k==6
  out.append(row)
 assert len(out)==7
 return np.array(out)
def snf(A):
 S=smith_normal_form(sp.Matrix(np.asarray(A).tolist()),domain=ZZ)
 return tuple(abs(int(S[i,i]))for i in range(min(S.shape))if S[i,i])
L=[]
for mask in masks:
 F=face(mask);assert snf(F)==(1,)*6
 B=sp.Matrix(F.tolist()).nullspace();assert len(B)==2 and all(v.q==1 for b in B for v in b)
 L.append(np.array([list(b)for b in B],dtype=int))
L=np.array(L);allsets=list(itertools.combinations(range(8),4));seen=set();orbits=[]
perms=psl_perms();rows=[]
for S in allsets:
 poly=characteristic(ring(ringmat(S),adj(ringmat(S))))
 sv=snf(L[list(S)].reshape(-1,8))
 # Actual operator-level match in same labels, not count matching.
 assert (poly==(1,-12,42,-52,21) and sv==(1,)*7) or (poly==(1,-12,48,-64,0) and sv==(1,)*7+(7,))
 rows.append(dict(subset=S,gram_poly=poly,smith=sv))
 if S in seen:continue
 orbit={tuple(sorted(g[i]for i in S))for g in perms};seen|=orbit
 data=dict(size=len(orbit),representative=S,gram_poly=poly,smith=sv)
 if len(orbit)==14:
  triples=Counter(t for s in orbit for t in itertools.combinations(s,3))
  assert len(triples)==56 and set(triples.values())=={1}
  planes=[set(s)for s in orbit]
  # Explicit AG(3,2) coordinates via all triples in base-point 0 planes.
  lines=[set(s)-{0}for s in planes if 0 in s]
  assert len(lines)==7
  # choose first valid nonzero linear labels
  lab=next((0,)+p for p in itertools.permutations(range(1,8)) if all(np.bitwise_xor.reduce([p[i-1]for i in line])==0 for line in lines))
  assert all(np.bitwise_xor.reduce([lab[i]for i in s])==0 for s in orbit)
  assert {tuple(sorted(set(range(8))-set(s)))for s in orbit}==orbit
  data.update(dict(steiner_triples=len(triples),affine_binary_coordinate_labels=lab))
 orbits.append(data)
assert Counter(len(r['smith'])for r in rows)=={7:42,8:28}
# Reference signed spectra, 35 complementary classes with parity from even subset quotient.
partitions=[r for r in rows if 0 in r['subset']];assert len(partitions)==35
out=dict(chart_mask_order=masks,checked_exact_four_subsets=len(rows),exact_records=rows,
         partition_types=dict(rank7=21,index7=14),psl_tetrad_orbits=orbits)
print(json.dumps(out,indent=2))
