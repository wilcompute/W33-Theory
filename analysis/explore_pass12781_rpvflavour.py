r"""Pass 12781 (5): flavour structure of the code-allowed RPV couplings in the three-generation [[45,3,3]] code (Pass 12764: universal rows
s x (1,1,1) and family-weighted rows s x (0,1,2); logical rows one per generation, weighted by the charges).  For every gauge-neutral
monomial L_i Q_j d^c_k and L_i L_j e^c_k (one site per field, any colour / isospin components, any conjugation pattern of the holomorphic
type) check all 8 check rows; record which generation triples (i, j, k) are allowed and the generation-resolved N powers required by the
three logical charges (N_g carries generation g's logical charge).  The RPV one-loop neutrino mass m_nu^{ij} ~ sum_k lambda'_{ikk} lambda'_{jkk}
m_{d_k}^2 then has the texture set by the allowed (i, k, k).
usage: py -3 analysis/explore_pass12781_rpvflavour.py"""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("variants = {")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "f"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
rows_univ, rows_fam, fam, c45, cells = G["rows_univ"], G["rows_fam"], G["fam"], G["c45"], G["cells"]
B = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0], B)
W15, names15, q15 = [tuple(w) for w in B["W"]], B["names"], B["q"]
wmap = {w: i for i, w in enumerate(W15)}
site_field = [names15[wmap[tuple(w)]] for (w, g) in cells]; site_gen = [g for (w, g) in cells]; site_q = np.array([q15[wmap[tuple(w)]] for (w, g) in cells])
S = (np.vstack([rows_univ, rows_fam]) * c45) % 3          # check charges are c-weighted (as in Pass 12764 low_weight)
types = {"LQd": ["L", "Q", "d^c"], "LLe": ["L", "L", "e^c"]}
out = {}
for tname, ftypes in types.items():
    allowed = {}
    sites_by = {f: [i for i, x in enumerate(site_field) if x == f] for f in set(ftypes)}
    for combo in itertools.product(*[sites_by[f] for f in ftypes]):
        if len(set(combo)) < 3: continue
        for sign in (1, -1):
            v = np.zeros(45, int); v[list(combo)] = sign
            if np.abs(v @ site_q).max() > 1e-9: continue                         # gauge neutral (Cartan)
            if ((S @ v) % 3).any(): continue                                     # all 8 checks
            gens = tuple(sorted(site_gen[i] for i in combo[:1])) + tuple(site_gen[i] for i in combo[1:])
            key = tuple(site_gen[i] for i in combo)
            nN = tuple(int((-(fam[g] * c45) @ v) % 3) for g in range(3))         # N_g powers mod 3 from the generation logicals
            allowed.setdefault(key, set()).add(nN)
    out[tname] = {f"{k}": sorted(map(list, vals)) for k, vals in sorted(allowed.items())}
    print(f"{tname}: allowed generation triples (L, ., .): {sorted(allowed)}", flush=True)
    for k in sorted(allowed): print(f"   {k}: N_g powers {sorted(allowed[k])}", flush=True)
lqd = [eval(k) for k in out["LQd"]]
diag_kk = sorted({(i, k) for (i, j, k) in lqd if j == k})
out["lambda_prime_i_kk_allowed"] = diag_kk
print("lambda'_{ikk} allowed (i, k):", diag_kk, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12781_rpvflavour.json"), "w"), indent=1)
