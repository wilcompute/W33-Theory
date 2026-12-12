"""Resolve actual triple Majorana spectral weight by D5 x SU2 characters.
Exact diagonal contractions in Nambu basis, and certified resolvent trace intervals."""
import json
from itertools import combinations,product
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
from toe_20261212_three_majorana_gram import gram4
from toe_20261212_three_insertion_poles import rs
def parity(z):return (-1)**sum(a>b for i,a in enumerate(z) for b in z[i+1:])
def run(root):
 Q=gram4();den=3680*8
 idx=[i for i in range(32) if i.bit_count()%2==0]
 # Basis sqrt(2)*c_i, sqrt(2)*c_i^dagger; wedge transform coefficients
 # carry common denominator sqrt(2)^p. Weight order D5 then spin.
 W=[]
 for cr in (False,True):
  for s in (1,-1):
   for m in idx:
    w=tuple(1-2*(m>>j&1) for j in range(5))+(s,)
    W.append(tuple(v if cr else -v for v in w))
 opts=[((i%32,1),((i%32)+32,1j if i<32 else -1j)) for i in range(64)]
 def gram(a,b):
  if a==b:return 3680
  if len(set(a)&set(b))!=1:return 0
  k=tuple(sorted(set(a)^set(b)))
  return -parity(a+b)*Q.get(k,0)
 ct=Counter();norms=Counter()
 for J in combinations(range(64),3):
  c=defaultdict(complex)
  for v in product(*(opts[j] for j in J)):
   z=tuple(a for a,_ in v)
   if len(set(z))<3:continue
   c[tuple(sorted(z))]+=parity(z)*v[0][1]*v[1][1]*v[2][1]
  d=sum(u.conjugate()*v*gram(a,b) for a,u in c.items() for b,v in c.items())
  assert d.imag==0 and d.real==round(d.real) and d.real>=0
  d=int(d.real);norms[d]+=1;ct[tuple(map(sum,zip(*(W[j] for j in J))))]+=d
 assert sum(ct.values())==den*41664
 for w in W:ct[w]+=den
 # Weighted trace on every irreducible is proportional to Weyl character.
 # RS output gives trace divided by dimension, in numerator units.
 coeff=rs(ct,(0,)*6,'D')
 rho=(8,6,4,2,0)
 def dim(w):
  a=[x+y for x,y in zip(w,rho)]
  d=F(w[-1]+1)
  for i,j in combinations(range(5),2):d*=F(a[i]*a[i]-a[j]*a[j],rho[i]*rho[i]-rho[j]*rho[j])
  assert d.denominator==1 and d>0;return int(d)
 data=json.loads((root/'data/toe_20261212_three_insertion_poles_results.json').read_text(encoding='utf-8-sig'))['rows']
 poles=defaultdict(set)
 for row in data:poles[tuple(row['D5'])].add(F(row['gap']))
 out=[]
 for w,m in sorted(coeff.items()):
  if not m:continue
  assert w in poles,(w,m)
  tr=F(m*dim(w),den);a,b=min(poles[w]),max(poles[w])
  out.append(dict(weight=w,dimension=dim(w),static_trace=str(tr),possible_poles=list(map(str,sorted(poles[w]))),resolvent_trace_interval=[str(tr/b),str(tr/a)],exact=a==b))
 assert sum(F(x['static_trace']) for x in out)==41728
 exact=sum(F(x['static_trace']) for x in out if x['exact'])
 interval=[sum(F(x['resolvent_trace_interval'][i]) for x in out) for i in (0,1)]
 return dict(rows=out,nonzero_irreps=len(out),single_pole_irreps=sum(x['exact'] for x in out),exactly_resolved_static_trace=str(exact),
  static_total=41728,resolvent_trace_interval=list(map(str,interval)),resolvent_trace_numeric=list(map(float,interval)),
  diagonal_norm_histogram=dict(norms),scope='actual strong-bath D5 x SU2 trace resolution, unique-pole blocks exact; full off-diagonal multipole resolvent and H6 not yet constructed')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
