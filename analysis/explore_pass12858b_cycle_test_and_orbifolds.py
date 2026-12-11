r"""Pass 12858b -- (i) cheapest imaginarity experiment: one Witting triangle + cycle test (Oszmaniec-Brod-Galvao); P(0) =
(1 + Im Delta)/2 with the phase gate, so N >= (5/|Im Delta|)^2 shots for 5 sigma (binomial, var <= 1); white noise of
visibility v on each state multiplies Im Delta by v^3.  Equivalently Delta = <a|P_b P_c|a> is a Kirkwood-Dirac quasi-
probability of one Witting state over two Witting bases, measurable by weak measurement on a single photon.
(ii) summary of the Orbifolder runs in analysis/orbifolder_runs/su9_trinification (Z3 on SU(3)^3, E8 x E8)."""
import json, os, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
rows = []
for cls, im in (('90deg (hyperbolic line)', 1 / 3 ** 1.5), ('30deg', 0.5 / 3 ** 1.5)):
    for v in (1.0, 0.95, 0.9):
        x = im * v ** 3
        rows.append(dict(triangle=cls, visibility=v, Im_Delta=round(x, 5), shots_5sigma=int(np.ceil((5 / x) ** 2))))
res['cycle_test'] = rows
res['compare_rank_witness_photons'] = 60000
D = os.path.join(HERE, 'orbifolder_runs', 'su9_trinification')
def summ(log, labels):
    txt = open(os.path.join(D, log)).read(); out = {}
    for L in labels:
        parts = txt.split(f'=== MODEL {L} ===')
        if len(parts) < 3: out[L] = 'not loaded (inconsistent Wilson lines)'; continue
        b = parts[2].split('=== MODEL')[0]
        gg = re.search(r'print summary\s*\n\s*Gauge group in vev-configuration "TestConfig1": (.*)\n', b).group(1).strip()
        reps = re.findall(r'^\s*(\d+) \(([^)]*)\)_l\s*(?:U\(1\) : \(([^)]*)\))?', b, re.M)
        out[L] = dict(gauge=gg, spectrum=[f'{n} ({r.strip()})' + (f' q=({q.strip()})' if q else '') for n, r, q in reps])
    return out
res['SE_Q0_SU9'] = summ('out.log', ['SE', 'Q0', 'SU9a', 'SU9b'])
res['one_wilson_line'] = summ('outwl.log', ['SEWL1'])
m13 = summ('outwl2.log', ['W2_13'])['W2_13']
res['two_wilson_lines_W2_13'] = m13
neutral_tri = [s for s in m13['spectrum'] if s.endswith('q=(0,    0,    0)') or 'q=(0, 0, 0)' in s.replace('  ', ' ')]
res['W2_13_U1_neutral_reps'] = neutral_tri
parsed = json.load(open(os.path.join(D, 'wl2_parsed.json'))) if os.path.exists(os.path.join(D, 'wl2_parsed.json')) else {}
res['two_WL_scan'] = {'models_generated': 120, 'models_consistent': len(parsed),
                      'SU3^3xSO14xU1^3_with_cyclic_3_generations': sum(1 for d in parsed.values() if d['gauge'].startswith('SU(3) x SU(3) x SU(3) and SO(14)'))}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12858b_cycle_test_and_orbifolds.json'), 'w'), indent=1)
