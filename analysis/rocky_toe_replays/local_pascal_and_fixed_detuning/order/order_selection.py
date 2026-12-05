"""Exact local-order tests for the binary rank-four Singer hyperplane."""
from itertools import permutations, combinations
from collections import Counter,deque
from fractions import Fraction
from functools import reduce
from operator import or_

D=(0,1,2,4,5,8,10)
def canon(c):
    i=c.index(0)
    c=c[i:]+c[:i]
    return min(c,(0,)+c[:0:-1])
C=sorted({canon(p) for p in permutations(D)})
def frob(c):
    return canon(tuple(2*i%15 for i in c))
def pair(a,b):
    d=(b-a)%15
    return min(d,15-d),(a+b)%15
def cost(c):
    d,s=zip(*(pair(a,b) for a,b in zip(c,c[1:]+c[:1])))
    return sum(v*(v-1)//2 for x in (d,s) for v in Counter(x).values())
def orbit(word):
    return min(tuple((2**k*x)%15 for x in w) for k in range(4) for w in (word,word[::-1]))
def feat(c,n):
    z=c+c[:n-1]
    return Counter(orbit(z[i:i+n]) for i in range(7))
def local(good):
    f=feat(good[0],2)
    bad=[c for c in C if cost(c) and feat(c,2)==f]
    assert len(bad)==8
    print("pairwise no-go: same pair counts in good",good[0],"and",len(bad),"bad orders incl.",bad[0])
    live=set(feat(good[0],3))
    fs=[set(feat(c,3)) for c in C if cost(c)]
    avail=sorted(set.union(*fs)-live)
    cover={a:sum(1<<i for i,f in enumerate(fs) if a in f) for a in avail}
    allbad=(1<<len(fs))-1
    for size in range(1,len(avail)+1):
        cert=[a for a in combinations(avail,size)
              if reduce(or_,(cover[u] for u in a),0)==allbad]
        if cert: break
    assert size==7 and len(cert)==3
    mask=set(cert[0])
    assert {c for c in C if not (mask & feat(c,3).keys())}==set(good)
    print("smallest unweighted three-motif blacklist",size,"classes;",len(cert),"optimal sets")
    print("one set:",cert[0])

def nxt(c):
    neigh=set()
    for i in range(7):
        j=(i+1)%7
        q=list(c);q[i],q[j]=q[j],q[i]
        neigh.add(canon(tuple(q)))
    return neigh
def geodesic(a,b):
    seen={a:0};w={a:Fraction(1)};q=deque([a])
    while q:
        u=q.popleft()
        if u==b:return seen[u],w[b]
        for v in nxt(u):
            if v not in seen:
                seen[v]=seen[u]+1
                w[v]=Fraction(0);q.append(v)
            if seen[v]==seen[u]+1:
                if v!=b and not cost(v):continue
                w[v]+=w[u]/(1 if v==b else cost(v))
    raise AssertionError("disconnected")

def main():
    good=[c for c in C if not cost(c)]
    assert len(C)==360 and len(good)==4
    assert {frob(c) for c in good}==set(good)
    assert all(frob(frob(c))!=c for c in C)
    print('ground cost degeneracies',sorted(Counter(map(cost,C)).items()))
    x=good[0];orb=[]
    while x not in orb:
        orb.append(x);x=frob(x)
    assert len(orb)==4
    print('four-cycle of good configurations:',orb)
    local(good)
    print("short paths from ground orbit 0 (length, inverse denominator sum):")
    assert all(len(nxt(c))==7 and all(c in nxt(x) for x in nxt(c)) for c in C)
    visited={orb[0]}; todo=deque(visited)
    while todo:
        a=todo.popleft()
        for x in nxt(a)-visited:
            visited.add(x);todo.append(x)
    assert visited==set(C)
    for i in range(1,4): print(i,geodesic(orb[0],orb[i]))
if __name__=="__main__":
    main()
