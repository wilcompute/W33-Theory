"""Compare the monodromy of the marking with symmetry of the full polytope."""
from eta_flags import D,lines,build,isos,image,Counter,product,combinations,json
from math import lcm

def mul(g,h):
    return tuple(g[i] for i in h)

def profile(G):
    def order(g):
        x=g
        for i in range(1,len(G)+1):
            if x==tuple(range(len(g))): return i
            x=mul(x,g)
    return dict(size=len(G),center=sum(all(mul(x,y)==mul(y,x) for y in G) for x in G),
                orders=dict(sorted(Counter(map(order,G)).items())))

def affine(q,shift=False,sl=False):
    pts=[v for v in product(range(q),repeat=2) if any(i%2 for i in v)]
    index={v:i for i,v in enumerate(pts)}
    return {tuple(index[((a*x+b*y+u)%q,(c*x+d*y+v)%q)] for x,y in pts)
            for a,b,c,d in product(range(q),repeat=4)
            if (a*d-b*c)%(q if sl else 2)==1
            for u,v in product(range(0,q,2) if shift else [0],repeat=2)}

def main():
    e,t,h,_,_=build()
    def obj(g):
        return tuple(sorted(image(g,c) for c in h)),tuple(sorted(image(g,c) for c in t))
    G=set(isos(lines,lines))
    I=tuple(range(12))
    T={g for g in G if obj(g)==obj(I)}
    H={g for g in G if obj(g)[0]==obj(I)[0]}
    L=affine(4)
    M=affine(4,True,True)
    A=affine(4,True)
    assert G&A==L and len(M)==192
    # On the square elliptic curve the holomorphic units are the quarter turns.
    J=tuple(D.index((-y%4,x)) for x,y in D)
    J2=mul(J,J)
    K={I,J,J2,mul(J,J2)}
    assert K<=L
    orbits={}
    for name,group in [('square',K),('SL',M&G),('GL',L),('Reye',G)]:
        sizes=Counter()
        todo={obj(g):g for g in G}
        while todo:
            _,u=next(iter(todo.items()))
            block={obj(mul(g,u)) for g in group}
            sizes[len(block)]+=1
            for b in block: del todo[b]
        orbits[name]=dict(sizes)
    # Reye triples partitioning D and their disjoint parallel classes
    packs=[x for x in combinations(lines,4) if len(set().union(*map(set,x)))==12]
    towers=[x for x in combinations(packs,4) if len(set().union(*map(set,x)))==16]
    def preserves(g,p):
        return {image(g,t) for t in p}==set(p)
    def cycles(g):
        return {tuple(sorted((i,g[i],g[g[i]]))) for i in I}
    triples=[g for g in L if mul(g,mul(g,g))==I and g!=I]
    assert all(cycles(g) in [set(p) for p in packs] for g in triples)
    result=dict(profiles={n:profile(s) for n,s in [('reye',G),('tomo',T),('pairs',H),
        ('linear',L),('affine_SL',M),('affine_GL',A),('linear_tomo',L&T),('square_tomo',K&T)]},
        orbits=orbits,packs=packs,parallel_classes=len(towers),order3=len(triples),
        induced_packs=len({tuple(sorted(cycles(g))) for g in triples}),
        pack_stabilizers=[len([g for g in T if preserves(g,p)]) for p in packs])
    print(json.dumps(result,indent=1))
if __name__=='__main__':main()