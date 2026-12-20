"""Pass 13023, part 2b.  G162 + twist-charge corrections (part 1c) evaluated with the physical loop functions (part 2).
Each invariant with unit coefficient, and the sum of all five with random signs (median and 95th percentile of 200 draws)."""
import json, os, numpy as np
from toe_pass13023_clifford import invariants, w
from toe_pass13023_loopfns import theta_phys
from toe_pass13022_protect import S, MD, a, xu, xd, ROOT
MPL = 2.4e18; t = np.diag(S) / np.diag(S).max(); av = a / np.abs(a).max()
scale = dict(t=(np.diag(S).max() / MPL) ** 3, a=(np.abs(MD - np.diag(np.diag(MD))).max() / MPL) ** 3)
O = {}
for f in "ta":
    Cs = []
    for T in invariants([("t",), ("b",), ("u",)] + [("b", w if f == "a" else 1)] * 3):
        vec = t if f == "t" else av; C = np.einsum("ijklm,k,l,m->ij", T.reshape(3, 3, 3, 3, 3), vec, vec, vec); C = C / max(np.abs(C).max(), 1e-300) * np.abs(C).max(); Cs.append(C)
    each = []
    for C in Cs:
        Du, Dd = scale[f] / xu * C, scale[f] / xd * C; Du, Dd = (Du + Du.conj().T) / 2, (Dd + Dd.conj().T) / 2
        each.append(theta_phys(xu * (np.eye(3) + Du), xd * (np.eye(3) + Dd)))
    rng = np.random.default_rng(3); tot = []
    for _ in range(200):
        C = sum(rng.choice([-1, 1]) * rng.uniform(.5, 2) * c for c in Cs); Du, Dd = scale[f] / xu * C, scale[f] / xd * C
        tot.append(theta_phys(xu * (np.eye(3) + (Du + Du.conj().T) / 2), xd * (np.eye(3) + (Dd + Dd.conj().T) / 2)))
    O[f * 3] = dict(each=each, median=float(np.median(tot)), p95=float(np.percentile(tot, 95))); print(f * 3, [f"{x:.1e}" for x in each], f"sum median {O[f*3]['median']:.1e} p95 {O[f*3]['p95']:.1e}")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13023_corr_phys.json"), "w"), indent=1, default=float)
