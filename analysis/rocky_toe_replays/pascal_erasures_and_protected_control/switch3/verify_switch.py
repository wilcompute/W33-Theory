"""Stage-distance-preserving ternary Pascal-code switch, exact replay."""
from collections import Counter
from itertools import combinations, product
from heapq import heappop, heappush
from math import gcd
from pathlib import Path
import json

def subspace(b):
    u=[0]
    for x in b:
        if x in u:return None
        u.extend([y^x for y in u])
    return sum(1<<x for x in u)

def vectors(mask):
    while mask:
        t=mask&-mask
        yield t.bit_length()-1
        mask^=t

def x2(x):
    y=x<<1
    return y^67 if y&64 else y

A,U=(sorted({v for b in combinations(range(1,64),r) if (v:=subspace(b)) is not None}) for r in (2,3))
B=sorted(sum(1<<a for a in range(64) if all((a&b).bit_count()%2==0 for b in vectors(v))) for v in A)
assert [len(A),len(U),len(B)]==[651,1395,651]
idx={u:i for i,u in enumerate(U)}
G=[idx[sum(1<<x2(a) for a in vectors(u))] for u in U]
lower=[sum(1<<j for j,w in enumerate(A) if w&u==w) for u in U]
upper=[sum(1<<j for j,w in enumerate(B) if w&u==u) for u in U]
assert all(len(set(C))==len(U) and {x.bit_count() for x in C}=={7} for C in (lower,upper))
# Consequently any pair of columns is linearly independent in each GF(3) parity matrix.
# The immutable layout contact graph is built from 2-space stars.
stars=[[] for _ in A]
for i,col in enumerate(lower):
    for r in vectors(col):stars[r].append(i)
adj=[sorted({j for r in vectors(col) for j in stars[r]}-{i}) for i,col in enumerate(lower)]
assert {len(a) for a in adj}=={98}
cycles=[];seen=set()
for i in range(len(U)):
    if i in seen:continue
    c=[]
    while i not in seen:
        c.append(i);seen.add(i);i=G[i]
    assert i==c[0]
    cycles.append(c)
assert Counter(map(len,cycles))=={63:22,9:1}

# Optimize within a restricted family: factor each orbit's rotation into
# cyclic powers. A transposition of coordinates at graph distance d takes
# 2d-1 fixed contact swaps by a palindromic shortest-path route.
def shortest(s,t=None):
    parents={s:None};depth={s:0};q=[s]
    for i in q:
        if t in parents:break
        for j in adj[i]:
            if j not in parents:
                parents[j]=i;depth[j]=depth[i]+1;q.append(j)
    return parents,depth

def power_plan(c):
    _,depth=shortest(c[0]); n=len(c)
    costs={r:(n-gcd(n,r))*(2*depth[c[r]]-1) for r in range(1,n)}
    assert costs[1]>0
    best={0:0}; prev={};q=[(0,0)]
    while q:
        cost,x=heappop(q)
        if cost!=best[x]:continue
        if x==1:break
        for r,v in costs.items():
            z=(x+r)%n
            if cost+v<best.get(z,10**9):
                best[z]=cost+v;prev[z]=(x,r);heappush(q,(best[z],z))
    x=1;p=[]
    while x:
        x,r=prev[x];p.append(r)
    return p,costs[1],best[1]

route=[]; distances=Counter(); plans=[]
for c in cycles:
    n=len(c); p,old,new=power_plan(c); plans.append([n,p,old,new]); first=len(route)
    for r in p:
        seen=set()
        for i in range(n):
            if i in seen:continue
            cyc=[]
            while i not in seen:
                seen.add(i);cyc.append(c[i]);i=(i+r)%n
            for s,t in reversed(list(zip(cyc,cyc[1:]))):
                parents,_=shortest(s,t);pp=[t]
                while pp[-1]!=s:pp.append(parents[pp[-1]])
                e=list(zip(pp,pp[1:]))
                distances[len(e)]+=1
                route.extend(e+e[-2::-1] if len(e)>1 else e)
    assert len(route)-first==new
assert sum(p[-2] for p in plans)==5124
pos=list(range(len(U)))
for a,b in route:
    assert (U[a]&U[b]).bit_count()==4
    # Current stabilizers are the original stabilizers conjugated by pos.
    # Each old check family detects the difference operator at (a,b).
    assert lower[pos[a]]!=lower[pos[b]] and upper[pos[a]]!=upper[pos[b]]
    pos[a],pos[b]=pos[b],pos[a]
assert all(pos[j]==i for i,j in enumerate(G))

