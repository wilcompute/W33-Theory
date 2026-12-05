"""Exact shortest two-letter deletion-deck collision and SU(2) loop witness."""
from itertools import product, combinations
from fractions import Fraction as F
from collections import defaultdict, Counter
import json

def canonical(w): return min(w[i:]+w[:i] for i in range(len(w))) if w else ""
def deck(w):
    return tuple(tuple(sorted(Counter(canonical("".join(w[i] for i in I))
                        for I in combinations(range(len(w)), k)).items()))
                 for k in range(1,len(w)))
def find(n):
    ds=defaultdict(set)
    for w in map("".join,product("AB",repeat=n)):ds[(w.count("A"),deck(w))].add(canonical(w))
    return sorted(sorted(x) for x in ds.values() if len(x)>1)
assert [find(n) for n in range(1,5)]==[[],[],[],[["AABB","ABAB"]]]

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(u,v):return [u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
def mul(a,b):
    r,*u=a;s,*v=b
    return (r*s-dot(u,v),*(r*y+s*x+z for x,y,z in zip(u,v,cross(u,v))))
def inv(a): return (a[0],*(-x for x in a[1:]))
def reduce_word(w,ab):
    h=(F(1),F(0),F(0),F(0))
    for a in w:h=mul(h,ab[a])
    return h
def ratrot(u):return (1-u*u)/(1+u*u),2*u/(1+u*u)
checked=0
for u,v,t in product([F(i,5) for i in range(-4,5)],repeat=3):
    ca,sa=ratrot(u);cb,sb=ratrot(v); d,p=ratrot(t)
    A=(ca,sa,0,0);B=(cb,sb*d,sb*p,0);ab={"A":A,"B":B}
    L,R=reduce_word("AABB",ab),reduce_word("ABAB",ab)
    diff=2*sa*sa*sb*sb*(1-d*d)
    assert L[0]-R[0]==diff
    C=mul(mul(A,B),mul(inv(A),inv(B))); echo=mul(L,inv(R))
    assert echo==mul(mul(A,C),inv(A))
    assert echo[0]==1-diff
    assert all(reduce_word(w,ab)[0]==reduce_word(canonical(w),ab)[0]
               for w in ("AABB","ABAB","BAAB","AA","ABA","AAB","BA"))
    checked+=1
A=(F(4,5),F(3,5),0,0); B=(F(12,13),0,F(5,13),0)
L=reduce_word("AABB",{"A":A,"B":B});R=reduce_word("ABAB",{"A":A,"B":B})
print(json.dumps(dict(shortest_length=4,shortest_words=find(4),exact_tests=checked,
                      trace_AABB=str(L[0]),trace_ABAB=str(R[0]),
                      trace_difference=str(L[0]-R[0]),trace_echo=str(mul(L,inv(R))[0])),indent=2))
