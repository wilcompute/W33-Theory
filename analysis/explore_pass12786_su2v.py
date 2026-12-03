r"""Pass 12786 (1): is the emergent X = T3_L + T3_R photon the Cartan of the custodial SU(2)_V (no double counting)?  Test the code
against the SU(2)_V Weyl reflection R: (T3_L, T3_R) -> (-T3_L, -T3_R) at fixed colour and B-L.  On the 15 sites R pairs Q_up <-> Q_down,
u^c <-> d^c, nu <-> e (all present) but e^c <-> nu^c (absent).  Checks: (i) R maps the logical charge c to -c on the paired sites;
(ii) whether R (a site permutation, values negated) preserves the rowspace of each code's X checks restricted to the 14 paired sites;
(iii) the same for the code extended by a 16th nu^c site with c(nu^c) = 2(T3_L + T3_R) = -1 (X-charge completion).
usage: py -3 analysis/explore_pass12786_su2v.py"""
import json, os, io, contextlib
import numpy as np
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
B = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0], B)
q, names, charges, B3, Lnum = B["q"], B["names"], B["charges"], B["B3"], B["Lnum"]
QK, cc = charges(None)
CR = {"__file__": os.path.join(HERE, "explore_pass12778_cage.py"), "__name__": "c"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, "explore_pass12778_cage.py"), encoding="utf-8").read().split("\ndef disc_search")[0], CR)
GX, r, rowspace, code_8p6 = CR["GX"], CR["r"], CR["rowspace"], CR["code_8p6"]
Y = [F(x).limit_denominator(12) for x in q[:, 0]]; T3L = [F(x).limit_denominator(12) for x in q[:, 1]]
BmL = [F(int(b), 3) - int(l) for b, l in zip(B3, Lnum)]; T3R = [y - bl / 2 for y, bl in zip(Y, BmL)]
key = lambda i, s: (tuple(np.round(q[i, 2:], 6)), BmL[i], s * T3L[i], s * T3R[i])
perm = {}
for i in range(15):
    tgt = key(i, -1)
    j = next((j for j in range(15) if (tuple(np.round(q[j, 2:], 6)), BmL[j], T3L[j], T3R[j]) == tgt), None)
    perm[i] = j
unpaired = [names[i] for i, j in perm.items() if j is None]
paired = [i for i, j in perm.items() if j is not None]
c_flip = all(int((cc[perm[i]] + cc[i]) % 3) == 0 for i in paired)
print("unpaired sites under the SU(2)_V Weyl reflection:", unpaired, "| c -> -c on paired sites:", c_flip, flush=True)


def invariant(S, idx, pm):
    """does the reflection (permute columns idx -> pm, negate) preserve rowspace(S restricted to idx)?"""
    Sub = S[:, idx] % 3; RS = {tuple(x) for x in rowspace(Sub)}
    pos = {i: k for k, i in enumerate(idx)}
    Img = np.zeros_like(Sub)
    for k, i in enumerate(idx): Img[:, pos[pm[i]]] = (-Sub[:, k]) % 3
    return all(tuple(x) in RS for x in rowspace(Img)), len(RS)


out = dict(unpaired=unpaired, logical_charge_flips=c_flip, codes={})
for name, S in (("original", GX % 3), ("balanced15", np.vstack([GX, r]) % 3)):
    inv, size = invariant(S, paired, perm)
    out["codes"][name] = dict(invariant_on_14_paired_sites=inv, rowspace_size=size)
    print(f"{name}: X-check rowspace (restricted to the 14 paired sites) invariant under the SU(2)_V reflection: {inv}", flush=True)
# 16-site completion: add nu^c as site 15, pair e^c (index of e^c) <-> nu^c; extend checks by the column that keeps each check's
# charge pattern: column of nu^c = -(column of e^c) under the reflection (so the extended rowspace is reflection-closed by construction
# iff the 14-site part is)
ec = names.index("e^c")
perm16 = dict(perm); perm16[ec] = 15; perm16[15] = ec
for name, S in (("original", GX % 3), ("balanced15", np.vstack([GX, r]) % 3)):
    S16 = np.hstack([S, (-S[:, [ec]]) % 3])
    inv, size = invariant(S16, list(range(16)), perm16)
    out["codes"][name]["invariant_with_nu_c_site"] = inv
    print(f"{name} + nu^c site: rowspace invariant under the full SU(2)_V reflection: {inv}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12786_su2v.json"), "w"), indent=1)
