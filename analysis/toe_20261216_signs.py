"""Local cubic identities, global gauge quotient and symmetry."""
from collections import defaultdict,Counter
from pathlib import Path
import json
from toe_20261216_cubic_memory import solve,rank

def run():
    data=json.loads(Path(__file__).with_name('toe_20261216_cubic_memory.json').read_text())
    V,T,s=[data[k] for k in ['paulis','blocks','signs']]
    def bits(I):
        return sum(1<<i for i in I)
    masks=[bits(t) for t in T]
    rows=[]
    hist=Counter()
    for i in range(28):
        part=[(tuple(k for k in t if i!=k),1<<j) for j,t in enumerate(T) if i in t]
        grad=[[(tuple(k for k in t if k!=h),v) for t,v in part if h in t] for h in range(28)]
        local=[]
        for h in range(28):
            if h==i:continue
            eq=defaultdict(list)
            for (a,b),v in grad[h]:
                for x,d in grad[a]:
                    for z,w in grad[b]:eq[tuple(sorted(x+z))].append(v^d^w)
            for t,v in part:eq[tuple(sorted(t+(h,)))].append(v)
            for L in eq.values():
                hist[len(L)]+=1
                if len(L)==2:local.append(L[0]^L[1])
        assert rank(local)==24
        rows.extend(set(local))
    coords=[bits(j for j,t in enumerate(T) if i in t) for i in range(28)]
    flips=[bits(j for j,t in enumerate(T) if c in [V[t[0]]^V[i] for i in t[1:]]) for c in range(1,64)]
    assert all((r&x).bit_count()%2==0 for r in rows for x in coords+flips)
    def q(x):return ((x&21)&(x>>1)).bit_count()%2
    constraints=[(r,0) for r in set(rows)]
    fixed=[]
    for c in range(1,64):
        p=[V.index(x^c if q(x^c) else x) for x in V]
        perm=[T.index(sorted(p[x] for x in t)) for t in T]
        # z is sign difference from base, g is a coordinate gauge
        eq=[((1<<j)^(1<<k)^(masks[j]<<(315+28*(c-1))),int(s[j]!=s[k])) for j,k in enumerate(perm)]
        if solve([(a>>315,b) for a,b in eq]) is not None:fixed.append(c)
        constraints+=eq
    sol=solve(constraints)
    assert sol is None and hist=={2:64260}
    assert (315-rank(rows),rank(coords),rank(flips),rank(coords+flips))==(63,21,56,63)
    neutral=[j for j,w in enumerate(masks) if all((w&x).bit_count()%2==0 for x in data['ground'])]
    assert len(neutral)==135 and all(s[j]==1 for j in neutral)
    sat=315-rank(rows+[1<<j for j in neutral])
    assert sat==2
    B=data['code_basis']
    C=[0]
    for w in B:C.extend([x^w for x in C])
    S=[0]
    basis=B[:]
    for w in masks:
        if rank(basis+[w])>len(basis):
            S.extend([x^w for x in S])
            basis.append(w)
    def red(w):return min(w^x for x in C)
    assert len(S)==16384
    U={red(x):sum((-1)**((x&w).bit_count()%2) for w in masks) for x in S}
    del U[0]
    best={x for x in U if U[x]==75}
    assert max(U.values())==75 and len(best)==336
    planes={tuple(sorted([x,y,red(x^y)])) for x in best for y in best if x<y and red(x^y) in best}
    initial=tuple(sorted(red(x) for x in data['ground'][1:]))
    assert initial in planes
    maps=[]
    for c in range(1,64):
        p=[V.index(x^c if q(x^c) else x) for x in V]
        def push(w):return bits(p[i] for i in range(28) if w>>i&1)
        assert all(push(w) in C for w in B)
        maps.append({x:red(push(x)) for x in best})
    seen={initial}
    todo=[initial]
    while todo:
        P=todo.pop()
        for f in maps:
            R=tuple(sorted(f[x] for x in P))
            if R not in seen:
                seen.add(R)
                todo.append(R)
    assert len(planes)==1120 and seen==planes
    def sixes(x):
        return [set(i for i in range(28) if w>>i&1) for c in C if (w:=x^c).bit_count()==6]
    six={x:sixes(x) for x in best}
    assert all(len(a)==3 and len(set.union(*a))==18 for a in six.values())
    partitions=set()
    for P in planes:
        missing=[set(range(28))-set.union(*six[x]) for x in P]
        tip,=set.intersection(*missing)
        grids=[u-{tip} for u in missing]
        assert len(set.union(*grids))==27
        partitions.add((tip,tuple(sorted(map(bits,grids)))))
    assert len(partitions)==1120
    assert set(Counter(t for t,g in partitions).values())=={40}
    A=[six[x] for x in initial]
    tip,=set(range(28))-set.union(*sum(A,[]))
    tables=[]
    for k in range(3):
        grid=set(range(28))-{tip}-set.union(*A[k])
        tables.append([[next(iter(grid&r&c)) for c in A[(k+2)%3]] for r in A[(k+1)%3]])
    from itertools import permutations,product
    target={}
    for a in tables:
        for p in permutations(range(3)):
            neg=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2
            target[bits(a[i][p[i]] for i in range(3))]=neg
    for i,j,k in product(range(3),repeat=3):
        target[bits([tables[0][i][j],tables[1][j][k],tables[2][k][i]])]=1
    actual={w^(1<<tip):int(v<0) for w,v in zip(masks,s) if w>>tip&1}
    assert tip==8 and len(target)==45
    assert actual.keys()==target.keys()
    gauge,r=solve([(w,v^target[w]) for w,v in actual.items()])
    assert r==21


    return dict(tip=tip,tables=tables,gauge=gauge,planes=len(planes),orbit=len(seen),scores=dict(Counter(U.values())),saturated_dim=sat,terms=dict(hist),dimension=315-rank(rows),coordinate=rank(coords),pauli=rank(flips),
        combined=rank(coords+flips),fixed_by=len(fixed),
        invariant_dim=None if sol is None else 315+63*21-sol[1]-21,
        invariant_shift=None if sol is None else hex(sol[0]%2**315))

if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
