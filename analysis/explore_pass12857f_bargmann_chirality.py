r"""Pass 12857f -- geometric (Bargmann) phases of the 40 Witting states.
Transition probabilities |<a|b>|^2 (all contextuality / rank witnesses) cannot tell the configuration from its complex
conjugate.  The 3rd-order Bargmann invariant D(a,b,c) = <a|b><b|c><c|a> is unitary invariant, measurable by a cycle test,
and conjugation sends D -> conj(D).  For all triples of pairwise non-orthogonal Witting rays (pairwise non-collinear points of
W(3,3)): distribution of arg D; dependence on W(3,3) data (number of points collinear with all three = |{a,b,c}^perp|);
is the phase a W(E6)-geometric invariant (constant on combinatorial classes up to the global orientation)?  (Unitary vs antiunitary action of W(E6): pass 12857g.)"""
import json, os, itertools
import numpy as np
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
exec(src)
V = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
G = np.array([[np.vdot(V[a], V[b]) for b in range(40)] for a in range(40)])
orth = np.abs(G) < 1e-9
res = {'overlap_moduli': sorted({round(float(abs(G[a, b])), 6) for a in range(40) for b in range(40) if a != b})}
deg = orth.sum(1) - 0
res['orthogonal_degree'] = sorted(set(int(orth[a].sum()) for a in range(40)))
w = np.exp(2j * np.pi / 3)
cls = defaultdict(Counter)
phases = Counter()
for a, b, c in itertools.combinations(range(40), 3):
    if orth[a, b] or orth[b, c] or orth[a, c]: continue
    D = G[a, b] * G[b, c] * G[c, a]
    ph = int(round(np.degrees(np.angle(D))))               # exact multiples of 30 degrees
    perp = int(sum(1 for d in range(40) if orth[a, d] and orth[b, d] and orth[c, d]))
    cls[perp][ph] += 1; phases[ph] += 1
res['triangles'] = sum(phases.values())
res['phase_hist_degrees'] = dict(sorted(phases.items()))
res['phase_by_common_perp'] = {k: dict(sorted(v.items())) for k, v in sorted(cls.items())}
res['nonreal_fraction'] = round(sum(v for k, v in phases.items() if k % 180) / sum(phases.values()), 4)
# |Im D| maximum (cycle-test signal)
res['max_|Im D|'] = round(max(abs((G[a, b] * G[b, c] * G[c, a]).imag) for a, b, c in itertools.combinations(range(40), 3)), 6)
# is the configuration unitarily equivalent to its conjugate (as a labelled set up to relabelling)?  Invariant test: the
# multiset of Bargmann phases is conjugation-invariant iff hist(ph) = hist(-ph); stronger: for the labelled configuration the
# cyclic orientation class (phase of triangles) under the automorphism group
res['hist_symmetric_under_conjugation'] = all(phases[k] == phases[-k] for k in phases)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12857f_bargmann_chirality.json'), 'w'), indent=1)
