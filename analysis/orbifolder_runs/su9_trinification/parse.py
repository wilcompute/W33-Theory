import re, sys, collections, json
txt = open(sys.argv[1]).read()
blocks = re.split(r'=== MODEL (\S+) ===', txt)
res = {}
for lab, body in zip(blocks[1::2], blocks[2::2]):
    m = re.search(r'print summary\s*\n\s*Gauge group in vev-configuration "TestConfig1": (.*)\n', body)
    if not m: continue
    gg = m.group(1).strip()
    reps = re.findall(r'^\s*(\d+) \(([^)]*)\)_l', body, re.M)
    res[lab] = dict(gauge=gg, reps=[(int(n), [x.strip() for x in r.split(',')]) for n, r in reps])
def su3_factors(gg):
    first = gg.split(' and ')[0]
    return [i for i, f in enumerate(first.split(' x ')) if f.strip() == 'SU(3)']
out = {}
for lab, d in res.items():
    fs = su3_factors(d['gauge'])
    net = collections.Counter()
    for n, r in d['reps']:
        vals = r
        nz = [(i, vals[i]) for i in fs if i < len(vals) and vals[i] not in ('1',)]
        others = 1
        for i, v in enumerate(vals):
            if i not in [k for k, _ in nz]:
                try: others *= abs(int(v.split('_')[0]))
                except: pass
        if len(nz) == 2 and all(abs(int(v)) == 3 for _, v in nz):
            (i, a), (j, b) = nz
            s = (1 if int(a) > 0 else -1, 1 if int(b) > 0 else -1)
            if s[0] != s[1]:
                key = (i, j) if s == (1, -1) else (j, i)
                net[key] += n * others
                # (3_i, 3bar_j) counts +1 for ordered pair (i,j)
    chiral = {f'{i}->{j}': net[(i, j)] - net[(j, i)] for i in fs for j in fs if i < j}
    out[lab] = dict(gauge=d['gauge'], chiral_bifund=chiral)
json.dump(out, open(sys.argv[2], 'w'), indent=1)
for lab, d in out.items():
    vals = [abs(v) for v in d['chiral_bifund'].values() if v]
    if vals and min(vals) == 3: print(lab, d['gauge'], d['chiral_bifund'])
print(len(out), collections.Counter(d['gauge'] for d in out.values()).most_common(8))
