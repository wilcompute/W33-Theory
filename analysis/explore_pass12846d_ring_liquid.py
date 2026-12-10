r"""Pass 12846d -- the ring liquid on W(3,3): (a) variational energies of trial states for H = -t A_flip: tiling superpositions
(<A>=0: no flip maps a tiling to a tiling?) vs uniform superposition over all 2-factors (<A> = mean degree) vs Perron (124.7);
(b) imaginary-time / hop autocorrelation of the flippability -> gap estimate; (c) connected flippability correlations of
apartment pairs by relation (share an edge / share a vertex only / disjoint).
"""
import json, os, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12845b_flip_perron_dmc.py")).read()
exec(src.split("rnd = random.Random(1); res = {}")[0])
res = {}
# (a) tiling -> tiling flips
til = [tuple(sorted(map(int, l.split()))) for l in open(os.path.join(ROOT, "data", "explore_pass12841c_apartments.txt")).readlines()[:0]]
orbs = json.load(open(os.path.join(ROOT, "data", "explore_pass12842_tiling_orbits_hard_flips.json")))["tiling_orbits"]["orbits"]
tt = 0
for o in orbs:
    F = np.zeros(160, bool)
    for k in o["representative"]:
        for e in octs[k]: F[e] = True
    w = Walker(F)
    for k in np.nonzero(w.flip)[0]:
        G = F.copy(); G[O[k]] = ~G[O[k]]
        if cycles(G) == tuple([8] * 10): tt += 1
res["tiling_to_tiling_flips_from_orbit_reps"] = tt
# (b),(c) long random walk (stationary ~ degree, within ~2% of Perron weights)
rnd = random.Random(7)
w = Walker(random_2factor(4242)); 
for _ in range(2000): w.hop(rnd)
N = 60000; degs = np.empty(N); flips = []
for s in range(N):
    w.hop(rnd); degs[s] = w.deg()
    if s % 20 == 0: flips.append(w.flip.copy())
d = degs - degs.mean(); var = (d * d).mean()
ac = [float((d[:-k] * d[k:]).mean() / var) for k in (1, 2, 5, 10, 20, 50, 100, 200, 400)]
# integrated autocorrelation (hops)
lag = np.arange(1, 2000); acf = np.array([(d[:-k] * d[k:]).mean() / var for k in lag])
cut = np.argmax(acf < 0.05) if np.any(acf < 0.05) else len(acf)
tau_int = 0.5 + acf[:cut].sum()
res["degree_mean"] = float(degs.mean()); res["degree_std"] = float(np.sqrt(var))
res["degree_autocorrelation"] = dict(zip(["1", "2", "5", "10", "20", "50", "100", "200", "400"], ac))
res["integrated_autocorrelation_hops"] = float(tau_int)
res["gap_estimate_over_t"] = float(degs.mean() / tau_int)     # hop rate ~ t<d>, relaxation ~ tau_int hops
Fl = np.array(flips, dtype=float)                             # (samples, 1620)
p1 = Fl.mean(0)
share_edge = []; share_vertex = []; disjoint = []
vsets = [set(sum(([("p", flags[e][0]), ("l", flags[e][1])] for e in c), [])) for c in octs]
esets = [set(c) for c in octs]
rr = random.Random(3)
for _ in range(60000):
    i, j = rr.randrange(1620), rr.randrange(1620)
    if i == j: continue
    c = float((Fl[:, i] * Fl[:, j]).mean() - p1[i] * p1[j])
    if esets[i] & esets[j]: share_edge.append(c)
    elif vsets[i] & vsets[j]: share_vertex.append(c)
    else: disjoint.append(c)
res["flippability_p"] = float(p1.mean())
res["connected_correlation"] = dict(share_edge=float(np.mean(share_edge)), share_vertex_only=float(np.mean(share_vertex)), disjoint=float(np.mean(disjoint)),
                                    n=[len(share_edge), len(share_vertex), len(disjoint)])
res["variational"] = dict(tiling_superposition_energy_over_t=0.0 if tt == 0 else None, uniform_superposition_energy_over_t=-float(degs.mean()),
                          perron_energy_over_t=-124.73, note="<A> on the uniform-over-ground-states trial equals the mean degree")
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12846d_ring_liquid.json"), "w"), indent=1)
