from fractions import Fraction
from math import comb
for L,ex in ((6,74),(8,194),(10,402),(12,722)):
    N=L*L//2
    candidates=[(n-2*(k-1),n,k) for n in range(L*N,L*N+2*L+1)
                for k in range(1,n//L+1)]
    assert min(candidates)==(ex,L*N,N)
    assert [a for a in candidates if a[0]==ex]==[(ex,L*N,N)]
    print(L,ex,Fraction(comb(2*L-2,L-1),2**(L-1)))
