"""Exact Hilbert numerator and tetrahedral-composition identity."""
import math,json
from collections import Counter
out=[]
for s in range(1,101):
 r=2*s-1;n=r+2
 coeff=[(j+1)*(r-j) for j in range(r)]
 def c(i):return coeff[i] if 0<=i<r else 0
 prod=[c(i)-3*c(i-1)+3*c(i-2)-c(i-3) for i in range(r+3)]
 expected=[0]*(r+3);expected[0]=r;expected[1]=-n;expected[r+1]=n;expected[r+2]=-r
 assert prod==expected and sum(coeff)==math.comb(2*s+1,3)
 if s<=12:
  hist=Counter()
  for a in range(r):
   for b in range(r-a):
    for c0 in range(r-a-b):
     d=r-1-a-b-c0;hist[c0+d]+=1
  assert [hist[j] for j in range(r)]==coeff
  out.append(dict(spin=s,hilbert=coeff,pascal_row=2*s+1,charge_dimension=sum(coeff),stable_k=3*sum(coeff)))
print(json.dumps(dict(checks=100,explicit_tetrahedral_composition_checks=12,examples=out),indent=2))
