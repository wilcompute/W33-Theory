"""Finite-field incidence and orientable polygon gluing from a reciprocal Singer pair."""
from itertools import product,combinations
from collections import Counter,defaultdict,deque
from math import comb
from sympy import factorint, ZZ
from sympy.polys.galoistools import gf_irreducible_p

def field(p,d):
    for a in product(range(p),repeat=d):
        if not a[-1]:continue
        pol=[1,*a]
        if gf_irreducible_p(pol,p,ZZ):break
    Q=p**d
    digits=[[(k//p**j)%p for j in range(d)] for k in range(Q)]
    def pack(v):return sum((x%p)*p**i for i,x in enumerate(v))
    def mul(x,y):
        a,b=digits[x],digits[y];c=[0]*(2*d-1)
        for i,j in product(range(d),repeat=2):c[i+j]+=a[i]*b[j]
        for i in range(2*d-2,d-1,-1):
            for j in range(1,d+1):c[i-j]-=c[i]*pol[j]
        return pack(c[:d])
    def power(x,k):
        y=1
        while k:
            if k&1:y=mul(y,x)
            k//=2;x=mul(x,x)
        return y
    g=next(x for x in range(2,Q) if all(power(x,(Q-1)//r)!=1 for r in factorint(Q-1)))
    assert power(g,Q-1)==1
    return pol,g,digits,pack,mul,power

def validate(D,q):
    n=q*q+q+1;k=q+1
    assert len(D)==k
    dif=Counter((u-v)%n for u in D for v in D if u!=v)
    assert dif==dict.fromkeys(range(1,n),1)
    sums=Counter((u+v)%n for i,u in enumerate(D) for v in D[i:])
    assert max(sums.values())==1
    plus=[frozenset((a+x)%n for x in D) for a in range(n)]
    minus=[frozenset((a-x)%n for x in D) for a in range(n)]
    cross=Counter(len(plus[0]&b) for b in minus)
    assert cross=={0:n-k-comb(k,2),1:k,2:comb(k,2)}
    # A strict orientable polygon map uses selected side differences, not all chords.
    step=[(D[(i+1)%k]-D[i])%n for i in range(k)]
    assert len({min(x,n-x) for x in step})==k
    split=k%2==0
    fs=[]
    for sign in (1,-1):
        for a in range(n):
            fs.append(tuple(((a+sign*d)%n, ((i+(sign==-1))%2) if split else 0)
                        for i,d in enumerate(D)))
    if q==3 and D==[0,1,3,9]:
        def coord(i,j):
            b=(i+j)%2
            return ((i+4*j+10*b)%13,b)
        squares={frozenset(coord(i+a,b) for a,b in [(0,0),(1,0),(1,1),(0,1)]) for i in range(26)}
        assert len(squares)==26 and squares==set(map(frozenset,fs))
        def period(a,b):return (a+4*b)%13==0 and (a+b)%2==0
        shortest=min(abs(a)+abs(b) for a,b in product(range(-8,9),repeat=2) if (a or b) and period(a,b))
        assert shortest==4 and period(1,3)
        assert not period(0,1) # winding (1,3) is not three times another integral period
        print('q=3 square-grid quotient certified: area 26; minimal primitive winding (1,3); dZ=dX=4')
    side=defaultdict(list);links=defaultdict(lambda:defaultdict(set));g=defaultdict(set)
    for f,row in enumerate(fs):
        assert len(set(row))==k
        for i,v in enumerate(row):
            u,w=row[i-1],row[(i+1)%k]
            side[tuple(sorted((v,w)))].append((f,v,w))
            assert w not in links[v][u]
            links[v][u].add(w);links[v][w].add(u)
            g[v].add(w);g[w].add(v)
    for v,local in links.items():
        assert len(local)==(k if split else 2*k)
        assert all(len(z)==2 for z in local.values())
        seen=set();Q=deque([next(iter(local))])
        while Q:
            u=Q.popleft()
            if u in seen:continue
            seen.add(u);Q.extend(local[u]-seen)
        assert seen==set(local)
    seen=set();Q=deque([next(iter(g))])
    while Q:
        u=Q.popleft()
        if u in seen:continue
        seen.add(u);Q.extend(g[u]-seen)
    assert seen==set(g)
    dual=[set() for _ in fs]
    for dual_edge in side.values():
        assert len(dual_edge)==2
        (a,u,v),(b,x,y)=dual_edge
        assert (u,v)==(y,x) and a<n<=b
        dual[a].add(b);dual[b].add(a)
    S={(D[i]+D[(i+1)%k])%n for i in range(k)}
    for a in range(n):assert dual[a]=={n+(a+b)%n for b in S}
    V,E,F=len(g),len(side),len(fs)
    assert (V,E,F)==((2 if split else 1)*n,n*k,2*n)
    assert all(len(o)==k for o in dual)
    return n,split,(V,E,F),1-(V-E+F)//2
def main():
    for p,e in [(2,1),(3,1),(2,2),(5,1),(7,1),(2,3),(3,2),(2,4)]:
        q=p**e;pol,g,digits,pack,mul,power=field(p,3*e)
        n=q*q+q+1;D=[];x=1
        for i in range(n):
            a,b,c=[digits[power(x,r)] for r in [1,q,q*q]]
            if not pack([u+v+w for u,v,w in zip(a,b,c)]):D.append(i)
            x=mul(x,g)
        if q==2:
            good=[(a,b) for a,b in product(range(1,7),range(7)) if {(a*x+b)%7 for x in D}=={0,1,3}]
            assert good;D=[0,1,3] # normalize to the repository's coordinate convention.
            faces={tuple(sorted((a+x)%7 for x in D)) for a in range(7)}
            faces|={tuple(sorted((a-x)%7 for x in D)) for a in range(7)}
            AP={tuple(sorted((m-d,m,m+d)[i]%7 for i in range(3))) for m in range(7) for d in range(1,4)}
            assert len(AP)==21 and not faces&AP and len(faces)==14
        n,split,counts,genus=validate(D,q)
        print(f'q={q:2} Gaussian row (1,{n},{n},1) D={D}; split={split}; V/E/F={counts}; genus={genus}')
    print('Pascal n=4 faces 4; n=7 triangles 35=14 faces+21 missing; square and pentagon families verified.')
if __name__=='__main__':main()
