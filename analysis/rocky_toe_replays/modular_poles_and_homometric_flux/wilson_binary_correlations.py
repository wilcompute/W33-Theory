#!/usr/bin/env python3
"""Exact full periodic moments for two balanced 4x4 sign masks."""
from itertools import combinations, product
V=list(product(range(4),repeat=2))
def corr(mask, shifts):
    def s(x,y):
        return 1 if (mask>>(4*(y%4)+(x%4)))&1 else -1
    return sum(prod(s(x+i,y+j) for i,j in shifts) for x,y in V)
def prod(vals):
    ans=1
    for x in vals:
        ans*=x
    return ans
A,B=4590,5355
# Global shift by two lies along one of the two axes; row-major orientation here.
for m in (A,B):
    assert corr(m,[(0,0)])==0
anti=[d for d in [(2,0),(0,2)] if all(corr(m,[(0,0),d])==-16 for m in (A,B))]
assert anti
checked=0
for n in [1,2,3]:
    for s in combinations(V,n):
        assert corr(A,s)==corr(B,s)
        checked+=1
block=[(0,0),(0,1),(1,0),(1,1)]
values=[corr(m,block) for m in (A,B)]
assert values==[16,-16]
print("identical binary moments through order 3:",checked)
print("half-period sign flip:",anti,"; block parity sums:",values)
