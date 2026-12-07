from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import json
import sys

def compiler(w):
    # Explicit fault model: one post-gate nonidentity Pauli on each CNOT;
    # prep and X/Z readout flips; one optional axis Pauli at each terminal data idle.
    C=list(range(w)); D=list(range(w,2*w))
    gates=[('PX',C[0])]+[('P',q) for q in C[1:]]+[('CX',C[i],C[i+1]) for i in range(w-1)]
    for j in range(2*(w-1)):
        a=2*w+j;i=j%(w-1)
        gates += [('P',a),('CX',C[i],a),('CX',C[i+1],a),('MZ',a,j)]
    gates += [('CX',cat,dat) for cat,dat in zip(C,D)]
    gates += [('MX',q,j+2*(w-1)) for j,q in enumerate(C)]
    gates += [('I',q) for q in D]
    def eff(i,x,z,m):
        for op,*a in gates[i+1:]:
            if op=='CX':
                c,t=a;x^=((x>>c)&1)<<t;z^=((z>>t)&1)<<c
            elif op in ('MZ','MX'):
                q,b=a;m^=((((x if op=='MZ' else z)>>q)&1)<<b)
        return ((m&((1<<(2*(w-1)))-1)),(m>>(2*(w-1))).bit_count()%2,(x>>w)&((1<<w)-1),(z>>w)&((1<<w)-1))
    groups=[]; hist=Counter()
    for i,(op,*a) in enumerate(gates):
        if op=='CX':
            c,t=a
            faults=[(((p&1)<<c)^((q&1)<<t),((p>>1)<<c)^((q>>1)<<t),0)
                for p in range(4) for q in range(4) if p or q]
        elif op in ('MZ','MX'):faults=[(0,0,1<<a[1])]
        elif op=='P': faults=[(1<<a[0],0,0)]
        elif op=='PX': faults=[(0,1<<a[0],0)]
        else: faults=[((p&1)<<a[0],(p>>1)<<a[0],0) for p in (1,2,3)]
        h=Counter(eff(i,*p) for p in faults)
        hist.update(h); groups.append(h)
    def within(hist):
        v=defaultdict(list)
        for (f,b,x,z),n in hist.items():v[f].append((b,x,z,n))
        cnt=Counter()
        for g in v.values():
            for i,(b,x,z,n) in enumerate(g):
                cnt[0,0]+=n*(n-1)//2
                for c,y,u,m in g[:i]:
                    p,q=x^y,z^u
                    weight=min((p|q).bit_count(),((p^((1<<w)-1))|q).bit_count())
                    cnt[b^c,weight]+=n*m
        return cnt
    pairs=within(hist)
    for h in groups:pairs.subtract(within(h))
    pairs=+pairs
    total=sum(hist.values())
    assert max(w for b,w in pairs)<=2
    return dict(w=w,locations=len(gates),single_assignments=total,
                distinct_location_pairs=total*(total-1)//2-sum(n*(n-1)//2 for h in groups for n in [h.total()]),
                accepted_pairs=pairs.total(),accepted_wrong_parity_pairs=sum(n for (b,w),n in pairs.items() if b),
                residual_distribution=dict(Counter({w:sum(n for (b,q),n in pairs.items() if q==w) for _,w in pairs})))
