"""Rank-five projective Wilson power-cocycle obstruction within strictly
positive separated equivariant quintic monads. Exhaustive degree census
for c1=0, c2=10H², cover index -75. Not all possible bundles."""
from collections import Counter
from itertools import product
def part(n,lo=1):
 if n==0:yield ()
 for k in range(lo,n+1):
  for q in part(n-k,k):yield (k,)+q
# Equivariance of O(n) blocks under C5² projective action:
# n not divisible5 requires rank multiple5 (Heisenberg irrep).
# n divisible5 permits ordinary characters. A triangular degree
# filtration of B,C suffices for necessity; no mixing assumption.
out=[]
for S in range(1,21):
 P=[x for x in part(S) if all(k%5==0 or m%5==0 for k,m in Counter(x).items())]
 for b in P:
  for c in P:
   if len(b)-len(c)!=5 or max(b)>=min(c):continue
   if sum(k*k for k in c)-sum(k*k for k in b)!=20:continue
   if sum(k**3 for k in c)-sum(k**3 for k in b)!=90:continue
   out.append((b,c))
# S<=20 since sum c²-sum b² >= (min c-max b)S >= S.
assert out==[((1,)*5+(2,)*5,(3,)*5)]
print('unique strictly separated positive equivariant degree pattern',out)
# Honest lifts of rank-five blocks with n=1,2,3 use irreducible
# projective clock/shift with commutator compensating O(n).
# For canonical generators of order5, det clock=det shift=1;
# character twists multiply det by chi^5=1. Determinant O(15)
# cancels between B,C. Offdiagonal degree mixing does not affect det.
for n in [1,2,3,4]:
 assert sum(n*j for j in range(5))%5==0
for k in range(5):assert 5*k%5==0
# For PSU5 structure factor lift, central power obstruction
# of an honest U5 lift equals Bockstein of determinant character.
# Our entire positive separated equivariant degree class has
# determinant trivial, so cannot realize nontrivial power cocycle.
# Stable bundles have only scalar automorphisms; twisting an honest
# lift by flat character leaves determinant unchanged. This cannot
# be fixed by changing the chosen lift of the same bundle.
print('power-cocycle escape requires different degree class, nonpositive/nonseparated monad, or different bundle construction')
print('PASS exact bounded-by-Chern degree census; no claim excluding all PSU5 bundles or simultaneous up/down rank')
