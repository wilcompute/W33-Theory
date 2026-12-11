"""Pass 12849d -- the one capped case of the radical search: [3,5,5] reduced at 59 (norm -59), with a larger cap."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12849_radical_polytope_search.py')).read().split('results = []')[0]
src = src.replace('def closure(gs, cap=60000)', 'def closure(gs, cap=400000)')
exec(src)
F = GF(59, 1)
out = []
for cs in itertools.product(*[two_cos_roots(F, m) for m in [3, 5, 5]]):
    r = analyse([3, 5, 5], F, list(cs))
    if r: r['cosines'] = list(cs); out.append(r); print(r, flush=True)
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12849d_355_mod59.json'), 'w'), indent=1, default=str)
