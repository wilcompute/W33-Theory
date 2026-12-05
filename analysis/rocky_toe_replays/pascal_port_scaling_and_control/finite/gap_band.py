from collections import Counter
from itertools import product
from math import comb,factorial,log10
from fractions import Fraction as F
import json

def add(x,y):
 a,b=x;c,d=y
 return (a&~(c|d))|(c&~(a|b))|(b&d),(b&~(c|d))|(d&~(a|b))|(a&c)

def scale(x,k):return (0,0) if k==0 else x if k==1 else x[::-1]

def sums(vec):
 x=(0,0)
 for y in vec:x=add(x,y)
 return x

def calc(w,A):
 ids=[j for j,_ in w]; coeff=[a for _,a in w]
 rows=[[i for i,j in enumerate(ids) if r>>j&1] for r in A]
 assert all(not sum(coeff[i] for i in r)%3 for r in rows)
 G=[set() for _ in w]
 for r in rows:
  if len(r)==2:
   u,v=r;G[u].add(v);G[v].add(u)
 rest=set(range(64));cc=[]
 while rest:
  q=[min(rest)];rest.remove(q[0])
  for u in q:
   z=G[u]&rest;q+=sorted(z);rest-=z
  cc.append(sorted(q))
 assert len(cc)==8 and all(len(c)==8 and all(len(G[i])==4 and all(set(c)==G[i]|G[j] for j in G[i]) for i in c) for c in cc)
 hi=[r for r in rows if len(r)>2]
 C=[tuple(sum(1<<k for k,r in enumerate(hi) if i in r and coeff[i]==a) for a in (1,2)) for i in range(64)]
 centers=[sums(C[i] for i in c) for c in cc]
 def addconst(gs,a):return sums(scale(g,k) for g,k in zip(gs,a))
 def wt(s):return (s[0]|s[1]).bit_count()
 states=list(product(range(3),repeat=7))
 gU=40
 for a in states[1:]:
  z=wt(addconst(centers[1:],a));assert z
  gU=min(gU,z)
 hist=Counter();gN=7
 for f,c in enumerate(cc):
  edges=[(i,j) for i in range(8) for j in range(i+1,8) if c[j] in G[c[i]]]
  tails=[addconst(centers[:f]+centers[f+1:],a) for a in states]
  for a in states[1:]:
   a=(0,)+a
   e=sum(a[i]!=a[j] for i,j in edges)
   assert e>=4
   if e>=7:continue
   hist[e]+=1
   s=addconst([C[i] for i in c],a)
   gN=min(gN,e+min(wt(add(s,t)) for t in tails))
 assert gU>=7 and gN==7 and all(sum(i in r for r in rows)==7 for i in range(64))
 # Exact product of expected prefix-syndrome costs; Jensen supplies a coefficient bound.
 def c(n,k):return comb(n,k) if 0<=k<=n else 0
 types=Counter((sum(coeff[i]==1 for i in r),sum(coeff[i]==2 for i in r)) for r in rows)
 reciprocal=F(factorial(64));max_mean=F(0)
 for j in range(1,64):
  weighted=sum(m*c(a,u)*c(b,v)*c(64-a-b,j-u-v)
    for (a,b),m in types.items() for u in range(a+1) for v in range(b+1) if (u-v)%3)
  mean=F(weighted,c(64,j))
  reciprocal/=mean
  max_mean=max(max_mean,mean)
 upper=F(factorial(64),7**63)
 return dict(row_sizes=sorted(Counter(map(len,rows)).items()),signed_row_sizes=[[*k,m] for k,m in sorted(types.items())],
    low_nonuniform_patterns=dict(hist),uniform_excitation_min=gU,accessible_gap=7,
    max_expected_prefix_energy=float(max_mean),tagged_order64_coefficient_lower_log10=log10(reciprocal.numerator)-log10(reciprocal.denominator),
    tagged_order64_coefficient_upper_log10=log10(upper.numerator)-log10(upper.denominator))

def main():
 import sys
 from pathlib import Path
 base=Path(sys.argv[1]).resolve()
 sys.path.insert(0,str(base))
 from orbit_activation import table
 _,_,A,B=table()
 lines=(base/'min_weights.txt').read_text().splitlines()
 out={}
 for line,rows in zip(lines,(A,B)):
  w=[tuple(map(int,x.split(':'))) for x in line.split(';')[1].split()]
  out[line[0]]=calc(w,rows)
 for b in (F(1,4),F(1,2),F(3,4)):
  out[str(b)]=dict(per_site_h_over_delta=float(7*b/128),bandwidth_upper_over_delta=float(F(7,64)*b**64/(1-b)),
      eigenvector_leakage_upper=float(b*b/(128*(1-b)**2+b*b)))
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
