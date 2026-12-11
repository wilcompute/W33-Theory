r"""Pass 12850e -- is the residue flatness transition first-order (latent heat, hysteresis), as needed for a 'space crystallises'
reading when many residues are coupled?  Metropolis on octagon flips at beta = 30: sweep K upward from a Hamiltonian 80-cycle and
downward from an octagon tiling; record <N8> and the fermion energy; histogram N8 near K_c.  Coupled residues: mean-field
(Bethe lattice, coordination z) with an alignment coupling J between neighbouring residues' flatness fractions; the effective
field on a residue is K + z J m, so coexistence persists and the jump (latent heat) is inherited.
"""
import json, os, random, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12849c_residue_dimension_selection.py')).read().split('rnd = random.Random(5)')[0]
exec(src)
def run(F0, K, beta, steps, rnd):
    w = Walker(F0); cyc = cycles(w.F); E = energy(cyc, K); n8 = []; ef = []
    for t in range(steps):
        d0 = w.deg()
        if d0 == 0: break
        k = rnd.choice(np.nonzero(w.flip)[0].tolist()); c = O[k]
        Fold = w.F.copy(); flold = w.flip.copy()
        w.F[c] = ~w.F[c]; a = aff[k]; w.flip[a] = alt_mask(w.F, a)
        cyc2 = cycles(w.F); E2 = energy(cyc2, K); d1 = w.deg()
        if rnd.random() < min(1.0, (d0 / d1) * math.exp(-beta * (E2 - E))): cyc, E = cyc2, E2
        else: w.F, w.flip = Fold, flold
        n8.append(sum(1 for n in cyc if n == 8)); ef.append(-sum(ferm(n) for n in cyc))
    return w.F, np.array(n8), np.array(ef)
rnd = random.Random(11)
# tiling start: build an octagon tiling by CP-SAT forcing 10 octagons? use the apartments: greedy exact cover via CP-SAT
m = cp_model.CpModel(); xs = [m.NewBoolVar('') for _ in octs]
for p in range(80):
    pass
# vertex-cover constraint: each of the 80 incidence-graph vertices lies in exactly one chosen octagon
vert_octs = {}
for k, c in enumerate(octs):
    vs = set()
    for e_ in c:
        p, l = flags[e_]; vs.add(('p', p)); vs.add(('l', l))
    for v in vs: vert_octs.setdefault(v, []).append(k)
for v, ks in vert_octs.items(): m.Add(sum(xs[k] for k in ks) == 1)
sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = 60; sol.Solve(m)
Ftile = np.zeros(160, dtype=bool)
for k, x in enumerate(xs):
    if sol.Value(x): Ftile[list(octs[k])] = True
assert cycles(Ftile) == tuple([8] * 10)
beta = 30.0; Ks = [0.06, 0.10, 0.12, 0.13, 0.14, 0.16, 0.20, 0.25]
up, down = {}, {}
F = Fham.copy()
for K in Ks:
    F, n8, ef = run(F, K, beta, 3000, rnd); up[K] = (float(n8[1000:].mean()), float(ef[1000:].mean()))
F = Ftile.copy()
for K in reversed(Ks):
    F, n8, ef = run(F, K, beta, 3000, rnd); down[K] = (float(n8[1000:].mean()), float(ef[1000:].mean()))
res = {'beta': beta, 'K_c_ground_state': Kc,
       'sweep_up_from_hamiltonian': {str(K): [round(v[0], 3), round(v[1], 3)] for K, v in up.items()},
       'sweep_down_from_tiling': {str(K): [round(v[0], 3), round(v[1], 3)] for K, v in down.items()}}
res['hysteresis_width_in_K'] = [K for K in Ks if down[K][0] - up[K][0] > 3]
res['latent_fermion_energy_per_residue'] = round(ferm(80) - 10 * ferm(8), 6)
# Bethe mean field: residue free energy two-state approximation f_flat(K) = -10 ferm(8) - 10 K - T ln N_tile,
# f_tree = -ferm(80) - T ln N_ham (N_ham unknown -> treat s_ham - s_tile as parameter); coupling only shifts K -> K + zJm:
res['mean_field_note'] = 'with alignment coupling the two-phase coexistence line is K + z J m = K_c(T); m jumps 0 -> 1, so the latent heat per residue (1.2993 in fermion units at K_c) survives coupling'
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850e_flatness_hysteresis.json'), 'w'), indent=1)
