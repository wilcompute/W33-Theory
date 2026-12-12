r"""Pass 12897a (step 1) -- a sufficient stability test for the hidden rank-2 extensions 0 -> L' -> E -> L'^-1 -> 0 (12896b).
A line subsheaf N of E destabilises iff mu(N) >= 0 and H^0(E (x) N^-1) != 0.  From 0 -> L'-N -> E-N -> -L'-N -> 0 and mu(L') < 0:
H^0(L'-N) = 0 for mu(N) >= 0 (negative slope, nontrivial), so H^0(E-N) injects into H^0(-L'-N), which can be nonzero only if
mu(-L'-N) >= 0, i.e. 0 <= mu(N) <= |mu(L')| (N = 0 included: needs h^0(L'^-1) = 0, or the section must fail to lift).
Sufficient: h^0(-L'-N) = 0 (forced upper bound) for every N in a box with 0 <= mu(N) <= |mu(L')|.  J: the sampled point of the visible
slope-zero locus with smallest |mu(L')| (sign of L' chosen so mu(L') < 0).  Box: N in [-3,3]^6.  Stability for N outside the box is
not covered; this is a certificate within the box only."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12896b_hidden_extension.py')).read().split("out = []")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12896b_hidden_extension.py'), '__name__': 'x'}
exec(src, g)
T, locus_samples, X_cohom, Acone = g['T'], g['locus_samples'], g['X_cohom'], g['_find'](g, 'Acone')
prev = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12896b_hidden_extension.json')))
box = np.array([v for v in itertools.product(range(-3, 4), repeat=6)], float)
rows = []
for d in prev['details']:
    if not d.get('hit'): continue
    Lp = np.array(d['hit']['hidden_Lprime'], float)
    Js = locus_samples(d['L'][0], d['L'][1], n=20)
    mus = np.array([np.einsum('ijk,i,j,k->', T, Lp, J, J) for J in Js])
    k = int(np.argmin(np.abs(mus))); J = Js[k]
    if mus[k] > 0: Lp = -Lp; mus = -mus
    muL = mus[k]
    muN = np.einsum('ijk,ni,j,k->n', T, box, J, J)
    window = box[(muN >= -1e-12) & (muN <= abs(muL) + 1e-12)]
    bad = []
    for N in window:
        lo, hi = X_cohom(-Lp - N)
        if hi[0] > 0: bad.append(dict(N=[int(a) for a in N], h0_upper=int(hi[0]), h0_lower=int(lo[0])))
    rows.append(dict(L=d['L'], Lprime=[int(a) for a in Lp], mu_Lprime=float(muL), window_size=int(len(window)),
                     possibly_destabilising=len(bad), forced_destabilising=sum(1 for b in bad if b['h0_lower'] > 0), certified_in_box=(len(bad) == 0), examples=bad[:3]))
res = dict(models=len(rows), certified_in_box=sum(r['certified_in_box'] for r in rows),
           with_forced_destabiliser=sum(1 for r in rows if r['forced_destabilising'] > 0), rows=rows)
print(json.dumps({k: v for k, v in res.items() if k != 'rows'}, indent=1))
for r in rows[:5]: print({k: r[k] for k in ('Lprime', 'mu_Lprime', 'window_size', 'possibly_destabilising', 'forced_destabilising')})
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12897a_hidden_extension_stability.json'), 'w'), indent=1, default=str)
