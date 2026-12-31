from incidence import *
def test():
    groups={}
    for a,b in search():
        z=fold(a,b)
        assert len(set.union(*(lines[i] for i in z)))==40
        f=[next(h for h,l in enumerate(lines) if (lines[a[i]]&lines[b[j]]) | (lines[a[j]]&lines[b[i]]) <= l) for i,j in edges]
        graph=frozenset(tuple(sorted((f[i],f[j]))) for i,j in combinations(range(10),2) if not set(edges[i])&set(edges[j]))
        groups.setdefault(z,Counter())[graph]+=1
    R=np.array(pentagram()['doubled_E7_roots'],int)
    h=R[:4].sum(0)//2
    for i in V: assert np.array_equal(sum(r for r,e in zip(R,edges) if i in e),2*h)
    roots=set(map(tuple,R))
    while True:
        more=roots|{tuple(b-(a@b//4)*a) for a in R for b in np.array(list(roots))}
        if roots==more:break
        roots=more
    assert len(roots)==72 and tuple(h) in roots
    C=sorted(roots)
    assert [sum(a*b for a,b in zip(r,r)) for r in C]==[8]*72
    positive=[r for r in C if next(x for x in r if x)>0]
    assert len(positive)==36
    assert all(tuple(h-r) in roots for r in R)
    g={u:{v for v in groups if len(set(u)&set(v))==1} for u in groups}
    F={u:{v for v in positive if abs(np.dot(u,v))==4} for u in positive}
    def match(m,remaining):
        if not remaining:return m
        candidates=[]
        for u in g.keys()-m.keys():
            fits=set(remaining)
            for j,r in m.items():
                if j in g[u]: fits.intersection_update(F[r])
                else: fits.difference_update(F[r])
            if not fits:return
            candidates.append((len(fits),u,sorted(fits)))
        _,u,fits=min(candidates)
        for v in fits:
            z=match({**m,u:v},remaining-{v})
            if z:return z
    iso=match({},set(positive))
    assert len(iso)==36
    # In every rooted chart, group neighbors by their unique shared line.
    for z,G in groups.items():
        assert len(G)==6 and set(G.values())=={2}
        H=np.array(iso[z])
        pairs=[]
        for l in z:
            pairset=[np.array(iso[j])*int(np.sign(H@iso[j])) for j in g[z] if l in j]
            assert len(pairset)==2 and np.array_equal(sum(pairset),H)
            pairs.append(pairset)
        choices=np.array([(0,)+bits for bits in product((0,1),repeat=9)])
        T=np.array(pairs)[np.arange(10),choices]
        grams=T@T.transpose(0,2,1)//4
        family={frozenset((z[i],z[j]) for i,j in combinations(range(10),2) if m[i,j]) for m in grams if np.all(m.sum(0)==5)}
        assert family==set(G)
    return dict(roots=len(roots),spread_count=len(groups),families_checked=36*512,
        double_roots_by_spread={','.join(map(str,k)):list(map(int,iso[k])) for k in sorted(iso)})
if __name__=='__main__':print(test()['spread_count'])
