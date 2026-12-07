"""Temporal phase-guard minimization and measured-X reset counterexample.
Usage: python replay.py [repo_root]. Exact on the stated phase-effect model.
"""
from pathlib import Path
import json,itertools,collections,sys
from random import Random
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(".")
read=lambda path:json.loads((root/path).read_text())
stem="data/toe_20261206_"
M=lambda a:sum(1<<i for i in a)
q=read(stem+"collective_quadric.json")["quadricSupports"]
d=read(stem+"feedback_distill.json")
s=read(stem+"locality_repair.json")
r=read("analysis/rocky_toe_replays/relay_ising_and_burst_parity/results.json")["magic"]["shear"]
products=read("analysis/rocky_toe_replays/fast_channel_cut_bounds_and_paired_checks/faults/results.json")["pair_census"]["hamming_repair"]["checks"]
ch=list(map(M,d['outerXSupports']+[a['support'] for a in s['chosen']+r['checks']+products]))
q=list(map(M,q)); X=[q[i] for i in d["axes"]]
E=lambda a,S:sum(((a&b).bit_count()%2)<<i for i,b in enumerate(S))
sigs=[E(a,ch) for a in q]; p=[E(a,X).bit_count()%2 for a in q]
C=[E(1<<i,ch) for i in range(130)]
guards=[M(c["s"]) for c in read(stem+"locality_detect.json")["checkSupports"] if c["pol"]==1]
assert all(not E(a,guards) for a in q)

def vec(n):return [(n//3**i)%3 for i in range(4)]
def enc(a):return sum((x%3)*3**i for i,x in enumerate(a))
def canon(x):
    v=vec(x); z=next(c for c in v if c); return enc([z*c for c in v])
points=list(dict.fromkeys(canon(i) for i in range(1,81)))
lines={}
for i,j in itertools.combinations(points,2):
    v,w=vec(i),vec(j)
    ell=tuple(sorted([i,j]+[canon(enc([a+k*b for a,b in zip(v,w)])) for k in (1,2)]))
    lines[ell]=ell
lines=list(lines)
stars=[M(i for i,t in enumerate(lines) if p in t) for p in points]
assert len(stars)==40 and len(lines)==130 and {v.bit_count() for v in stars}=={13}
assert set(guards)<=set(stars)
assert all(not E(a,stars) for a in q)
even=collections.Counter(s for s,b in zip(sigs,p) if not b)
odd=collections.Counter(s for s,b in zip(sigs,p) if b)
def schedules(mapping):
    return {i:[stars[p] for p in seq]for i,seq in mapping.items()}

def gen(guards_by_gap,reuse=False):
    timeline=[]
    g=0
    for i in range(30):
        for plane in guards_by_gap.get(i,()):
            timeline.append((plane,0,1<<g));g+=1
        if i<29: timeline.append((ch[i],1<<i,0))
    # E[g] groups one-event effects by all added-guard syndrome.
    effects=collections.defaultdict(set)
    for loc,(_,bb,gg) in enumerate(timeline):
        effects[gg].add((bb,-1))
        if reuse and loc+1<len(timeline):
            _,b1,g1=timeline[loc+1]
            effects[gg^g1].add((bb^b1,-1))
    for c in range(130):
        b=g=0
        for v,bb,gg in reversed(timeline):
            effects[g].add((b,c)) # data phase inserted after this check
            if v>>c&1:
                b^=bb; g^=gg
                effects[g].add((b,c)) # phase inserted at coupling + readout flip
    effects[0].add((0,-1))
    sigsets=[set(),set(),set()]
    for eq in effects.values():
        for a,i in eq:
            for b,j in eq:
                if a==b: continue
                weight=0 if i==j else (1 if min(i,j)<0 else 2)
                sigsets[weight].add(a^b)
    return sigsets

def classified(candidates):
    bs={x:odd[x] for x in candidates if odd[x]}
    bp=collections.Counter()
    for a,n in even.items():
        for b,m in odd.items():
            if a^b in candidates: bp[a^b]+=n*m
    return bs,bp

def report(masks,bs,bp):
    return [(len(s),sum(bs.get(x,0) for x in s),sum(bp.get(x,0) for x in s))for s in masks]
chosen={13: [39, 32, 4, 35], 24: [1, 26, 22, 37, 7, 16, 13, 25, 31, 28, 34, 19, 10], 29: [23, 5, 9, 16, 2, 20, 25, 4, 0, 34, 29, 38, 24, 8, 15, 33]}

added=schedules(chosen)
masks=gen(added)
old_terminal=[stars[i] for i in [0,1,4,8,10,11,12,13,14,15,19,20,24,25,26,27,29,30,31,33,34,35,37,38,39]]
baseline=gen({})
one_round=gen({13:guards,24:guards,29:old_terminal})
two_round=gen({13:guards,24:guards,29:old_terminal*2})
reused=gen(added,reuse=True)
candidates=set().union(*baseline,*masks,*one_round,*two_round,*reused)
bs,bp=classified(candidates)
print('selected',chosen)
print('added checks',sum(map(len,added.values())), 'support',13*sum(map(len,added.values())))
print('baseline',report(baseline,bs,bp))
print('prior two-round',report(two_round,bs,bp))
print('one terminal',report(one_round,bs,bp))
print('optimized fresh',report(masks,bs,bp))
assert all(s[1:]==(0,0)for s in report(masks,bs,bp))
assert all(s[1:]==(0,0)for s in report(one_round,bs,bp))
print('optimized with reused-root readout errors',report(reused,bs,bp))
assert sigs[3186]==(1<<2)^(1<<3)^(1<<12) and p[3186]
assert sigs[3186] in reused[0] and sigs[3186] not in masks[0]
# Local deletion stability: an exact statement about this specific schedule and ordering,
# not an optimum. Removing checks can change faults, so test each deletion directly.
cuts=[(g,k)for g,rows in chosen.items() for k in range(len(rows))]
deleted=[]
for g,k in cuts:
    d={i:list(v)for i,v in added.items()}
    del d[g][k]
    dm=gen(d); allx=set().union(*dm)
    assert allx <= set().union(*baseline)
    deleted.append(any(x in bs or x in bp for x in allx))
print('single deletions reopening a malignant match',sum(deleted),'of',len(deleted))
