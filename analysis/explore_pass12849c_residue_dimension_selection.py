r"""Pass 12849c -- dimension selection on a W(3,3) residue.  In the C~3 building of Sp6(Q3) every edge residue is W(3,3); a
flat continuation through the edge is a choice of apartment (octagon of the incidence graph), so a spanning 2-factor of the
incidence graph made of 10 octagons is a residue that is 'flat everywhere' (a 3-D Euclidean continuation), while long cycles are
the tree-like / hyperbolic alternative.  Energy on spanning 2-factors F:
     E(F) = - Tr sqrt(2 - A_F) - K * N_8(F),    Tr sqrt(2 - A_{C_n}) = 2 cot(pi / 2n)   (fermion sea of a cycle)
Ground states: exact comparison of a Hamiltonian 80-cycle (exists? CP-SAT), mixed k octagons + one cycle, and octagon tilings.
Finite temperature: Metropolis on alternating-octagon flips (proposal 1/d, detailed balance with the flip degree).
"""
import json, os, random, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12845b_flip_perron_dmc.py')).read().split('rnd = random.Random(1); res = {}')[0]
exec(src)
def ferm(n): return 2.0 / math.tan(math.pi / (2 * n))
def energy(cyc, K): return -sum(ferm(n) for n in cyc) - K * sum(1 for n in cyc if n == 8)
res = {}
# Hamiltonian 2-factor via CP-SAT circuit
from ortools.sat.python import cp_model
nodes = [('p', p) for p in range(40)] + [('l', l) for l in range(40)]; nid = {v: i for i, v in enumerate(nodes)}
m = cp_model.CpModel(); arcs = []; lits = {}
for e, (p, l) in enumerate(flags):
    a, b = nid[('p', p)], nid[('l', l)]
    x = m.NewBoolVar(''); y = m.NewBoolVar(''); arcs += [(a, b, x), (b, a, y)]; lits[e] = (x, y)
m.AddCircuit(arcs)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 60; st = s.Solve(m)
res['hamiltonian_cycle_exists'] = st in (cp_model.OPTIMAL, cp_model.FEASIBLE)
Fham = np.array([bool(s.Value(lits[e][0]) or s.Value(lits[e][1])) for e in range(160)]) if res['hamiltonian_cycle_exists'] else None
if Fham is not None: res['hamiltonian_cycles_structure'] = cycles(Fham)
# exact ground-state competition among (k octagons + one cycle of length 80-8k), k = 0..8, and k = 10
Kc_list = {}
cands = {k: [8] * k + ([80 - 8 * k] if k < 10 else []) for k in list(range(0, 9)) + [10]}
res['ferm_tiling'] = round(10 * ferm(8), 6); res['ferm_hamiltonian'] = round(ferm(80), 6)
Kc = (ferm(80) - 10 * ferm(8)) / 10; res['K_c_per_apartment'] = round(Kc, 6)
grid = np.linspace(0, 0.3, 301)
gs = [min(cands, key=lambda k: energy(cands[k], K)) for K in grid]
res['ground_state_k_vs_K'] = sorted(set(gs))
res['intermediate_ever_wins'] = any(k not in (0, 10) for k in gs)
# Metropolis on flips
def metropolis(F0, K, beta, steps, rnd):
    w = Walker(F0); cyc = cycles(w.F); E = energy(cyc, K); n8 = []; nc = []
    for t in range(steps):
        d0 = w.deg()
        if d0 == 0: break
        k = rnd.choice(np.nonzero(w.flip)[0].tolist()); c = O[k]
        Fold = w.F.copy(); flold = w.flip.copy()
        w.F[c] = ~w.F[c]; a = aff[k]; w.flip[a] = alt_mask(w.F, a)
        cyc2 = cycles(w.F); E2 = energy(cyc2, K); d1 = w.deg()
        if rnd.random() < min(1.0, (d0 / d1) * math.exp(-beta * (E2 - E))):
            cyc, E = cyc2, E2
        else:
            w.F, w.flip = Fold, flold
        if t > steps // 3: n8.append(sum(1 for n in cyc if n == 8)); nc.append(len(cyc))
    return float(np.mean(n8)), float(np.mean(nc)), int(min(nc)), int(max(n8))
rnd = random.Random(5)
starts = [random_2factor(4100 + i) for i in range(3)]
mc = {}
for beta in (5.0, 30.0):
    for K in (0.0, 0.08, 0.12, 0.14, 0.18, 0.25):
        vals = [metropolis(F, K, beta, 4000, rnd) for F in starts]
        mc['beta=%g,K=%g' % (beta, K)] = dict(mean_N8=round(np.mean([v[0] for v in vals]), 3), mean_cycles=round(np.mean([v[1] for v in vals]), 3),
                                              min_cycles=min(v[2] for v in vals), max_N8=max(v[3] for v in vals))
        print(beta, K, mc['beta=%g,K=%g' % (beta, K)], flush=True)
res['metropolis'] = mc
print(json.dumps({k: v for k, v in res.items() if k != 'metropolis'}, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12849c_residue_dimension_selection.json'), 'w'), indent=1, default=str)
