import re, sys, json, itertools, collections
txt = open(sys.argv[1]).read()
labs = []
for lab in re.findall(r'=== MODEL (\S+) ===', txt):
    if lab not in labs: labs.append(lab)
out = {}; best = []
for lab in labs:
    parts = txt.split(f'=== MODEL {lab} ===')
    if len(parts) < 3: continue
    b = parts[2].split('=== MODEL')[0]
    m = re.search(r'print summary\s*\n\s*Gauge group in vev-configuration "TestConfig1": (.*)\n', b)
    if not m: continue
    gg = m.group(1).strip()
    facs = [f.strip() for part in gg.split(' and ') for f in part.split(' x ') if not f.strip().startswith('U(1)')]
    reps = []
    for n, r in re.findall(r'^\s*(\d+) \(([^)]*)\)_l', b, re.M):
        v = [int(re.match(r'\s*(-?\d+)', x).group(1)) for x in r.split(',')]
        reps.append((int(n), v))
    su3 = [i for i, f in enumerate(facs) if f == 'SU(3)']
    for tri in itertools.combinations(su3, 3):
        for orient in itertools.permutations(tri):
            i, j, k = orient
            net = collections.Counter()
            for n, v in reps:
                vis = tuple(v[x] for x in tri)
                if all(abs(x) == 1 for x in vis): continue
                hd = 1
                for x in range(len(v)):
                    if x not in tri: hd *= abs(v[x])
                conj = tuple(-x if abs(x) == 3 else x for x in vis)
                c = max(vis, conj); net[c] += n * hd * (1 if c == vis else -1)
            net = {kk: vv for kk, vv in net.items() if vv}
            # cyclic 27: (3_i,3b_j),(3_j,3b_k),(3_k,3b_i)
            def key(a, bb):
                t = [1, 1, 1]; t[tri.index(a)] = 3; t[tri.index(bb)] = -3; t = tuple(t)
                cj = tuple(-x if abs(x) == 3 else x for x in t); c = max(t, cj); return c, (1 if c == t else -1)
            ks = [key(i, j), key(j, k), key(k, i)]
            gens = [net.get(c, 0) * s for c, s in ks]
            if min(gens) > 0 and len(set(gens)) == 1:
                rest = dict(net)
                for (c, s) in ks: rest[c] = rest.get(c, 0) - s * gens[0]
                rest = {str(kk): vv for kk, vv in rest.items() if vv}
                best.append((lab, gg, tri, gens[0], rest))
    out[lab] = gg
print('consistent', len(out))
seen = set()
for lab, gg, tri, n, rest in best:
    if (lab, tri) in seen: continue
    seen.add((lab, tri)); print(lab, gg, tri, 'generations', n, 'other chiral:', rest if rest else 'NONE')
json.dump({'consistent': len(out), 'trinification_hits': [dict(model=l, gauge=g, factors=list(t), generations=n, other_chiral=r) for l, g, t, n, r in best]}, open(sys.argv[2], 'w'), indent=1)
