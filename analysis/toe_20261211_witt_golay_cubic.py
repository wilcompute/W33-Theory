"""Fixed-weight Witt cubic promise oracle and extended Golay syndrome compiler."""
from itertools import combinations
from collections import Counter,defaultdict
from random import Random
from math import comb
import json

def witt():
    rot=lambda x:((x<<1)&2047)|(x>>10)
    def orb(x):
        a=set()
        for i in range(11):a.add(x);x=rot(x)
        return a
    B=set().union(*(orb(s) for s in [61,103,151,171,217,333]))
    A=[sum(1<<i for i in p) for p in combinations(range(11),5)]
    target=sum((x in B)<<i for i,x in enumerate(A));basis={};degrees=[]
    for d in range(4):
        for p in combinations(range(11),d):
            m=sum(1<<i for i in p);v=sum(((x&m)==m)<<i for i,x in enumerate(A))
            while v:
                k=v.bit_length()-1
                if k not in basis:basis[k]=v;break
                v^=basis[k]
        v=target
        while v and v.bit_length()-1 in basis:v^=basis[v.bit_length()-1]
        degrees.append(dict(degree=d,rank=len(basis),representable=not v))
    assert [a['representable'] for a in degrees]==[False,False,False,True]
    seeds=[13,25,35,41,69];triples=set().union(*(orb(s) for s in seeds));assert len(triples)==55
    assert all((1^sum((x&t)==t for t in triples)%2)==int(x in B) for x in A)
    # Exact minimum number of cyclic cubic orbits via 22-variable meet in middle.
    reps=sorted({min(orb(x)) for x in A});ms=[];vs=[]
    for d in range(4):
        for m in sorted({min(orb(sum(1<<i for i in p))) for p in combinations(range(11),d)}):
            ms.append(m);vs.append(sum((sum((x&q)==q for q in orb(m))%2)<<i for i,x in enumerate(reps)))
    T=sum((x in B)<<i for i,x in enumerate(reps));h=len(vs)//2;D={}
    def choices(a,b):
        for z in range(1<<(b-a)):
            v=0;c=0
            for j in range(a,b):
                if z>>(j-a)&1:v^=vs[j];c+=int(ms[j].bit_count()==3)
            yield v,c,z
    for v,c,z in choices(0,h):
        if v not in D or c<D[v][0]:D[v]=(c,z)
    best=min(c+D[T^v][0] for v,c,z in choices(h,len(vs)) if T^v in D);assert best==5
    # Share a scratch AND across triples. Cyclic orbit pair cover distance 1 and 2.
    pairs=orb(3)|orb(5);groups=defaultdict(list)
    for t in sorted(triples):
        p=min(p for p in pairs if (p&t)==p);groups[p].append(t^p)
    # Greedy prune redundant pairs while preserving all triples; deterministic.
    cover=set(groups)
    for p in sorted(cover):
        if all(any((q&t)==q for q in cover-{p}) for t in triples):cover.remove(p)
    groups=defaultdict(list)
    for t in sorted(triples):p=min(p for p in cover if (p&t)==p);groups[p].append(t^p)
    # simulate exact reversible oracle flag compute, arbitrary phase, uncompute
    for x in A:
        flag=1;scratch=0
        for p,ls in groups.items():
            scratch^=int((p&x)==p)
            for r in ls:flag^=scratch*int(bool(r&x))
            scratch^=int((p&x)==p)
        assert not scratch and flag==int(x in B)
        for p,ls in reversed(list(groups.items())):
            scratch^=int((p&x)==p)
            for r in reversed(ls):flag^=scratch*int(bool(r&x))
            scratch^=int((p&x)==p)
        flag^=1;assert not scratch and not flag
    toffoli=2*(2*len(groups)+55);cx=6*toffoli;total=5*1145+3*cx+2*146
    return dict(degree_ranks=degrees,cubic_cyclic_seeds=seeds,minimum_cyclic_cubic_orbits=best,weight5_inputs=len(A),triple_terms=55,
        pair_groups={str(p):ls for p,ls in groups.items()},pair_group_count=len(groups),oracle_toffoli=toffoli,oracle_CNOT=cx,oracle_clean_ancillas=2,
        full_state_preparation_CNOT=total,previous_structured_CNOT=19589,generic_CNOT=77396,arbitrary_phase_supported=True,
        promise='only weight5 inputs; each diffusion and marked phase preserves weight5; no full truth-table claim')

def golay():
    g=sum(1<<i for i in (0,2,4,5,6,10,11));rows=[]
    for j in range(12):
        v=g<<j;rows.append(v|((v.bit_count()%2)<<23))
    code={0}
    for r in rows:code|={x^r for x in code}
    hist=Counter(x.bit_count() for x in code);assert hist=={0:1,8:759,12:2576,16:759,24:1}
    assert all((a&b).bit_count()%2==0 for a,b in combinations(rows,2))
    octads=[x for x in code if x.bit_count()==8];five=Counter()
    for x in octads:
        for p in combinations([i for i in range(24) if x>>i&1],5):five[sum(1<<i for i in p)]+=1
    assert len(five)==comb(24,5) and set(five.values())=={1}
    def systematic(order):
        a=rows.copy();p=[]
        for j in order:
            r=next((i for i in range(len(p),12) if a[i]>>j&1),None)
            if r is None:continue
            k=len(p);p.append(j);a[r],a[k]=a[k],a[r]
            for i in range(12):
                if i!=k and a[i]>>j&1:a[i]^=a[k]
            if len(p)==12:break
        return a,p
    rng=Random(42);best=1000
    for j in range(1000):
        order=list(range(24));rng.shuffle(order);a,p=systematic(order)
        c=sum(x.bit_count()-1 for x in a)
        if c<best:best=c;A=a;P=p
        if c==84:break
    assert best>=84
    non=sorted(set(range(24))-set(P));pairs=[(i,j) for i,r in zip(P,A) for j in non if r>>j&1]
    assert len(pairs)==best
    def syndrome(x):
        for i,j in pairs:
            if x>>i&1:x^=1<<j
        return x&sum(1<<j for j in non)
    assert all(not syndrome(x) for x in code)
    count=0
    for p in combinations(range(24),8):
        x=sum(1<<i for i in p);match=not syndrome(x);assert match==(x in code);count+=match
    assert count==759
    # 12-control phase = 10 scratch ANDs twice plus 2 CNOT phase.
    oracle=2*best+122
    return dict(generator_polynomial=g,weight_distribution=dict(hist),octads=count,five_subsets=len(five),systematic_rows=A,pivot_positions=P,
        syndrome_CNOT=best,syndrome_lower_bound=84,oracle_CNOT=oracle,clean_ancillas=10,
        all_weight8_inputs_checked=comb(24,8),CNOT_pairs=pairs,promise='weight8; syndrome alone marks octads')
if __name__=='__main__':print(json.dumps(dict(witt=witt(),golay=golay()),indent=2))