def hamming_checks(checks):
    from random import Random
    from math import exp
    rng=Random(4054)
    labels=[x for x in range(32) if x.bit_count()>=2]
    best=None
    for run in range(16):
        rng.shuffle(labels)
        row=[0]*5
        for i,v in enumerate(checks):
            for j in range(5):
                if labels[i]>>j&1: row[j]^=v
        cost=sum(r.bit_count() for r in row)
        for it in range(12000):
            s,t=rng.sample(range(26),2)
            if s>=24 and t>=24: continue
            x=(checks[s] if s<24 else 0)^(checks[t] if t<24 else 0)
            d=labels[s]^labels[t]
            next_row=[v^(x if d>>j&1 else 0) for j,v in enumerate(row)]
            fresh=sum(r.bit_count() for r in next_row)
            temp=4.0*(1-it/12000)+.05
            if fresh<=cost or rng.random()<exp((cost-fresh)/temp):
                row,cost=next_row,fresh
                labels[s],labels[t]=labels[t],labels[s]
                val=(cost,max(r.bit_count() for r in row))
                if best is None or val<best[0]:best=(val,labels[:24],row[:])
    (cost,largest),cols,row=best
    assert len(set(cols))==24 and min(x.bit_count() for x in cols)>=2
    assert all(sum(((c>>j)&1)<<j for j in range(5))==c for c in cols)
    for i in range(5):
        direct=0
        for j,c in enumerate(cols):
            if c>>i&1:direct^=checks[j]
        assert direct==row[i]
    return dict(labels=cols,checks=[dict(weight=m.bit_count(),support=[i for i in range(130) if m>>i&1]) for m in row],
                total_support=cost,max_weight=largest)

def pair_census(q,d,s,r):
    mask=lambda a:sum(1<<i for i in a)
    Q=list(map(mask,q["quadricSupports"]))
    X=[Q[i] for i in d["axes"]]
    checks=list(map(mask,d["outerXSupports"]+
                   [c["support"] for c in s["chosen"]+r["magic"]["shear"]["checks"]]))
    enc=lambda a,axes:sum(((a&b).bit_count()%2)<<j for j,b in enumerate(axes))
    E=defaultdict(list); F=defaultdict(list)
    for i,a in enumerate(Q):
        (F if enc(a,X).bit_count()%2 else E)[enc(a,checks)].append(i)
    assert not E.keys()&F.keys()
    singles=Counter({j.bit_count():0 for j in F if j&15==0})
    for j,ids in F.items():
        if not j&15: singles[j.bit_count()]+=len(ids)
    assert enc(Q[14],checks)==(1<<10)|(1<<21)
    assert enc(Q[14],X).bit_count()%2==1
    diff=[1<<i for i in range(len(checks))]
    diff += [a^b for a,b in combinations(diff,2)]
    count=Counter(); witnesses={}; pair_supports=set()
    for a,ids in F.items():
        for delta in diff:
            b=a^delta
            if b in E:
                count[delta.bit_count()]+=len(ids)*len(E[b])
                if delta.bit_count()==2: pair_supports.add(delta)
                if delta.bit_count()==1:
                    witnesses.setdefault(delta.bit_length()-1,[E[b][0],ids[0]])
    assert len(witnesses)==len(checks)==24
    assert len(pair_supports)==272  # Clique >=24-(276-272)=20, but length-4 columns of wt>=2 number 11.
    return dict(total_distinct_pairs=len(Q)*(len(Q)-1)//2,malignant_by_low_record_weight=dict(count),
        forced_triple_readout_witnesses=witnesses,single_burst_zero_outer_histogram=singles,
        two_bit_patterns=len(pair_supports),minimum_linear_product_additions=5,hamming_repair=hamming_checks(checks),check_weights=[c.bit_count() for c in checks],repetition_extra_support=2*sum(c.bit_count() for c in checks))

def run(q,d,s,r):
    pairs=pair_census(q,d,s,r)
    weights=[i["weight"] for i in r["magic"]["shear"]["checks"]]
    summaries={w:compiler(w) for w in sorted(set(weights+list(pairs["check_weights"])+[j['weight'] for j in pairs['hamming_repair']['checks']]))}
    return dict(native_additional_checks_by_weight=Counter(weights), checked_cat_summaries=summaries,
        new_checks_total_within_gadget_pairs=sum(summaries[w]["distinct_location_pairs"] for w in weights),
        pair_census=pairs)

if __name__=='__main__':
    root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
    stem=root/'data'/'toe_20261206_'
    docs=[Path(str(stem)+p+'.json') for p in ('collective_quadric','feedback_distill','locality_repair')]
    docs += [root/'analysis/rocky_toe_replays/relay_ising_and_burst_parity/results.json']
    print(json.dumps(run(*(json.loads(p.read_text()) for p in docs)),indent=2))