# A stronger native factorization: multiplication by x in F_64 is
# a six-bit cyclic coordinate rotation followed by one binary shear.
# Both coordinate exchanges and the shear are rank-one updates over F_2.
def bit_swap(x,a,b):
    return x^(((x>>a^x>>b)&1)*((1<<a)|(1<<b)))
maps=[lambda x,b=b:bit_swap(x,0,b) for b in range(1,6)]
maps.append(lambda x:x^((x&1)<<1))
for x in range(64):
    y=x
    for f in maps:y=f(y)
    assert y==x2(x)
def rank3(bits):
    piv={}
    for a,b in bits:
        while a|b:
            bit=1<<((a|b).bit_length()-1)
            if bit not in piv:
                piv[bit]=(a,b) if a&bit else (b,a)
                break
            c,d=piv[bit]
            if a&bit:c,d=d,c
            a,b=(a&~(c|d))|(c&~(a|b))|(b&d),(b&~(c|d))|(d&~(a|b))|(a&c)
    return len(piv)

layers=[]
pos=list(range(len(U)))
for f in maps:
    assert all(f(f(x))==x for x in range(64))
    assert len({f(x)^x for x in range(64)})==2
    perm=[idx[sum(1<<f(x) for x in vectors(u))] for u in U]
    layer=[(i,j) for i,j in enumerate(perm) if i<j]
    assert len(layer)==560 and len({i for e in layer for i in e})==1120
    for a,b in layer:
        assert perm[b]==a and (U[a]&U[b]).bit_count()==4
        assert lower[pos[a]]!=lower[pos[b]] and upper[pos[a]]!=upper[pos[b]]
        pos[a],pos[b]=pos[b],pos[a]
    layers.append(layer)
assert all(pos[j]==i for i,j in enumerate(G))
assert sum(len(v) for v in layers)==3360

assert (rank3((x,0) for x in lower),rank3((x,0) for x in upper))==(589,589)
anti=[]
for layer in layers:
    r,s=(rank3((C[a]&~C[b], C[b]&~C[a]) for a,b in layer) for C in (lower,upper))
    anti.append([r,s,len(layer)-r-s])
assert all(x==anti[0] for x in anti)

# Every nontrivial involution in GL(6,2) has nilpotent difference
# N with N^2=0 and rank 1, 2, or 3. One Jordan representative each.
involutions=[]
for k in (1,2,3):
    def f(x):return x^((x&((1<<k)-1))<<3)
    perm=[idx[sum(1<<f(x) for x in vectors(u))] for u in U]
    layer=[(i,j) for i,j in enumerate(perm) if i<j]
    r,s=(rank3((C[a]&~C[b], C[b]&~C[a]) for a,b in layer) for C in (lower,upper))
    involutions.append([k,len(layer),r,s,len(layer)-r-s])
assert involutions[0][2:]==anti[0]

# The weight-64 paired port from the previous pass is not a fixed spectator.
d=dict(tuple(map(int,s.split(':'))) for s in Path(__file__).with_name('witness.txt').read_text().split())
hist=[]; hist_word=d
for _ in range(63):
    hist.append(sum(d[i]*hist_word.get(i,0) for i in d)%3)
    hist_word={G[i]:a for i,a in hist_word.items()}
for C in (lower,upper):
    syn=[0]*651
    for i,a in d.items():
        for j in vectors(C[i]):syn[j]+=a
    assert all(x%3==0 for x in syn)
assert len(d)==64 and hist[0:2]==[1,0]
period=next(k for k in range(1,64) if hist[k:]+hist[:k]==hist)
assert period==63
# Explicit qutrit SWAP operator identity on nine computational states, in Z[omega].
for u,v in product(range(3),repeat=2):
    cnt={}
    for a,b in product(range(3),repeat=2):
        # (X^a Z^b) \otimes (X^a Z^b)^dagger
        out=((u+a)%3,(v-a)%3)
        c=cnt.setdefault(out,[0,0,0]);c[b*(u-v+a)%3]+=1
    for out,c in cnt.items():
        assert (c==[3,0,0]) if out==(v,u) else (c==[1,1,1])
print(json.dumps(dict(transpositions=3360,parallel_unitary_swap_layers=6,transvection_odd_homology=anti[0],linear_involution_classes=involutions,power_factored_route=len(route),unoptimized=5124,orbit_plans=plans,distance_hist=distances,logical_order=period,port_pairings=hist,
                      gauge_switch_checks_per_step=2,possible_outcomes_per_step=9,lower_bound_distance=3,
                      global_singer_not_single_port_swap=True),indent=2))
