r"""Pass 12848h -- renormalisable Yukawas of the ten new exact three-family Z6-II models (8000-model scan, pass 12848g).
For every model and every three-family hypercharge solution: identify Q (3,2)_{1/6}, u^c (3b,1)_{-2/3}, d^c (3b,1)_{1/3},
H_u (1,2)_{1/2}, H_d (1,2)_{-1/2} (hidden singlets); keep trilinears Q x H conserving ALL U(1) charges; the Orbifolder then
imposes the space-group and R-charge rules.  Mode 'batch' writes the throttled Orbifolder script; mode 'parse' reads the logs.
"""
import re, json, os, sys, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
RUN = os.path.join(HERE, 'orbifolder_runs', 'scan27')
def parse(path):
    fields = {}; sector = None
    for line in open(path, encoding='utf-8', errors='replace'):
        m = re.match(r'\s+(\S+) Sector:', line)
        if m: sector = m.group(1); continue
        m = re.match(r'\s+(\d+) \(([^)]*)\)_l\s+U\(1\) : \(([^)]*)\)\s+(.*)$', line)
        if m:
            reps = tuple(x.strip() for x in m.group(2).split(','))
            q = tuple(F(x.strip()) for x in m.group(3).split(','))
            for name in m.group(4).split(): fields[name] = dict(reps=reps, q=q, sector=sector)
    return fields
scan = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12848g_kY_scan8000.json')))
def roles(fields, c, i3=0, i2=1):
    Y = {n: sum(F(ci) * qi for ci, qi in zip(c, f['q'])) for n, f in fields.items()}
    hid = lambda f: all(x.lstrip('-') == '1' for k, x in enumerate(f['reps']) if k not in (i3, i2))
    sel = lambda r3, r2, y: [n for n, f in fields.items() if (f['reps'][i3], f['reps'][i2]) == (r3, r2) and hid(f) and Y[n] == y]
    return dict(Q=sel('3', '2', F(1, 6)), uc=sel('-3', '1', F(-2, 3)), dc=sel('-3', '1', F(1, 3)),
                Hu=sel('1', '2', F(1, 2)), Hd=sel('1', '2', F(-1, 2))), Y
def conserved(fields, trip):
    return all(sum(x) == 0 for x in zip(*[fields[t]['q'] for t in trip]))
models = {}
for m in scan['models']:
    L = m['label']; fields = parse(os.path.join(RUN, L + '_lab_u1.log'))
    cand = set(); sols = []
    for s in m['solutions']:
        r, Y = roles(fields, s['c'], s['i3'], s['i2'])
        up = [t for t in itertools.product(r['Q'], r['uc'], r['Hu']) if conserved(fields, t)]
        dn = [t for t in itertools.product(r['Q'], r['dc'], r['Hd']) if conserved(fields, t)]
        cand |= {' '.join(t) for t in up + dn}
        sols.append(dict(kY=s['kY'], nQ=len(r['Q']), up=[' '.join(t) for t in up], down=[' '.join(t) for t in dn],
                         sectors={n: fields[n]['sector'] for n in r['Q'] + r['uc']}))
    models[L] = dict(candidates=sorted(cand), solutions=sols, n_fields=len(fields))
mode = sys.argv[1] if len(sys.argv) > 1 else 'batch'
if mode == 'batch':
    s = '#!/bin/bash\ncd ~/orbi/bin\nrun_model() {\n  L=$1; f=/tmp/s27/$L.in; log=/tmp/s27/$L.log; n=$(wc -l < $f)\n' \
        '  [ "$n" -eq 0 ] && { : > $log; return; }\n' \
        '  { printf "cd $L\\ncd couplings\\n"; cat $f; for i in $(seq 720); do sleep 5; echo; done; } | env LD_LIBRARY_PATH=$HOME/orbi/local/lib ./orbifolder s27m/$L.txt > $log 2>&1 &\n' \
        '  pid=$!; t=0\n  while [ "$(grep -c "done:" $log 2>/dev/null)" -lt "$n" ] && [ $t -lt 3500 ]; do sleep 5; t=$((t+5)); done\n' \
        '  sleep 2; kill $pid 2>/dev/null; true\n}\nexport -f run_model\nmkdir -p /tmp/s27\n'
    for L, d in models.items():
        s += "cat > /tmp/s27/%s.in <<'EOC'\n%s\nEOC\n" % (L, '\n'.join('create coupling(%s)' % c for c in d['candidates']))
        if not d['candidates']: s += ": > /tmp/s27/%s.in\n" % L
    s += "echo %s | tr ' ' '\\n' | xargs -P 3 -I{} bash -c 'run_model {}'\n" % ' '.join(models)
    s += "cp /tmp/s27/*.log '/mnt/c/Repos/Theory of Everything/analysis/orbifolder_runs/scan27/'\n"
    open(os.path.join(RUN, 'scan27_yukawa.sh'), 'w', newline='\n').write(s)
    for L, d in models.items(): print(L, len(d['candidates']), [(x['kY'], x['nQ'], len(x['up']), len(x['down'])) for x in d['solutions']][:3])
