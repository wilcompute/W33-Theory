"""Simultaneous actions on projected sextets and classical split hexagons."""
from collections import Counter
from pathlib import Path
import numpy as np
import json

def run():
    d=json.loads(Path(__file__).with_name('toe_20261216_cubic_memory.json').read_text())
    V=d['paulis']
    J=tuple(json.loads(Path(__file__).with_name('toe_20261216_golden_sextets.json').read_text())['reference'])
    def vec(u):return np.array([(u>>i)&1 for i in range(6)])
    def q(u):return int(vec(u)[::2]@vec(u)[1::2]%2)
    def B(u,v):return q(u)^q(v)^q(u^v)
    def pair(a,b):
        x,y=vec(a)[::2],vec(a)[1::2]
        u,v=vec(b)[::2],vec(b)[1::2]
        return (q(a)*q(b)+x@v)%2==0 and B(a,b)==0 and not ((q(a)*u+q(b)*x+np.cross(y,v))%2).any() and not ((q(b)*y+q(a)*v+np.cross(x,u))%2).any()
    lines=sorted({tuple(sorted((a,b,a^b))) for a in range(1,64) for b in range(a+1,64) if B(a,b)==0})
    ids={l:i for i,l in enumerate(lines)}
    L=tuple(i for i,(a,b,c) in enumerate(lines) if pair(a,b))
    assert len(L)==63
    def gen(c):
        p=[u^(c if B(u,c) else 0) for u in range(64)]
        return ([V.index(x^c) if x^c in V else i for i,x in enumerate(V)],
                [ids[tuple(sorted(p[u] for u in t))] for t in lines])
    gens=[gen(c) for c in range(1,64)]
    def act(p,S):return tuple(sorted(p[i] for i in S))
    def orbit(start,gs):
        t=[start]
        seen={start}
        for v in t:
            for p in gs:
                u=act(p,v)
                if u not in seen:
                    seen.add(u)
                    t.append(u)
        return t
    hexes=orbit(L,[p for _,p in gens])
    assert len(hexes)==120
    # Schreier transversal of the hexagon action, retaining the 28-site permutations
    trans={L:list(range(28))}
    stab=set()
    for l in hexes:
        for p,g in gens:
            u=act(g,l)
            m=[p[i] for i in trans[l]]
            n=trans.setdefault(u,m)
            stab.add(tuple(n.index(i) for i in m))
    group={tuple(range(28))}
    gs=[]
    for g in sorted(stab):
        if g in group:continue
        gs.append(g)
        todo=list(group)
        for h in todo:
            for p in gs:
                v=tuple(p[i] for i in h)
                if v not in group:group.add(v);todo.append(v)
    assert len(group)==12096
    S=set(orbit(J,[p for p,_ in gens]))
    assert len(S)==12096
    reps=[]
    while S:
        s=min(S)
        o=orbit(s,gs)
        reps.append((s,len(o)))
        S.difference_update(o)
    from itertools import combinations
    profiles={}
    for s,n in reps:
        Z={V[i]^V[j] for i,j in combinations(s,2)}
        assert len(Z)==15
        hist=Counter(len(Z.intersection(lines[i])) for i in L)
        profiles[n]=[hist[i] for i in range(4)]
    assert profiles=={6048:[25,32,5,1],2016:[27,30,3,3],4032:[24,36,0,3]}
    C=[0]
    for w in d['code_basis']:C.extend([x^w for x in C])
    def red(x):return min(x^c for c in C)
    def move(p,x):return sum(1<<p[i] for i in range(28) if x>>i&1)
    def partition(p):
        miss=[]
        for x in d['ground'][1:]:
            supports=[x^w for w in C if (x^w).bit_count()==6]
            miss.append(move(p,((1<<28)-1)^sum(supports)))
        return tuple(sorted(miss))
    P=set()
    for p,_ in gens:
        P.add(partition(p))
    P.add(partition(range(28)))
    todo=list(P)
    for s in todo:
        for p,_ in gens:
            u=tuple(sorted(move(p,x) for x in s))
            if u not in P:P.add(u);todo.append(u)
    assert len(P)==1120
    special=[]
    sizes=[]
    while P:
        s=min(P)
        orbit0={tuple(sorted(move(p,x) for x in s)) for p in group}
        sizes.append(len(orbit0))
        tip=(s[0]&s[1]&s[2]).bit_length()-1
        counts=(len(orbit0),[sum(set(lines[i])<=set(V[j]^V[tip] for j in range(28) if w>>j&1) for i in L) for w in s],sum(set(lines[i])<=set(V[j]^V[tip] for j in range(28)) for i in L))
        assert counts[1]==([3]*3 if len(orbit0)==112 else [1]*3)
        if len(orbit0)==112:special.extend(orbit0)
        P.difference_update(orbit0)
    assert sorted(sizes)==[112,1008]
    for tip in range(28):
        blocks=[w for s in special if s[0]&s[1]&s[2]==1<<tip for w in s]
        spread=[sum(1<<V.index(x^V[tip]) for x in lines[i]) for i in L if all(x^V[tip] in V for x in lines[i])]
        assert len(blocks)==12 and len(spread)==9 and sum(spread)==(1<<28)-1-(1<<tip)
        assert all(sum((w&x)==x and (w&y)==y for w in blocks)==1 for x,y in combinations(spread,2))
        g9={tuple(spread.index(move(p,x)) for x in spread) for p in group if p[tip]==tip}
        assert len(g9)==144
    classes=[s for s in special if s[0]&s[1]&s[2]==1<<tip]
    N=[p for p in group if p[tip]==tip and all(tuple(sorted(move(p,w) for w in s))==s for s in classes)]
    mul=lambda p,q:tuple(p[i] for i in q)
    assert len(N)==54
    K=[p for p in N if mul(mul(p,p),p)==tuple(range(28))]
    assert len(K)==27 and all(mul(p,r) in K for p in K for r in K)
    Z=[p for p in K if all(mul(p,r)==mul(r,p) for r in K)]
    assert len(Z)==3 and all(move(p,x)==x for p in Z for x in spread)
    assert len({p[0] for p in K})==27
    return dict(heisenberg=K,affine_group=len(g9),hexagons=len(hexes),order=len(group),profiles=profiles,planes=sorted(sizes),generators=gs)
if __name__=='__main__':
    data=run()
    print({k:v for k,v in data.items() if k not in ("generators","heisenberg")})
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
