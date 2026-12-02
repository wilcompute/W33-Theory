"""Exact electric-disorder commutator and second-order relative bound on finite tori."""
from collections import defaultdict
from itertools import combinations
def test(L,N,tx,ty):
    edges=[];nb=[[] for _ in range(L*L)]
    def add(i,j,w):edges.append((i,j,w));nb[i].append((j,w));nb[j].append((i,w))
    for x in range(L):
        for y in range(L):
            u=x*L+y
            add(u,((x+1)%L)*L+y,tx if x==L-1 else 1)
            add(u,x*L+(y+1)%L,ty if y==L-1 else 1)
    def step(b,create):
        for u,v,w in edges:
            mask=(1<<u)|(1<<v)
            if (b&mask)==(0 if create else mask):yield b^mask,w
    maxrow=0
    for sites in combinations(range(L*L),N):
        b=sum(1<<i for i in sites);raw=defaultdict(int,{b:len(edges)});local=defaultdict(int,{b:4*N})
        for s in (False,True):
            for u,a in step(b,s):
                for v,c in step(u,not s):raw[v]+=(-1 if s else 1)*a*c
        for q,neighbors in enumerate(nb):
            for p,ap in neighbors:
                for r,ar in neighbors:
                    if p!=r and b&(1<<r) and not (b&(1<<p)):
                        local[b^(1<<r)^(1<<p)]+=ap*ar*(1 if b&(1<<q) else -1)
        assert {u:a for u,a in raw.items() if a}=={u:a for u,a in local.items() if a}
        maxrow=max(maxrow,sum(map(abs,raw.values())))
    assert maxrow<=16*N
    print((L,N,tx,ty),'max row',maxrow,'upper',16*N)
for args in ((3,2,1,1),(3,2,-1,1),(4,2,1,-1),(4,4,-1,1)):
    test(*args)
