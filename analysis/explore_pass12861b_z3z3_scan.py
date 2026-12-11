r"""Pass 12861b -- Z3 x Z3 (SU(3)^3 lattice, no Wilson lines) scan for a three-generation trinification spectrum without chiral
exotics: 300 random modular-invariant shift pairs (z3z3.py), Orbifolder spectra (zz_all.log), every triple and orientation of
SU(3) factors tested for n cyclic 27s (trin_scan.py) and for the remaining net chirality under that SU(3)^3."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(HERE, 'orbifolder_runs', 'su9_trinification', 'zz_trin.json')))
hits = {(h['model'], tuple(h['factors'])): h for h in d['trinification_hits']}
res = {'generated': 300, 'consistent': d['consistent'], 'models_with_cyclic_trinification': len({h['model'] for h in hits.values()}),
       'generation_numbers': sorted({h['generations'] for h in hits.values()}),
       'clean_three_generation_models': sum(1 for h in hits.values() if h['generations'] == 3 and not h['other_chiral']),
       'examples': [dict(model=h['model'], gauge=h['gauge'], other_chiral=h['other_chiral']) for h in list(hits.values())[:3]]}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12861b_z3z3_scan.json'), 'w'), indent=1)
