#!/usr/bin/env python3
"""Exact inverse-spectrum certificate for the 42 Heawood dart modes."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json

SHIFTS = (0, 6, 4)
EDGES = [(m, 7+(m+s)%7) for m in range(7) for s in SHIFTS]
ARCS = [(u, v) for u, v in EDGES for u, v in ((u,v),(v,u))]
STAR = {v: sorted(u for u,w in ARCS if v == w) for v in range(14)}

def faces(mask):
    nxt = {}
    for u,v in ARCS:
        star = STAR[v]
        step = -1 if mask >> v & 1 else 1
        nxt[u,v] = v,star[(star.index(u)+step)%3]
    unseen = set(ARCS)
    out = []
    while unseen:
        start = a = min(unseen)
        walk = []
        while a in unseen:
            walk.append(a)
            unseen.remove(a)
            a = nxt[a]
        assert a == start
        out.append(walk)
    return out

def rank(rows):
    basis = {}
    for row in rows:
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i in basis:
                row = [(a-x*b)%3 for a,b in zip(row,basis[i])]
            else:
                basis[i] = [(x*a)%3 for a in row]
                break
    return len(basis)

def exponent(profile):
    acc = Counter()
    for length,a,b in profile:
        acc[length] += 2*a-b
        acc[3*length] += b
    return tuple(sorted((k,v) for k,v in acc.items() if v))

def angle_signature(profile):
    ans = []
    for length,a,b in profile:
        for j in range(length):
            for t,cnt in [(0,a),(1,b)]:
                theta = Fraction(3*j+t,3*length)
                ans.extend([min(theta,1-theta)]*cnt)
    return tuple(sorted(ans))

def canonical(profile):
    a = Counter({l:x for l,x,y in profile})
    b = Counter({l:y for l,x,y in profile})
    for l in range(42,17,-2):
        if l%3==0:
            count = a[l]
            a[l]=0
            a[l//3]+=count
            b[l//3]+=2*count
    return tuple((l,a[l],b[l]) for l in sorted(set(a)|set(b)) if a[l] or b[l])

def main():
    profiles_by_geometry = defaultdict(list)
    for mask in range(1<<14):
        walks = faces(mask)
        ws = [set(w) for w in walks]
        rows = [[(int((u,v) in w)-int((v,u) in w))%3 for u,v in EDGES] for w in ws]
        assert rank(rows) == len(walks)-1
        lengths = tuple(sorted(map(len,walks)))
        assert sum(lengths)==42 and min(lengths)>=6 and all(x%2==0 for x in lengths)
        profiles_by_geometry[lengths].append(mask)
    assert Counter((9-len(k))//2 for k,ms in profiles_by_geometry.items() for m in ms) == {1:16,2:1008,3:10880,4:4480}
    classes = defaultdict(list)
    checking = {}
    for lengths,masks in profiles_by_geometry.items():
        items = sorted(Counter(lengths).items())
        for twists in product(*(range(n+1) for l,n in items)):
            if sum(twists)==1:
                continue
            profile = tuple((l,n-b,b) for (l,n),b in zip(items,twists))
            key = exponent(profile)
            direct = angle_signature(profile)
            assert checking.setdefault(direct,key)==key
            classes[key].append(dict(genus=(9-len(lengths))//2, profile=profile, mask=masks[0],
                                     mask_multiplicity=len(masks)))
    assert len(checking)==len(classes)
    for rows in classes.values():
        assert len({canonical(x['profile']) for x in rows})==1
    # Exact no-flux spectra determine face lengths, and joint harmonic spectra
    # with the no-flux control separate every possible *unsigned* flux profile.
    assert len({(tuple((l,a+b) for l,a,b in row['profile']),key)
                for key,rows in classes.items() for row in rows})==sum(map(len,classes.values()))
    # Uniform random edge flux gives uniform face profiles on sum(s)=0.
    # Use 2*Re(Tr U**m) to compute exact integer second moments.
    variance_fingerprints = {}
    for lengths in profiles_by_geometry:
        F = len(lengths)
        runs = [x+((-sum(x))%3,) for x in product(range(3),repeat=F-1)]
        N = len(runs)
        key = []
        for m in range(1,43):
            samples = [sum(l*(2 if (m//l)*f%3==0 else -1)
                           for l,f in zip(lengths,fluxes) if m%l==0)
                       for fluxes in runs]
            doubled_var = 2*sum(l*l for l in lengths if m%l==0 and (m//l)%3) if F>1 else 0
            assert N*sum(x*x for x in samples)-sum(samples)**2 == N*N*doubled_var
            key.append(doubled_var)
        assert tuple(key) not in variance_fingerprints
        variance_fingerprints[tuple(key)] = lengths
    multi = [rows for rows in classes.values() if len(rows)>1]
    out = dict(length_partitions=len(profiles_by_geometry), total_unsigned_profiles=sum(map(len,classes.values())),
               spectral_classes=len(classes), isospectral_nonsingletons=len(multi),
               class_size_hist=sorted(Counter(map(len,classes.values())).items()),
               collision_genus_hist=sorted(Counter(tuple(sorted({r['genus'] for r in rows})) for rows in multi).items()),
               variance_profiles=len(variance_fingerprints), collisions=multi)
    print(json.dumps(out,indent=2))
if __name__=='__main__':
    main()
