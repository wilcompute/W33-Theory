"""Pass 12855h -- extend the generic-surface Frobenius statistics (pass 12855f) to primes up to 400 to separate W(E6) from
the trinification group S3 wr S3 (KL ~ 0.21 nats per prime)."""
import json, os, io, contextlib
import numpy as np
from collections import Counter
from math import log
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12855f_galois_frobenius.py')).read()
src = src.split("primes = [p for p in range(11")[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
rng = np.random.default_rng(11)          # same seed -> same generic polynomial as 12855f
poly = generic()
prev = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12855f_galois_frobenius.json')))
extra = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12855g_galois_more_groups.json')))
groups = {g: {int(k): v for k, v in d.items()} for g, d in prev['group_trace_distributions'].items()}
groups.update({g: {int(k): v for k, v in d.items()} for g, d in extra['group_trace_distributions_added'].items()})
h = Counter({int(k): v for k, v in prev['generic']['a_p_histogram'].items()})
for p in [q for q in range(200, 400) if all(q % r for r in range(2, int(q ** 0.5) + 1))]:
    n = count(poly, p); a = (n - 1 - p * p) / p - 1
    if abs(a - round(a)) < 1e-9 and abs(a) <= 6: h[int(round(a))] += 1
ll = {g: round(sum(c * log(groups[g].get(k, 1e-9)) for k, c in h.items()), 1) for g in groups}
res = dict(n_primes=sum(h.values()), histogram=dict(sorted(h.items())), loglik=ll, best=max(ll, key=ll.get))
print(res)
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12855h_generic_more_primes.json'), 'w'), indent=1)
