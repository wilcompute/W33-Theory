"""Temporal Pauli-Z/readout census for the 24+5 factory checks.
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
fixed=[(i,j) for i,c in enumerate(C) if c.bit_count()>=2 for j in range(len(q)) if p[j] and sigs[j]==c]
assert fixed==[(1,7),(1,3689),(16,2542),(23,3831),(29,10),(29,2460)]
carrier=1
touches=[i for i,v in enumerate(ch) if v>>carrier&1]
assert touches[0]==1 and touches[-1]==28
assert sigs[7]==C[carrier] and p[7]
print("schedule_independent_carrier_quadric", fixed)
print("physical_witness",dict(quadric=7, carrier=1, inject_check=1,erase_check=28, inherited_syndrome=touches))
even=collections.Counter(s for s,b in zip(sigs,p) if not b)
odd=collections.Counter(s for s,b in zip(sigs,p) if b)
def vec(n):return [(n//3**i)%3 for i in range(4)]
def enc(a):return sum((x%3)*3**i for i,x in enumerate(a))
def canon(x):
    v=vec(x); z=next(c for c in v if c);return enc([z*c for c in v])
points=list(dict.fromkeys(canon(i) for i in range(1,81)))
L={}
for i,j in itertools.combinations(points,2):
    v=vec(i); w=vec(j); ell=tuple(sorted([i,j]+[canon(enc([a+k*b for a,b in zip(v,w)])) for k in (1,2)]))
    L[ell]=ell
lines=list(L)
stars=[M(i for i,t in enumerate(lines) if p in t) for p in points]
assert set(guards)<=set(stars)
assert all(not E(a,stars) for a in q)
selected=[0,1,4,8,10,11,12,13,14,15,19,20,24,25,26,27,29,30,31,33,34,35,37,38,39]
terminal=[stars[i] for i in selected]
assert len({0}|{E(1<<c,terminal) for c in range(130)})==131
print("terminal_separator_point_indices",selected)
def audit(gaps,terminal_rounds=0):
    timeline=[]
    g=0
    for i in range(30):
       if i in gaps:
          for v in guards:
            timeline.append((v,0,1<<g));g+=1
       if i<29: timeline.append((ch[i],1<<i,0))
    for v in terminal*terminal_rounds:
        timeline.append((v,0,1<<g));g+=1
    E=collections.defaultdict(set)
    # Data phase may occur at any inter-check cut (data idle); pure cat-Z
    # can flip only this readout. Coupling faults can set both on same rail.
    # One phase-bearing event and one pure readout may be on that same gate;
    # this does not create false signatures since the combined gate Pauli exists.
    for _,bb,gg in timeline: E[gg].add((bb,-1))
    for c in range(130):
       b=g=0
       for v,bb,gg in reversed(timeline):
           E[g].add((b,c)) 
           if v>>c&1:
              b^=bb;g^=gg
              E[g].add((b,c))
    E[0].add((0,-1))
    sigsets=[set(),set(),set()]
    for e in E.values():
       e=list(e)
       for a,i in e:
         for b,j in e:
            count=0 if i==j else (1 if min(i,j)<0 else 2)
            x=a^b
            if x:sigsets[count].add(x)
    # Classes are indexed by final data-Z support size (0,1,2).
    # Each row: distinct projected masks, vulnerable inherited-single labels,
    # vulnerable inherited unordered pairs, example masks for single/pair.
    result=[]
    for xs in sigsets:
       ns=0;np=0;ws=None; wp=None
       for x in xs:
          if odd.get(x):
             ns+=odd[x];ws=x
       for a,n in even.items():
          for b,m in odd.items():
             if a^b in xs:
                np+=n*m;wp=(a,b)
       result.append((len(xs),ns,np,ws,wp))
    print(dict(gaps=gaps,terminal_rounds=terminal_rounds,classes=result),flush=True)
    return result
audit([])
audit([13,24])
audit([13,24,29])
assert all(x[1:3]==(0,0) for x in audit([13,24],2))
patterns={}
for j in range(29):
    patterns[(1<<j)^((1<<(j+1)) if j<28 else 0)]=('recycle-root',j)
    patterns[1<<j]=('fresh-rail',j)
R={v^w:(i,j) for (v,i),(w,j) in itertools.combinations(patterns.items(),2) if i[1]!=j[1]}
assert sigs[3186]==4108 and p[3186] and R[4108]==(('recycle-root',2),('fresh-rail',12))
print("reuse_readout_only_single_burst_witness",dict(quadric=3186,faults=R[4108]))
