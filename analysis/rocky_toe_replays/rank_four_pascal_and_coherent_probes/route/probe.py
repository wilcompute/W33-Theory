"""Certify endpoint-only first-return probe and pivot chooser on the Heawood graph."""
from collections import Counter
from functools import cache
import json
import rotor as r

ordered=[sorted((j for _,j,_ in js),key=lambda j:j%3) for js in r.links]
def walk(mask,root,inlet):
    v=root
    j=inlet
    path=[]
    while True:
        row=ordered[v]
        out=row[(row.index(j)+1-2*(mask>>v&1))%3]
        a,b=r.edges[out]
        s=1 if a==v else -1
        path.append((out,s))
        v=b if s==1 else a
        if v==root:return out,path
        j=out

def probe(mask,v):
    I=ordered[v]
    P={j:walk(mask,v,j)[0] for j in I[:2]}
    P[I[2]]=next(iter(set(I)-set(P.values())))
    return P

def pick(mask,v,P):
    I=ordered[v]
    if sum(P[j]==j for j in I)!=1:
        return None
    k=1-2*(mask>>v&1)
    p,=[j for i,j in enumerate(I) if P[j]==I[(i+k)%3]]
    return p,1 if r.edges[p][1]==v else -1

def reduce(row,bas):
    v=row[:]
    for i,r in bas.items():
        a=v[i]
        if a:v=[(x-a*y)%3 for x,y in zip(v,r)]
    return v

@cache
def state(mask):
    F=r.faces(mask)
    bas={}
    for f in F:
        z=reduce([f[j]%3 for j in r.chords],bas)
        if any(z):
            k=next(i for i,x in enumerate(z) if x)
            bas[k]=[(x*z[k])%3 for x in z]
    return F,bas

counts=Counter()
max_read=max_pair=changed=0
for a in range(1<<14):
    fa,ba=state(a)
    for v,I in enumerate(ordered):
        b=a^(1<<v)
        fb,bb=state(b)
        P=probe(a,v)
        choice=pick(a,v,P)
        assert (choice is not None)==(sum(P[j]==j for j in I)==1)
        lengths=[len(walk(a,v,j)[1]) for j in I]
        assert min(lengths)>=6 and sum(lengths)<=42
        max_pair=max(max_pair,sum(lengths[:2]))
        max_read=max(max_read,*lengths)
        if choice is None:
            if len(fa)==len(fb):
                assert sorted(fa)==sorted(fb)
            continue
        assert len(fa)==len(fb)
        p,sign=choice
        q,W=walk(a,v,p)
        assert q==P[p] and not any(j==p for j,_ in W)
        ell=[sum(w for j,w in W if i==j)%3 for i in r.chords]
        constrained=bool(any(reduce(ell,ba)))
        changed+=constrained
        counts[(9-len(fa))//2,constrained]+=1
        for f in fb:
            assert not any(reduce([(f[i]+sign*f[p]*t)%3 for i,t in zip(r.chords,ell)],ba))
        assert (not any(any(reduce([f[i]%3 for i in r.chords],ba)) for f in fb)) == (not constrained)

assert changed==102144
witness={}
for a in (2,5,21,130):
    P=probe(a,7)
    witness[a]={'return_perm':P,'pick':pick(a,7,P)}
assert witness[2]['pick']==(0,1)
assert witness[5]['pick']==(11,1)
assert witness[21]['pick']==(4,1)

out={'directed_counts':{f'genus_{g}_changed_{b}':n for (g,b),n in sorted(counts.items())},
     'states_times_roots':(1<<14)*14,'max_read_ticks':max_read,'max_two_first_returns_ticks':max_pair,
     'witnesses':witness}
print(json.dumps(out,indent=2))
