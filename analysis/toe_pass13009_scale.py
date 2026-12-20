"""Pass 13009, part 3.  At which scale may the factor 3 and the equal constants hold?  Above all partner masses the couplings are family-universal, so every entry of M_f runs by the same factor: the ratio (A/S)_e / (A/S)_d = 1/3 does not run.  Only the common constant does: light mass ~ x^2/M, x' = -8 g3^2 x, M' = -8 g3^2 M (times 1/16 pi^2), so m_b/m_tau gains exp(+8/(16 pi^2) int g3^2 dt) going down."""
import os, json, math
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); need = 1.3254; J = json.load(open(os.path.join(ROOT, "data", "toe_pass13007_unify.json"))); R = sorted(r[4] for v in J.values() for r in v)
VP, MU, g1, g2 = 9e10, 3e16, .50, .31; out = {}
for L in (9e10, 1e12, 1e13, 1e14, 1e15, 3e16):
    f = lambda t: g1 + (t - math.log(VP)) / math.log(6e16 / VP) * (g2 - g1); t = np.linspace(math.log(VP), math.log(L), 400); e = math.exp(8 / (16 * math.pi**2) * np.trapezoid([f(x) for x in t], t)) if L > VP else 1.; out[f"{L:.0e}"] = [e, [r / e for r in (R[0], R[-1])]]; print(f"equal constants set at {L:.0e} GeV: QCD factor {e:.3f}, predicted m_tau/m_b at v' {R[0]/e:.3f} to {R[-1]/e:.3f} (needed {need})")
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13009_scale.json"), "w"), indent=1)
