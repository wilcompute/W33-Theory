"""Rational intensive zero-temperature bounds. No stochastic inputs."""
import itertools as it,numpy as np,json,math
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
p=Path(__file__).resolve().parent
# Identical tree to the reciprocal vacuum assembly benchmark.
BASE = np.array([[int(sum(x*y for x,y in zip(a,b)) % 2 == 0)
                  for b in it.product(range(2), repeat=3) if any(b)]
                 for a in it.product(range(2), repeat=3) if any(a)],dtype=int)
EDGES = [(int(i),int(j)+7) for i,j in zip(*np.nonzero(BASE))]
# Fixed spanning tree, then exactly 8 cotree permutations.
TREE=[]; CHORDS=[]
roots=list(range(14))
def find(i):
    while roots[i]!=i: i=roots[i]
    return i
for k,(a,b) in enumerate(EDGES):
    a,b=find(a),find(b)
    if a==b: CHORDS.append(k)
    else: TREE.append(k);roots[a]=b
assert len(TREE)==13 and len(CHORDS)==8


adj=[[]for _ in range(14)]
for i,(a,b) in enumerate(EDGES):
    adj[a].append((b,i));adj[b].append((a,i))
def words(l):
    # All closed oriented non-backtracking walks with marked starting site.
    def walk(start,x,path):
        if len(path)==l:
            if x==start and path[-1]!=path[0]:yield path
            return
        for y,e in adj[x]:
            if not path or path[-1]!=e:yield from walk(start,y,path+(e,))
    for i in range(14):yield from walk(i,i,())
def tr(l):
    # eigenvalue powers for the pair with sum sqrt(2), product 2
    a,b=2,-2
    for _ in range(1,l//2):a,b=b,-2*b-4*a
    return 14+2*(1+2**l)+12*b
lo=F(3660254037844386,10**16)
hi=lo+F(1,10**16)
assert 2*lo**2+2*lo<1<2*hi**2+2*hi
def beta(i): # integral x^(2i) sqrt(1-x^2) / pi
    return F(math.comb(2*i,i),(i+1)*4**(i+1))
def moment(l):
    i=l//2-1
    def series(z):
        s=beta(i);u=F(1)
        for j in range(1,8):
            u*=F(2*j-3,2*j)*z
            s+=u*beta(i+j)
        return s
    z=4*hi**4
    return (l*lo**(l-1)/2*(series(z)-beta(i)*z**8/(1-z)),
            l*hi**(l-1)/2*series(4*lo**4))
def compute():
    upper=lower=tail=F(0)
    loads=Counter()
    fallback=Counter()
    audit={}
    for l in range(6,82,2):
        a,b=moment(l)
        if l%4==0:lower-=tr(l)*b/l;upper-=tr(l)*a/l;continue
        lower+=tr(l)*a/l;upper+=tr(l)*b/l
        if l>14:
            tail+=2*b*tr(l)/21
            continue
        n=Counter()
        for w in words(l):
            t=tuple(w.count(c) for c in CHORDS)
            n[t]+=1
        assert sum(n.values())==tr(l)
        for t,k in n.items():
            if 1 in t:
                key=sum(1<<i for i,x in enumerate(t) if x==1)
                loads[key]+=2*k*b/l
            else:
                for i,x in enumerate(t):fallback[i]+=2*x*k*b/l
        audit[l]=[int(tr(l)),sum(k for t,k in n.items() if 1 not in t)]
    remainder=42*(2*hi)**82/(1-2*hi)
    lower-=remainder;upper+=remainder
    tail+=2*remainder/21
    for i,v in fallback.items():loads[1<<i]+=v
    mx,S=max((sum(v for k,v in loads.items() if k&mask==k)/mask.bit_count(),mask) for mask in range(1,256))
    out=dict(low=float(lower/4),high=float(mx+tail),width=float((upper-lower)/4),cost=float(mx),tail=float(tail),critical=S,words=audit)
    print(out)
    return out
if __name__=='__main__':
    p.joinpath('bounds.json').write_text(json.dumps(compute(),indent=1)+'\n')
