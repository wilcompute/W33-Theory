"""Analyze sector phase kernel and sixth-order sixer tunneling.
Bare hard-core Hamiltonian (not imposed extended gauge symmetry).
All paths between nearest sixers have nondegenerate intermediate energy."""
import itertools as it,numpy as np
from fractions import Fraction as F
from collections import Counter,defaultdict
from scipy.linalg import eigvalsh
from toe_20261211_native_sixer_sector_extension_hardcore import basis,Six,P,m,G,si,C,action,T
B=np.array(list(basis.values()),dtype=int)
# Identify phase character on each qutrit fiber.
classes=defaultdict(list)
for j in range(m):classes[tuple(B[:,j])].append(j)
print('distinct kernel characters',len(classes),'multiplicities',dict(Counter(map(len,classes.values()))))
# Group by omitted affine line.
allxy={x[:2] for x in P}
L=defaultdict(list)
for i,s in enumerate(Six):L[frozenset(allxy-{P[j][:2] for j in s})].append(i)
assert len(L)==12 and set(map(len,L.values()))=={6}
# Does each affine line support a 1D phase direction?
for line,idx in L.items():
 col=B[:,idx[0]]
 assert np.any(col)
 assert all(np.array_equal(B[:,j],col) or np.array_equal(B[:,j],-col%3) for j in idx)
 assert sum(np.array_equal(B[:,j],col) for j in idx)==3
print('kernel is one signed phase direction per affine line, with opposite characters each appearing three times')
assert len(classes)==24
# Any operator commuting with diagonal phase kernel has zero
# inter-fiber matrix blocks for unequal characters.
allowed=[(i,j) for i,j in T.edges if np.array_equal(B[:,i],B[:,j])]
print('minimum-order tunneling edges compatible with phase kernel',len(allowed),'of',len(T.edges))
# Bare selection H=-sum n+2 sum adjacent n_i n_j. Sixers ground -6.
adj=[sum(1<<j for j in G.neighbors(i)) for i in range(27)]
def en(mask):
 return -mask.bit_count()+sum((mask&adj[i]).bit_count() for i in range(27) if mask>>i&1)
def mask(s):return sum(1<<i for i in s)
def coeff(s,t):
 d=sorted(s^t);n=len(d);start=mask(s)
 assert n==6
 # dynamic sum over all 6! monotone flip orders.
 W={0:F(1)}
 for k in range(1,1<<n):
  z=start
  for i,j in enumerate(d):
   if k>>i&1:z^=1<<j
  value=sum(W[k^(1<<i)] for i in range(n) if k>>i&1)
  if k!=(1<<n)-1:
   gap=en(z)+6;assert gap>0;value/=gap
  W[k]=value
 return -W[(1<<n)-1]
# Group orbits of unordered nearest pairs and exact hopping.
unseen={tuple(sorted(e)) for e in T.edges};A=np.zeros((m,m));cnt=Counter()
while unseen:
 i,j=min(unseen)
 orb={tuple(sorted((si[action(g,Six[i])],si[action(g,Six[j])]))) for g in C}
 assert orb<=unseen
 c=coeff(Six[i],Six[j]);cnt[c]+=len(orb)
 for a,b in orb:A[a,b]=A[b,a]=float(c)
 unseen-=orb
assert all(np.isclose(A[i].sum(),A[0].sum()) for i in range(m))
ev=eigvalsh(A);print('exact sixth-order hopping coefficients and edge counts',[(str(x),v) for x,v in cnt.items()])
print('bare effective tunneling spectrum',[(float(x),int(np.sum(np.isclose(ev,x,rtol=0,atol=1e-9)))) for x in sorted(set(np.round(ev,9)))])
print('bare sixth-order ground splitting coefficient',ev[1]-ev[0])
# Lower-order corrections constant by transitive G; all paths
# changing sectors first enter at 6, no intermediate ground states.
# Perron-Frobenius on connected negative hopping graph selects
# uniform finite-size ground at small transverse field, not SSB.
assert ev[1]>ev[0]+1e-9
print('PASS signed affine-line phase module and exact bare tunneling; phase-symmetric dynamics differs from bare flips')
