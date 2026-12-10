r"""Pass 12824c -- is the periodic (Ramond) spin structure needed for extended-space selection energetically preferred?
Same lattice zero-point sums as pass 12823c.  Per real fermion dof E_f = -1/2 sum_k w(k) on the periodic (P) or
antiperiodic (A) k-grid (all three directions).  Compare E_f(P) - E_f(A) on thin and cube tori, and the supersymmetric
sectors R = bosons P + fermions P (exact cancellation) versus NS-like = bosons P + fermions A.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def S(L, anti=False):
    ks = [2 * np.pi * (np.arange(n) + (0.5 if anti else 0.0)) / n for n in L]
    K = np.meshgrid(*ks, indexing="ij")
    return (2 * np.sqrt(sum(np.sin(k / 2) ** 2 for k in K))).sum()
res = {}
for W in (4, 6, 8):
    for name, L in (("thin", (W, W, 8 * W)), ("cube", (2 * W,) * 3)):
        N = np.prod(L)
        fP, fA = -0.5 * S(L) / N, -0.5 * S(L, True) / N
        b = 0.5 * S(L) / N
        res[f"W={W}_{name}"] = dict(fermion_P_minus_A_per_site=float(fP - fA), R_sector=float(b + fP), NS_sector=float(b + fA))
        print(W, name, res[f"W={W}_{name}"])
res["reading"] = ("Periodic fermions cost energy relative to antiperiodic (E_P > E_A) and the NS-like sector lies below the "
                  "supersymmetric R sector. If the spin structure were selected energetically, fermions would be antiperiodic and "
                  "would also favour compact space. Extended-space selection therefore needs the Ramond structure as a topological "
                  "superselection sector, e.g. inherited from a supersymmetric phase, where R is the only sector with unbroken SUSY.")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12824_spin_structure.json"), "w"), indent=1)
