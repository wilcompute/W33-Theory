"""Independently verify the grid witness, sign splits, and rank formulas."""
from itertools import product
from math import prod
def span(v):
    s={0}
    for a in v: s|={x^a for x in s}
    return s
def split(w,D):
    return [(a,w-a) for a in range((w+1)//2,w)
            if (w-a)+(a-1)//2>=D and a+(w-a-1)//2>=D]
assert split(11,7)==[(6,5),(7,4)]
A=span([1,2,4]); B=span([1,8,16])
C=[span([1,x,y]) for x,y in product((2,4,6),(8,16,24))]
assert len({tuple(sorted(t)) for t in C})==9
adj=lambda U,V: len(U&V)==4
assert all(adj(A,t) and adj(B,t) and sum(adj(t,q) for q in C)==4 for t in C)
for m,n,weight,lb in ((3,1395,30,12),(4,200787,270,27)):
    numer=prod(2**(2*m-i)-1 for i in range(m))
    denom=prod(2**(m-i)-1 for i in range(m))
    assert numer//denom==n
    assert prod(2**i+1 for i in range(m))==weight
    assert lb==(12 if m==3 else 2**(m+1)-5)
    print(f'ambient={2*m}, carriers={n}, distance in [{lb},{weight}]')
