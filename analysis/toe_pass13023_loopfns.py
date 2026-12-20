"""Pass 13023, part 2.  Replace the random O(1) loop functions (Passes 13017-13022) by the mass dependence of de Vries-Draper-Patel
(2109.01630, eqs. 14-16, 26): for Hermitian partner masses only F, G (gauge/quartic coefficient, taken 0.13) and H (Yukawa, coefficient 1)
survive, and each is the antisymmetric (mu_L <-> mu_R) combination, ~ (mu_R^2/M^2) L(M), L = ln^2(M^2/mu^2) - 6 ln(M^2/mu^2) + 7 pi^2/3 - 10
(eq. 26).  M is the geometric mean of the partner masses on the internal lines; for M < mu_R the expansion fails and the function is
capped at its value at M = mu_R (L = 7 pi^2/3 - 10).  Sign of each term kept positive (worst case is checked with random signs).
theta = (1/16 pi^2)^2 * Im[ 0.13 sum_ij T^FG_ij f(M_i M_j) + sum_ijk T^H_ijk f((M_i M_j M_k)^(2/3)) ] for both sectors."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toe_pass13022_protect import S, MD, xu, xd, v, Sn, A, absA, aa, ROOT
MU = v   # mu_R ~ v'
def f(M2):
    x = M2 / MU**2
    if x <= 1: return 7 * math.pi**2 / 3 - 10
    L = math.log(x); return (L * L - 6 * L + 7 * math.pi**2 / 3 - 10) / x
def theta_phys(Xu, Xd, rng=None):
    mu, Vu = np.linalg.eigh(S.astype(complex)); md, Vd = np.linalg.eigh(MD); tot = 0.
    for Ya, Yb, ma, mb in ((Xu @ Vu, Xd @ Vd, abs(mu), abs(md)), (Xd @ Vd, Xu @ Vu, abs(md), abs(mu))):
        Dm = lambda P, R: P.conj().T @ R; inv = np.linalg.inv
        sg2 = rng.choice([-1, 1], (3, 3)) if rng is not None else np.ones((3, 3)); sg3 = rng.choice([-1, 1], (3, 3, 3)) if rng is not None else np.ones((3, 3, 3))
        W2 = np.array([[f(ma[i] * mb[j]) for j in range(3)] for i in range(3)]) * sg2
        W3 = np.array([[[f((ma[i] * mb[j] * mb[k]) ** (2 / 3)) for k in range(3)] for j in range(3)] for i in range(3)]) * sg3
        FG = np.einsum("ij,ji,ij->", Dm(Ya, Yb), Dm(Yb, inv(Ya).conj().T), W2).imag
        H = np.einsum("ij,jk,ki,ijk->", Dm(Ya, Yb), Dm(Yb, Yb), Dm(Yb, inv(Ya).conj().T), W3).imag
        tot += abs(.13 * FG) + abs(H)
    return tot / (16 * math.pi**2) ** 2
def tol(Du, Dd, n=30, eps=1e-2):
    rng = np.random.default_rng(2); th = [theta_phys(xu * (np.eye(3) + eps * Du), xd * (np.eye(3) + eps * Dd), rng) for _ in range(n)]
    t = float(np.median(th)); return t, eps * 1.2e-10 / max(t, 1e-40)
if __name__ == "__main__":
    rng = np.random.default_rng(7); H = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); H = (H + H.conj().T) / 2; H /= np.abs(H).max()
    print("partner masses up", np.round(np.log10(abs(np.linalg.eigvalsh(S.astype(complex)))), 2), "down", np.round(np.log10(abs(np.linalg.eigvalsh(MD))), 2))
    print("universal x:", theta_phys(xu * np.eye(3), xd * np.eye(3)))
    O = {}
    for nm, D in {"S": Sn, "i[a]x": 1j * A, "[a]x": A, "|a|o": absA, "a a^T": aa, "random Hermitian": H}.items():
        for where, (Du, Dd) in {"both": (D, D), "down only": (0 * D, D), "up only": (D, 0 * D)}.items():
            th, t = tol(Du, Dd); O[f"{nm} | {where}"] = dict(theta_at_1pct=th, tolerance=t); print(f"{nm:18s} {where:10s} theta(1%)={th:.1e} tol={min(t, 1):.1e}")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13023_loopfns.json"), "w"), indent=1, default=float)
