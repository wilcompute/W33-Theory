r"""Pass 12848 -- N71 beyond trilinear order: which Q d^c H_d s^n and Q u^c H_u s^n are allowed by all nine U(1)s?

Parses the N71 massless spectrum (orbifolder print summary, analysis/orbifolder_runs/N71_lab_u1.log), builds the
k_Y = 2 hypercharge, and enumerates Yukawa-type monomials  Q_i x_j H_k s_1 ... s_n  (n <= NMAX) with SM- and
hidden-singlet fields s that conserve ALL nine U(1) charges (anomalous one included).  Candidates are then written
as an orbifolder batch (create coupling) so that the space-group and R-charge rules are imposed by the Orbifolder.
"""
import re, json, os, sys, itertools
from fractions import Fraction as F
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
LOG = os.path.join(HERE, 'orbifolder_runs', 'N71_lab_u1.log')
NMAX = int(os.environ.get('NMAX', '3'))

def parse(path):
    fields = {}; sector = None
    for line in open(path, encoding='utf-8', errors='replace'):
        m = re.match(r'\s+(\S+) Sector:', line)
        if m: sector = m.group(1); continue
        m = re.match(r'\s+(\d+) \(([^)]*)\)_l\s+U\(1\) : \(([^)]*)\)\s+(.*)$', line)
        if m:
            reps = tuple(int(x) for x in m.group(2).split(','))
            q = tuple(F(x.strip()) for x in m.group(3).split(','))
            for name in m.group(4).split():
                fields[name] = dict(reps=reps, q=q, sector=sector)
    return fields

fields = parse(LOG)
sol = [s for s in json.load(open(os.path.join(ROOT, 'data', 'explore_pass12847d_kY_newscan.json')))['models'][0]['solutions']
       if s['kY'] == '2'][0]
c = [F(x) for x in sol['c']]
Y = {n: sum(ci * qi for ci, qi in zip(c, f['q'])) for n, f in fields.items()}

def cls(rep, y):
    a, b = rep[0], rep[1]
    return (a, b, y)
Q = [n for n, f in fields.items() if f['reps'][:2] == (3, 2) and Y[n] == F(1, 6)]
Qbar = [n for n, f in fields.items() if f['reps'][:2] == (-3, 2)]
uc = [n for n, f in fields.items() if f['reps'][:2] == (-3, 1) and Y[n] == F(-2, 3)]
dc = [n for n, f in fields.items() if f['reps'][:2] == (-3, 1) and Y[n] == F(1, 3)]
Hu = [n for n, f in fields.items() if f['reps'][:2] == (1, 2) and Y[n] == F(1, 2)]
Hd = [n for n, f in fields.items() if f['reps'][:2] == (1, 2) and Y[n] == F(-1, 2)]
S = [n for n, f in fields.items() if all(abs(r) == 1 for r in f['reps']) and Y[n] == 0]
print('Q', Q, 'Qbar', Qbar); print('uc', uc); print('dc', dc); print('Hu', Hu); print('Hd', Hd); print('#S', len(S))

key = lambda v: tuple(v)
def add(a, b): return tuple(x + y for x, y in zip(a, b))
zero = tuple(F(0) for _ in range(9))
# distinct charge vectors of singlets (fields with identical charges are degenerate copies)
byq = defaultdict(list)
for s in S: byq[fields[s]['q']].append(s)
qs = list(byq)
sums = defaultdict(list)          # charge sum -> list of tuples of charge-class indices (multiset)
for n in range(0, NMAX + 1):
    for combo in itertools.combinations_with_replacement(range(len(qs)), n):
        v = zero
        for i in combo: v = add(v, qs[i])
        sums[v].append(combo)

def find(a, b, h):
    r = add(add(fields[a]['q'], fields[b]['q']), fields[h]['q'])
    need = tuple(-x for x in r)
    return sums.get(need, [])

res = {'Y': {n: str(Y[n]) for n in Q + uc + dc + Hu + Hd}, 'singlet_classes': [[str(x) for x in q] for q in qs],
       'singlet_class_fields': [byq[q] for q in qs], 'up': {}, 'down': {}}
batch = []
for tag, xs, hs in (('up', uc, Hu), ('down', dc, Hd)):
    for a in Q:
        for b in xs:
            for h in hs:
                combos = find(a, b, h)
                if combos:
                    minimal = min(len(cmb) for cmb in combos)
                    res[tag]['%s %s %s' % (a, b, h)] = [[byq[qs[i]][0] for i in cmb] for cmb in combos]
                    for cmb in combos:
                        batch.append(' '.join([a, b, h] + [byq[qs[i]][0] for i in cmb]))
for tag in ('up', 'down'):
    print(tag, 'U(1)-allowed (order<=%d):' % (3 + NMAX))
    for k, v in sorted(res[tag].items(), key=lambda kv: min(len(x) for x in kv[1])):
        print('  ', k, '->', v[:4], '...' if len(v) > 4 else '')
# singlet-only gauge invariant monomials (for D-flat directions), up to degree 4
gim = [list(cmb) for cmb in itertools.chain.from_iterable(
    itertools.combinations_with_replacement(range(len(qs)), n) for n in range(2, 5))
       if all(sum(qs[i][k] for i in cmb) == 0 for k in range(9))]
res['singlet_GIMs_deg_le_4'] = [[byq[qs[i]][0] for i in g] for g in gim]
print('singlet GIMs (deg<=4):', len(gim), res['singlet_GIMs_deg_le_4'][:10])
res['batch'] = batch
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12848_N71_higher_order_u1.json'), 'w'), indent=1)
print('batch size', len(batch))
