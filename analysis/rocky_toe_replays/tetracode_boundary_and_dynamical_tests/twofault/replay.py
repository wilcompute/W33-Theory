"""Replay minimum-weight decoding and exact e=1,t<=2 puncture coverage."""
from itertools import combinations, product
from math import comb
from functools import lru_cache

@lru_cache(None)
def costs(word):
    # -1 marks a known erasure. Output minimum Hamming distance for
    # each of the three logical cosets, on the observed coordinates.
    if len(word)==1:
        return tuple(int(word[0] not in (-1,s)) for s in range(3))
    n=len(word)//3
    C=[costs(word[j*n:(j+1)*n]) for j in range(3)]
    return tuple(min(sum(C[j][(a+j*s)%3] for j in range(3))
                     for a in range(3)) for s in range(3))

dist=[costs((0,)*(3**ell))[1] for ell in (1,2,3)]
assert dist==[2,4,8]
print("Coset distances at levels 1,2,3:",dist)

# By linearity subtract the transmitted valid word. A shift by a valid
# word translates all three cosets and leaves every mismatch unchanged.
checks=0
for e in range(27):
    S=[i for i in range(27) if i!=e]
    for t in range(3):
        for pos in combinations(S,t):
            for values in product((1,2),repeat=t):
                w=[0]*27;w[e]=-1
                for i,v in zip(pos,values):w[i]=v
                d=costs(tuple(w))
                assert d[0]<=t and min(d[1:])>2
                checks+=1
assert checks==27*sum(comb(26,t)*2**t for t in range(3))
print("Single-word punctured patterns checked:",checks)
print("Joint Bell substitution patterns by factorization:",
      27*sum(comb(26,t)*8**t for t in range(3)))

# Abstract fault accounting: one entry is the raw preparation, followed
# by the two complete measurement sweeps. If raw faults occurred, the
# first fault-free full sweep resets a passing resource to its ideal
# stabilizer coset. Later faults can add at most one data error per
# fault, modulo Bell stabilizers. If raw is clean no reset is needed.
num=0
for raw,*sweeps in product(range(3),repeat=3):
    if raw+sum(sweeps)>2:continue
    if raw: assert 0 in sweeps
    worst=sum(sweeps[sweeps.index(0)+1:]) if raw else sum(sweeps)
    assert worst<=2
    num+=1
print("Exact abstract allocations of up to two preparation faults:",num)

# Uniform cat X error is a measured Pauli check; every vector of two-
# site or larger X spread must be seen by a fault-free parity round.
for n in range(2,8):
    for x in product(range(3),repeat=n):
        assert all((x[i+1]-x[i])%3==0 for i in range(n-1))==(len(set(x))==1)
print("Exact adjacent cat-parity kernel check through length seven")
