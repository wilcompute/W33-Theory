"""Pass 13029, part 4.  Does strong CP need equal couplings, or only couplings aligned with the partner masses?
X_u = x_u diag(p_u), X_d = x_d diag(p_d) in the basis where S is diagonal, with O(1) profiles p, evaluated with the physical
two-loop functions of Pass 13023 (toe_pass13023_loopfns.theta_phys).  Cases: same profile in both sectors, different profiles, and
controls with the same O(1) size but not aligned (rotated by a random real orthogonal or a random unitary).
If aligned profiles give theta ~ 0, universality can be replaced by alignment, which a single Z3 charge per partner enforces
(psi_a carries the clock phase omega^a; a partner with charge omega^-n couples only to a = n)."""
import json, os
import numpy as np
from toe_pass13023_loopfns import theta_phys
from toe_pass13022_protect import xu, xd, ROOT
rng = np.random.default_rng(11); O = {}
def run(name, Xu, Xd):
    th = theta_phys(Xu, Xd); O[name] = th; print(f"{name:52s} theta = {th:.2e}"); return th
I = np.eye(3)
run("universal", xu * I, xd * I)
for k in range(3):
    p = np.exp(rng.normal(0, .7, 3)); q = np.exp(rng.normal(0, .7, 3))
    run(f"aligned, same profile {np.round(p, 2)}", xu * np.diag(p), xd * np.diag(p))
    run(f"aligned, different profiles", xu * np.diag(p), xd * np.diag(q))
    Oo = np.linalg.qr(rng.normal(size=(3, 3)))[0]; Uu = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0]
    run(f"control: same size, rotated by real orthogonal", xu * Oo @ np.diag(p) @ Oo.T, xd * Oo @ np.diag(p) @ Oo.T)
    run(f"control: same size, rotated by unitary", xu * Uu @ np.diag(p) @ Uu.conj().T, xd * Uu @ np.diag(p) @ Uu.conj().T)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13029_aligned.json"), "w"), indent=1)
