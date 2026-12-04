"""Two exact examples of scalar spurious zeros in the square subgroup."""
from collections import Counter
from itertools import product
import sympy as s
x=s.Symbol("x")
for n in (3,5):
    p=(1,2)+(0,)*(n-2)
    assert s.Poly(x**n+sum(b*x**i for i,b in enumerate(p)),x,modulus=3).is_irreducible
    o=(0,)*n; one=(1,)+(0,)*(n-1)
    def add(a,b):return tuple((c+d)%3 for c,d in zip(a,b))
    def sc(a,k):return tuple(c*k%3 for c in a)
    def m(a,b):
        out=[0]*(2*n-1)
        for i,c in enumerate(a):
            for j,d in enumerate(b):out[i+j]+=c*d
        for j in range(2*n-2,n-1,-1):out[j-n]-=out[j];out[j-n+1]+=out[j]
        return tuple(c%3 for c in out[:n])
    def power(a,k):
        r=one
        while k:
            if k&1:r=m(r,a)
            a=m(a,a);k//=2
        return r
    Q=3**n
    T={m(a,a) for a in product(range(3),repeat=n) if a!=o}
    assert len(T)==(Q-1)//2
    values=Counter(add(sc(one,2),sc(add(a,power(a,Q-2)),-1)) for a in T)
    counts=[]
    for t in (0,1):
        N=0
        for a,b in product(values,repeat=2):
            # f=la+lb+lc+t*(la*lb+la*lc+lb*lc+la*lb*lc)
            bias=add(add(a,b),sc(m(a,b),t))
            coef=add(one,sc(add(add(a,b),m(a,b)),t))
            if coef==o:mult=len(T) if bias==o else 0
            else:mult=values[sc(m(bias,power(coef,Q-2)),-1)]
            N+=values[a]*values[b]*mult
        assert N>1
        counts.append(N-1)
    print("side",len(T),"nonhomogeneous zero counts Laplacian / modified:",counts)
