"""Pass 13022, part 1.  Which deviations from equal family couplings does strong CP tolerate?
Couplings X_u = x_u (1 + eps D_u), X_d = x_d (1 + eps D_d) with D a fixed *shape* built from the spurions the flavour symmetry
(S4 with a in T, S in 1+2, Sigma in 1'; or Delta(54) from fixed points) lets into the coupling at first order:
S, S^2, [a]x, i[a]x, |a|o, a a^T, the commutator i[S,[a]x], and the down mass M_D itself.  Random Hermitian = generic control.
theta is estimated as in Pass 13021: 0.13/(16 pi^2)^2 * median |FG trace| (2109.01630 traces, random loop functions)."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toe_pass13017_theta import fitted, traces, ROOT
import independent as I

LOOP = .13 / (16 * math.pi**2)**2
S, MD, xu, xd, v = fitted("1e12")
o = json.load(open(os.path.join(ROOT, "research", "flavour_check", "independent_fit.json")))[0][1]
a = I.sh(np.array(o["p"][4:7]))
s = np.diag(S) / np.diag(S).max()
Sn = np.diag(s)
A = I.cross(a); A = A / np.abs(A).max()
absA = np.abs(I.cross(a)) ; absA = absA / absA.max()
aa = np.outer(a, a); aa = aa / np.abs(aa).max()
com = 1j * (Sn @ A - A @ Sn); com = com / np.abs(com).max()
MDn = MD / np.abs(MD).max()
MDh = (MDn + MDn.conj().T) / 2

def theta(Du, Dd, eps, rng, n=40):
    t = []
    for _ in range(n):
        tr = traces(S, MD, xu * (np.eye(3) + eps * Du), xd * (np.eye(3) + eps * Dd), rng)
        t.append(max(abs(tr[k]) for k in ("FGu", "FGd", "Hu", "Hd", "Au", "Ad")))
    return LOOP * float(np.median(t))

def run():
    rng = np.random.default_rng(7)
    H = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); H = (H + H.conj().T) / 2; H /= np.abs(H).max()
    shapes = {"S": Sn, "S^2": Sn @ Sn, "[a]x (real antisym, not Hermitian)": A, "i[a]x": 1j * A, "|a|o": absA, "a a^T": aa,
              "i[S,[a]x]": com, "Herm(M_D)": MDh, "random Hermitian": H}
    out = {}
    for nm, D in shapes.items():
        row = {}
        for where, (Du, Dd) in {"both": (D, D), "up only": (D, 0 * D), "down only": (0 * D, D)}.items():
            th = theta(Du, Dd, 1e-2, rng)
            row[where] = dict(theta_at_1pct=th, tolerance=1e-2 * 1.2e-10 / max(th, 1e-40))
        out[nm] = row
        print(f"{nm:34s}", "  ".join(f"{w}: th={r['theta_at_1pct']:.1e} tol={min(r['tolerance'],1):.1e}" for w, r in row.items()))
    # linearity check for the worst shape
    out["linearity_random"] = [(e, theta(H, H, e, rng)) for e in (1e-3, 1e-2, 1e-1)]
    return out

if __name__ == "__main__":
    O = run(); json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13022_protect.json"), "w"), indent=1, default=float)
