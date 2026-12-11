"""Exact rational cubic lift and tree-level D-flat obstruction for
quintic C5 monad. Holomorphic coefficients up to common scale,
not physically normalized masses."""
from fractions import Fraction as F
from math import gcd,lcm
import itertools as it,numpy as np,sympy as sp
from toe_20261211_quintic_c5_mirror_free_cubic_monad import Q,T,ix,b,c,coef,var,mon,weight,red,add,unit,p
D={};rows=[]
def addrow(v):
 v={i:F(a) for i,a in v.items() if a}
 while v:
  i=min(v);a=v[i];w=D.get(i)
  if w is None:D[i]={j:b/a for j,b in v.items()};return
  for j,b in w.items():
   q=v.get(j,0)-a*b
   if q:v[j]=q
   elif j in v:del v[j]
for t in it.combinations_with_replacement(range(3),2):
 for i,bi in enumerate(b):
  for a in mon(5):
   if (weight(a)+bi+sum(c[j] for j in t))%5:continue
   v={}
   for j in range(3):
    for m,s in red(add(a,unit(5,var[j,i]))):
     idx=ix[(m,tuple(sorted(t+(j,))))];v[idx]=v.get(idx,0)+s*int(coef[j,i])
   rows.append(v);addrow(v)
assert len(D)==409
q=[F(0)]*len(T);free=next(i for i in range(len(T)) if i not in D);q[free]=F(1)
for i,w in sorted(D.items(),reverse=True):q[i]=-sum(a*q[j] for j,a in w.items() if i!=j)
assert all(sum(a*q[i] for i,a in row.items())==0 for row in rows)
Y={}
for m in it.combinations_with_replacement(range(3),3):
 a=tuple(sum(Q[i][0][j] for i in m) for j in range(5));t=tuple(sorted(Q[i][1][0] for i in m));Y[m]=sum(s*q[ix[(u,t)]] for u,s in red(a))
l=lcm(*(v.denominator for v in Y.values()));v=[int(a*l) for a in Y.values()];g=gcd(*v);v=[a//g for a in v]
assert len(v)==10 and all(v)
print('primitive integer cubic tensor in lexicographic symmetric triple order',v)
# Exact rational coefficients; normalize by largest magnitude purely
# for readability. No physical kinetic normalization.
print('relative coefficients', [float(F(a,max(map(abs,v)))) for a in v])
x=sp.symbols('f0:3')
# Cubic polynomial includes combinatorial multiplicities of ordered triples.
poly=sum(Y[tuple(sorted(t))]*sp.prod(x[i] for i in t) for t in it.product(range(3),repeat=3))
# Smoothness mod101 of primitive integer cubic (if coefficient
# denominator normalization nonzero). Test projective charts.
f=sum(dict(zip(Y,v))[tuple(sorted(t))]*sp.prod(x[i] for i in t) for t in it.product(range(3),repeat=3))
partials=[sp.diff(f,t) for t in x];smooth=True
for t in x:
 G=sp.groebner([a.subs(t,1) for a in partials],*[a for a in x if a!=t],modulus=p)
 smooth &= list(G)==[1]
print('family ternary cubic smoothness mod101',smooth)
# Actual Standard Model singlet census in native E6 weight basis.
from toe_20261211_native_e8_holonomy_sm_weights import W,charges,Y as hyper
w=W[:,3:];sm=(w[:,0]==w[:,1])&(w[:,1]==w[:,2])&(w[:,3]==w[:,4])&(w@hyper==0)
assert sorted(charges[sm])==[1,4]
# All 27 singlets have positive U(1)_psi charges, three copies each.
# Visible bundle moduli E6 singlets; tree-level D-term with zero FI
# cannot vanish along any nonzero VEV preserving standard SM if
# only these charged fields condense. Positive definite metric in
# each charge sector near origin; do not claim global Kähler metric.
print('SM-neutral 27 weights, U1_psi charges',charges[sm].tolist())
print('canonical quadratic D_psi = sum |nu^c_i|² + 4 sum |S_i|²; zero only at origin')
# Thus full-rank vector masses at formal singlet direction do not
# furnish a SUSY vacuum. A conjugate singlet could cancel D at
# quadratic level, but is absent in this mirror-free bulk model.
print('PASS exact rational cubic and restricted tree-level D-flat no-go; no FI, extra charged states or SUSY-breaking completion studied')
