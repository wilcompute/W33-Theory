#!/usr/bin/env python3
"""Exact prefix-run check of the leading strong-coupling winding-string hopping."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
def weight(n):
    all_=(1<<n)-1
    paths={0:Q(1)}
    for count in range(1,n+1):
        for subset in combinations(range(n),count):
            S=sum(1<<i for i in subset)
            R=(S&~(((S<<1)&all_)|(S>>(n-1)))).bit_count()
            paths[S]=sum(paths[S^(1<<i)] for i in subset)/(R or 1)
    return paths[all_]
for L in range(3,13):
    w=weight(L)
    exact=comb(2*L-2,L-1)
    assert w==exact
    print(L, w, w/(2**(L-1)))

def second_order(L, rows):
    """−second-order coefficient, with unit μ and centered on minimum norm."""
    count={}
    rows=set(rows)
    for x in range(L):
      for y in range(L):
       for z in range(L):
        pos=(x,y,z)
        for a,b in ((0,1),(0,2),(1,2)):
          pa=list(pos);pa[a]=(pa[a]+1)%L
          pb=list(pos);pb[b]=(pb[b]+1)%L
          edges=[(pos,a),(pa,b),(pb,a),(pos,b)]
          field=[int(d==0 and tuple(v[1:]) in rows) for v,d in edges]
          for sign in (1,-1):
            delta=[sign,sign,-sign,-sign]
            if any(abs(q+d)>1 for q,d in zip(field,delta)): continue
            dN=sum(2*q*d+1 for q,d in zip(field,delta))
            assert dN>0
            count[dN]=count.get(dN,0)+1
    return sum(Q(n,den) for den,n in count.items())
for L in [3,4,6,8]:
    base=second_order(L,[])
    one=second_order(L,[(0,0)])
    separated=second_order(L,[(0,0),(1,1)])
    adjacent=second_order(L,[(0,0),(1,0)])
    assert base==one==separated and base-adjacent==Q(L,2)
    print("second order L",L, "vacuum=isolated=separated",base,"adjacent excess",base-adjacent)
