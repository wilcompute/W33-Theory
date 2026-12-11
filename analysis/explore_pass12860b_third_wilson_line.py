r"""Pass 12860b -- does a third Wilson line (on the torus whose fixed points triple the generations) remove the chiral exotics
of the three-generation Z3 models?  160 candidate C (3C, 3C^2/2, 3V.C, 3A.C, 3B.C integral) on top of (V, A, B) of W2_13;
Orbifolder spectra in analysis/orbifolder_runs/su9_trinification/outwl3.log; net SU(3)^3 chirality by netchiral.py."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
D = os.path.join(HERE, 'orbifolder_runs', 'su9_trinification')
parsed = json.load(open(os.path.join(D, 'wl3_parsed.json')))
su3 = json.load(open(os.path.join(D, 'wl3_su3cubed.json')))
from collections import Counter
res = {'candidates': 160, 'consistent': len(parsed), 'gauge_groups': dict(Counter(d['gauge'] for d in parsed.values()).most_common())}
res['SU3^3_survivors'] = {k: v['net'] for k, v in su3.items()}
res['cyclic_generations_in_survivors'] = sorted({min(v['net'].get('(1, 3, -3)', 0), -v['net'].get('(3, 1, -3)', 0)) for v in su3.values()})
res['exotics_remain_chiral'] = all(any(k not in ('(1, 3, -3)', '(3, -3, 1)', '(3, 1, -3)') for k in v['net']) for v in su3.values())
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12860b_third_wilson_line.json'), 'w'), indent=1)