else:
    out = {}
    for L, d in models.items():
        p = os.path.join(RUN, L + '.log')
        txt = open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else ''
        done = {c.strip(): int(k) for c, k in re.findall(r'done: "create coupling\(([^)]*)\)"[^\n]*\n\s*\n?\s*(\d+) couplings created', txt)}
        allowed = {c for c, k in done.items() if k > 0}
        per = []
        for sl in d['solutions']:
            per.append(dict(kY=sl['kY'], up_allowed=sorted(set(sl['up']) & allowed), down_allowed=sorted(set(sl['down']) & allowed),
                            up_untested=sorted(set(sl['up']) - set(done)), sectors=sl['sectors']))
        kmin = min((F(x['kY']) for x in per), default=None)
        out[L] = dict(candidates=len(d['candidates']), decided=len(done), allowed=sorted(allowed), per_solution=per,
                      kY_min=str(kmin), top_at_kYmin=any(x['up_allowed'] for x in per if F(x['kY']) == kmin),
                      top_at_any_kY=sorted({x['kY'] for x in per if x['up_allowed']}, key=F))
        print(L, 'kYmin', kmin, 'decided', len(done), '/', len(d['candidates']), 'top@kYmin', out[L]['top_at_kYmin'], 'top levels', out[L]['top_at_any_kY'])
    json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12848h_scan27_yukawa.json'), 'w'), indent=1)
if mode == 'parse':
    # texture summary at the minimal k_Y: generic ranks with a single light H_u / H_d, and top-bottom doublet overlap
    import numpy as np
    def ranks(trips):
        byH = {}
        for t in trips:
            a, b, h = t.split(); byH.setdefault(h, set()).add((a, b))
        best = (0, None)
        for h, pairs in byH.items():
            Qs = sorted({a for a, _ in pairs}); Xs = sorted({b for _, b in pairs})
            M = np.zeros((len(Qs), len(Xs)))
            rng = np.random.default_rng(1)
            for a, b in pairs: M[Qs.index(a), Xs.index(b)] = rng.normal()
            r = np.linalg.matrix_rank(M)
            if r > best[0]: best = (r, h)
        return best, {a for t in trips for a in [t.split()[0]]}
    summ = {}
    for L, v in out.items():
        km = F(v['kY_min']); rows = []
        for sl in v['per_solution']:
            if F(sl['kY']) != km: continue
            (ru, hu), Qu = ranks(sl['up_allowed']); (rd, hd), Qd = ranks(sl['down_allowed'])
            rows.append(dict(up_rank=int(ru), down_rank=int(rd), up_Q=sorted(Qu), down_Q=sorted(Qd),
                             top_doublets_also_down=bool(Qu & Qd),
                             up_sectors=sorted({sl['sectors'].get(t.split()[0], '?') + '/' + sl['sectors'].get(t.split()[1], '?') for t in sl['up_allowed']})))
        summ[L] = dict(kY_min=v['kY_min'], solutions=rows)
        print(L, v['kY_min'], [(r['up_rank'], r['down_rank'], r['top_doublets_also_down'], r['up_sectors']) for r in rows])
    full = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12848h_scan27_yukawa.json')))
    full['_summary_at_kYmin'] = summ
    json.dump(full, open(os.path.join(ROOT, 'data', 'explore_pass12848h_scan27_yukawa.json'), 'w'), indent=1)
