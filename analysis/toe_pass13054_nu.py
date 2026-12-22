"""Pass 13054, neutrinos.  The triplet mass M_T = mu_T + s S + t Q (Pass 13015) has three parameters for four observables (three angles,
splitting ratio); random arrows do as well in 26% of trials.  Reduced textures with two parameters make one genuine prediction each:
(a) t = 0 (no arrow in the triplet mass), (b) s = 0, (c) mu_T = 0.  For each lepton-side solution (4) and arrow form, fit with the third
parameter fixed to zero; controls: the same reduced fit with random arrows."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toe_pass13015_nu import *
def best_fixed(Ls, Q, n, seed, fix_idx):
    fixed = np.array([np.nan, np.nan, np.nan]); fixed[fix_idx] = 0.0
    return best(Ls, Q, n, seed, fixed=fixed)
def job2(q):
    i, nm, fix_idx, n, sd = q; Ls = leptonside(i); return q, best_fixed(Ls, forms(Ls)[nm], n, sd, fix_idx)
def ctl2(q):
    i, fix_idx, sd = q; Ls = leptonside(i); rng = np.random.default_rng(7000 + sd)
    a = np.array([1, .04, .004])[rng.permutation(3)] * 10 ** rng.normal(0, .5, 3) * rng.choice([1, -1], 3)
    B = best_fixed(Ls, np.outer(a, a), 30, sd, fix_idx); return q, (B[0][0] if B else 1e9)
if __name__ == "__main__":
    O = {}
    with Pool(8) as P:
        R = P.map(job2, [(i, nm, f, 40, s) for i in range(4) for nm in ("d same", "d opposite", "vv") for f in (0, 1, 2) for s in range(2)], chunksize=1)
        for q, B in R:
            k = f"{q[0]} {q[1]} fix{q[2]}"; O.setdefault(k, []).extend([b[:2] + b[2:] for b in B])
        summary = {}
        for f in (0, 1, 2):
            bests = [min([b[0] for b in O[k]] or [1e9]) for k in O if k.endswith(f"fix{f}")]
            summary[f"fix{f}"] = dict(best=min(bests), n_below_3=int(sum(b < 3 for b in bests)), n=len(bests))
        C = P.map(ctl2, [(i, f, s) for i in range(4) for f in (0, 1, 2) for s in range(12)], chunksize=2)
        for f in (0, 1, 2):
            cs = [c for q, c in C if q[1] == f]; summary[f"control fix{f}"] = dict(frac_below_3=float(np.mean(np.array(cs) < 3)), n=len(cs))
        O["summary"] = summary; print(json.dumps(summary, indent=1))
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13054_nu.json"), "w"), indent=1, default=float)
