import numpy as np,json,itertools
from fractions import Fraction as Q
from collections import Counter
from native_graph import graph
A=abs(graph(3))>0;N=len(A)
cliques=sorted({tuple(sorted([a,b]+list(np.flatnonzero(A[a]&A[b])))) for a,b in itertools.combinations(range(N),2) if A[a,b]})
C=np.array([[int(not(set(a)&set(b))) for b in cliques] for a in cliques],dtype=np.int64)
assert np.all(C.sum(0)==27)
G=[sum(1<<j for j in range(N) if C[i,j]) for i in range(N)]
cnt=Counter();maximal=Counter();sets=[]
def search(mask,p):
 cnt[len(mask)]+=1
 if not p:
  if not any(all(C[v,x] for x in mask) for v in range(N) if v not in mask):maximal[len(mask)]+=1;sets.append(mask)
  return
 while p:
  bit=p&-p;v=bit.bit_length()-1;p^=bit
  search(mask+(v,),p&G[v])
search(tuple(),(1<<N)-1)
# E2 pair coefficient for adjacent vs nonadjacent, exact using spectral projections.
q=3;nn=40
def p(a):
 pm=-Q(a,2*q)+Q(q*q-1,2*nn)
 pp= Q(a,2*q)-Q(q*q+1,2*nn)
 return -pm*pp-2*pm/Q(nn*(q*q+1))
assert p(1)-p(0)==-Q(2,225)
# Explicit lower-order energy gap for a missing complement edge.
# Compare spread occupation energy across all clique states, and differing regular label assignments.
census=dict(clique_census=dict(sorted(cnt.items())),maximal=dict(sorted(maximal.items())),maximum_size=max(cnt),maximum_count=cnt[max(cnt)],pair_coefficients=[str(p(0)),str(p(1))],edge_preference=str(p(1)-p(0)),examples=[list(x) for x in sets if len(x)==max(cnt)][:3])
# Uniform chemical potential selects 7, while the second-order interaction selects
# seven-cliques. Since every nonedge adds positive energy, a lower bound over all
# 2^40 subsets suffices, without exhaustively enumerating larger occupancies.
f=Q(1,100000);b=Q(7,2250);e1=Q(3,5);e2=-Q(57,500);mu=e1*f+(e2+Q(13,2)*b)*f*f
best_gap=None
for k in range(41):
 if k==7:continue
 gap=b*f*f*Q((k-7)**2,2)
 tail=Q(k+7,2)*(2*f)**3/(3*(1-2*f))
 assert gap>tail
 best_gap=gap-tail if best_gap is None else min(best_gap,gap-tail)
gap=-Q(-2,225)*f*f
tail=7*(2*f)**3/(3*(1-2*f))
assert gap>tail
selection=dict(selected_occupancy=7,mu=float(mu),certified_f=float(f),excluded_other_occupancy_gap=float(best_gap),excluded_nonclique_gap=float(gap-tail))
print(json.dumps(dict(census=census,selection=selection),indent=2))
