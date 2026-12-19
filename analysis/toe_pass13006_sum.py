"""Pass 13006, part 10.  delta - sum(m_nu) link of Pass 13005 with the delta profile and cosmology.  Cosmology: half-Gaussian at 0 with the published 95% limit (64 meV in LambdaCDM, 163 meV with w0wa, arXiv:2503.14744): an approximation, not the DESI likelihood."""
from toe_pass13005_common import *
out = {}
for v in ("3", "12"):
    A = json.load(open(os.path.join(ROOT, "data", f"toe_pass13005_pull_{v}.json")))
    for nm, lim in (("none", None), ("LCDM", 64.), ("w0wa", 163.)):
        sg = lim / 1.96 if lim else None; T = {int(d): r[0] + ddelta(int(d)) + ((r[2] / sg)**2 if sg else 0) for d, r in A.items()}; m = min(T.values()); out[f"{v}_{nm}"] = {d: round(T[d] - m, 1) for d in sorted(T)}; print(v, nm, out[f"{v}_{nm}"])
    print("   sums", {d: round(A[d][2], 1) for d in A})
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13006_sum.json"), "w"), indent=1)
