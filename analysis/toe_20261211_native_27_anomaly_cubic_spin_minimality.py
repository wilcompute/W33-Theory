"""Exact anomaly and cubic-selection census in actual native E8 27.
Minimal Spin16 spinorial representation by Weyl dimension monotonicity.
Does not create a physical chiral family or normalized Yukawas."""
import numpy as np,itertools as it
from fractions import Fraction as F
from collections import Counter
from toe_20261211_native_e8_holonomy_sm_weights import W,charges,Y
# Doubled weights on last5; Y numerators denominator12.
for q in [1,-2,4]:
 w=W[charges==q,3:];y=w@Y;c=w@np.array([1,1,-2,0,0]);s=w@np.array([0,0,0,1,-1])
 anomalies=[int(sum(y)),int(sum(y**3)),int(sum(c**3)),int(sum(c*c*y)),int(sum(s*s*y))]
 assert anomalies==[0]*5
 doublets=sum(abs(s)==2) if False else sum(s!=0)//2
 assert doublets%2==0
 print('D5 charge',q,'dimension',len(w),'[Y,Y³,C³,C²Y,S²Y] numerators',anomalies,'weak doublets',doublets)
# Projection onto E6 perpendicular to A2, multiply by3.
V=W.copy()*3;V[:,:3]=W[:,:3].sum(1)[:,None]
triples=[t for t in it.combinations(range(27),3) if not np.any(V[list(t)].sum(0))]
types=Counter(tuple(sorted(charges[list(t)])) for t in triples)
assert len(triples)==45 and types=={(-2,1,1):40,(-2,-2,4):5}
print('E6 cubic weight support',types)
# singlet VEV induces five disjoint pairings of the vector10.
sing=int(np.flatnonzero(charges==4)[0]);pairs=[tuple(i for i in t if i!=sing) for t in triples if sing in t]
assert sorted(i for t in pairs for i in t)==sorted(np.flatnonzero(charges==-2))
print('singlet Yukawa support is a perfect matching of ten vector weights; rank10 if all five coefficients nonzero')
# D8 Weyl dimension exact. Smallest spinorial irrep by monotonicity
# of Weyl factors in Dynkin labels. Odd spin Dynkin-label sum required
# for central -1 to act nontrivially.
rho=[F(7-i) for i in range(8)]
positive=[tuple(np.eye(8,dtype=int)[i]+s*np.eye(8,dtype=int)[j]) for i,j in it.combinations(range(8),2) for s in [-1,1]]
weights=[[F(int(i<j)) for i in range(8)] for j in range(1,7)]+[[F(1,2)]*7+[F(-1,2)],[F(1,2)]*8]
dims=[]
for l in weights:
 d=F(1)
 for a in positive:
  d*=sum((x+y)*int(z) for x,y,z in zip(l,rho,a))/sum(x*int(z) for x,z in zip(rho,a))
 dims.append(int(d));assert d.denominator==1
assert dims==[16,120,560,1820,4368,8008,128,128]
print('D8 fundamental irrep dimensions',dims,'minimum nontrivial central-sign irrep128 by Weyl monotonicity')
print('PASS conditional minimal spinor, anomaly-free selected 16, and cubic support; full E8 still vectorlike')
