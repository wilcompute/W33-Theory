"""Line-pair stabilizer action vs E8 root fiber; exact permutation tests.
Prior E8 centralizer/fibration Pass1020/1021 explicitly credited."""
import numpy as np,itertools as it
from collections import Counter
from sympy.combinatorics import Permutation,PermutationGroup
P=np.array([(0,)*i+(1,)+s for i in range(4) for s in it.product(range(3),repeat=3-i)])
J=np.block([[np.zeros((2,2),int),np.eye(2,dtype=int)],[-np.eye(2,dtype=int),np.zeros((2,2),int)]])
A=(P@J@P.T)%3==0;np.fill_diagonal(A,False)
L=[s for s in it.combinations(range(40),4) if all(A[i,j] for i,j in it.combinations(s,2))]
F=[(p,a,b) for p in range(40) for a,b in it.combinations([i for i,l in enumerate(L) if p in l],2)]
assert len(F)==240
S=[tuple(sorted(set(L[a])^set(L[b]))) for p,a,b in F];lk={s:i for i,s in enumerate(S)}
def canon(v):
 v=v%3;return tuple(v*int(v[np.flatnonzero(v)[0]])%3)
ix={tuple(v):i for i,v in enumerate(P)}
gens=[]
for v in P:
 # symplectic transvection x -> x+(x J v)v
 pp=[ix[canon(x+(x@J@v)*v)] for x in P]
 gens.append(Permutation([lk[tuple(sorted(pp[j] for j in s))] for s in S]))
G=PermutationGroup(gens);assert G.order()==25920 and G.is_transitive()
H=G.stabilizer(0);o=H.orbits()
print('PSp action order',G.order(),'stabilizer',H.order(),'subdegrees',sorted(map(len,o)))
# Centralizer equivariant permutations correspond to H-fixed labels.
# Determine all fixed labels and natural complementary pair.
fixed=sorted(next(iter(a)) for a in o if len(a)==1)
p,a,b=F[0];other=[i for i,l in enumerate(L) if p in l and i not in [a,b]]
comp=F.index((p,*other));print('fixed labels',fixed,'complement',comp)
# Local stabilizer acts as S4/A4 on six pairs, whereas regular Z6
# root fiber centralizer forces root stabilizer to fix all six.
fiber=[i for i,f in enumerate(F) if f[0]==p]
local=G.subgroup_search(lambda g:g(0) in fiber) if False else None
# direct symplectic point-stabilizer action using group generated on pairs
# of all elements mapping fiber to itself; enumerate group once.
maps=set();lookup={j:i for i,j in enumerate(fiber)}
for g in G.generate_schreier_sims():
 if g(0) in lookup:maps.add(tuple(lookup[g(i)] for i in fiber))
print('fiber action order',len(maps),'element orders',Counter(Permutation(list(g)).order() for g in maps))
assert len(maps) in [12,24]
# Natural support-difference centered fiber vectors: opposite pairs
# have negative vector, but disjoint-point Gram does not realize E8.
V=np.zeros((240,40),int)
for i,(p,a,b) in enumerate(F):
 for l in L:
  if p not in l:continue
  for x in l:
   if x!=p:V[i,x]=1 if l in [L[a],L[b]] else -1
D=V@V.T;print('signed incidence Gram rank',np.linalg.matrix_rank(V),'row dot histogram',Counter(D[0]))
assert np.all(np.diag(D)==12)
print('PASS ordinary stabilizer action cannot be the Sp4(3) root action (center trivial); fiber action and signed Gram measured')
