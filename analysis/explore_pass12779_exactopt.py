r"""Pass 12779 (new): optimise the exact, nonperturbative hopping |J(theta; g)| directly over continuous link-drive phases.
The two-block coset spaces are small (original 3^5, balanced 3^6, local 8+6 3^7), so the exact |J| (Peierls phases, Fourier component of the
three momentum levels) can be minimised by Nelder-Mead/Powell from the leading-order caging zeros and from the best Z3 pattern, at a target
g/Delta.  Report g_m/|J| at the target and across g/Delta = 0.05-0.3, and the caging capacity floor(r/2) (r = real rank of the representative
differences; k simultaneous orders need r >= 2k).  Limitation: two-block J excludes the onsite matter drive (mixed g^2 h^3 term).
usage: py -3 analysis/explore_pass12779_exactopt.py"""
import json, os, io, contextlib
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12778_cage.py"), encoding="utf-8").read().split("\ndef disc_search")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12778_cage.py"), "__name__": "c"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
levels_phase, matter_levels, nullspace_mod, rowspace, code_8p6, GX, r, c, amp = (G[k] for k in ("levels_phase", "matter_levels", "nullspace_mod", "rowspace", "code_8p6", "GX", "r", "c", "amp"))
CAGE = json.load(open(os.path.join(ROOT, "data", "explore_pass12778_cage.json")))
W3 = np.exp(2j * np.pi / 3) ** np.arange(3); gs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3]
out = {}
for name, (SA, cc) in (("original", (GX % 3, c)), ("balanced15", (np.vstack([GX, r]) % 3, c)), ("local_8p6", code_8p6())):
    SB = nullspace_mod(np.vstack([SA, cc]) % 3, 3) % 3
    KA = nullspace_mod(SA % 3, 3) % 3; KB = nullspace_mod(SB % 3, 3) % 3
    RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
    lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
    dA = min((v != 0).sum() for v in lA); dB = min((v != 0).sum() for v in lB)
    vA = next(v for v in lA if (v != 0).sum() == dA); vB = next(v for v in lB if (v != 0).sum() == dB and int(vA @ v) % 3 == 1)
    cA = [v for v in lA if (v != 0).sum() == dA and int(vB @ v) % 3 == 1]
    Sg = np.array([np.where(v == 1, 1, np.where(v == 2, -1, 0)) for v in cA], float); rr = int(np.linalg.matrix_rank(Sg[1:] - Sg[0]))
    _, lm = matter_levels(SA, SB, gs, vB); gm = (0.5 * (lm[:, 1] + lm[:, 2]) - lm[:, 0]) / 3
    n = SA.shape[1]
    def Jall(th):
        lj = levels_phase(SB, SA, [g / 2 for g in gs], vA, th); return 2 * np.abs(lj @ W3) / 3
    res = dict(n_reps=len(cA), rank=rr, capacity=rr // 2, g=gs, g_m=gm.tolist())
    for target in (0.2, 0.3):
        it = gs.index(target)
        def f(th):
            lj = levels_phase(SB, SA, [target / 2], vA, th); return float(np.log(2 * abs(lj[0] @ W3) / 3 + 1e-30))
        th0 = 2 * np.pi * np.array(CAGE[name]["best"]["k"]) / 3
        best = None
        for start in range(6):
            x0 = th0 + (np.random.default_rng(start).normal(0, 0.3, n) if start else 0)
            o = minimize(f, x0, method="Powell", options=dict(maxfev=4000, xtol=1e-4, ftol=1e-6))
            if best is None or o.fun < best.fun: best = o
        J = Jall(best.x)
        res[f"target_{target}"] = dict(theta=best.x.tolist(), J=J.tolist(), ratio=(gm / J).tolist(), nfev=int(best.nfev))
        print(f"{name} (reps {len(cA)}, r={rr}, capacity {rr//2}) target g={target}: ratio at target {gm[it]/J[it]:.3g}; all g: "
              + ", ".join(f"{g}:{x:.3g}" for g, x in zip(gs, gm / J)), flush=True)
    out[name] = res
    json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12779_exactopt.json"), "w"), indent=1)
