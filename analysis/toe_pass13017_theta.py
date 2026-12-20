"""Pass 13017, part 1.  Loop-induced theta in the fitted model.
 (a) Flavour traces of the complete two-loop result of de Vries, Draper, Patel (2109.01630, eq. 12; A, B, F, G, H, J) with random loop functions: family-universal x and Hermitian M give exactly zero, non-universal x do not.
     Also with the running-induced non-universality, which is a function of S only.
 (b) Extra diagrams of the complete 45 (H_L: U left, Q right and parity image), crossed two-loop: flavour factor  T = Im Tr[ M h1(S,k1) G(M,k) h2(S,k2) ], h = k^2/(k^2 + M_U^2), G = M/(M^2 + k^2).
     Parity breaking needs k ~ v'.  Bound: theta < (x_u^2/16 pi^2)^2 x max |T| over k, k1, k2 in [0.1, 10] v' x number of diagrams (taken 10)."""
import json, math, os, sys, itertools
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "research", "flavour_check"))
import independent as I
def herm(rng): a = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); return a + a.conj().T
def traces(Mu, Md, Xu, Xd, rng):
    """Y = X V with M = V diag V^+ ; primed = unprimed (Hermitian masses).  Random real loop functions with the index symmetry of the integrals removed (worst case)."""
    mu, Vu = np.linalg.eigh(Mu); md, Vd = np.linalg.eigh(Md); out = {}
    for nm, (Ya, Yb) in dict(u=(Xu @ Vu, Xd @ Vd), d=(Xd @ Vd, Xu @ Vu)).items():
        D = lambda A, B: A.conj().T @ B; inv = np.linalg.inv; r = lambda *s: rng.normal(size=s)
        out["A" + nm] = np.einsum("ij,ji,kl,lk,ijkl->", D(Yb, Ya), D(Ya, Yb), inv(Ya) @ Yb, D(Yb, inv(Ya).conj().T), r(3, 3, 3, 3)).imag
        out["B" + nm] = np.einsum("jk,kj,ijk->", D(Ya, Ya), D(Ya, Ya), r(3, 3, 3)).imag + np.einsum("jk,kj,ijk->", D(Yb, Yb), D(Yb, Yb), r(3, 3, 3)).imag
        out["FG" + nm] = np.einsum("ij,ji,ij->", D(Ya, Yb), D(Yb, inv(Ya).conj().T), r(3, 3)).imag
        out["H" + nm] = np.einsum("ij,jk,ki,ijk->", D(Ya, Yb), D(Yb, Yb), D(Yb, inv(Ya).conj().T), r(3, 3, 3)).imag
    return out
def fitted(name):
    if name == "1e12": o = json.load(open(os.path.join(ROOT, "research", "flavour_check", "independent_fit.json")))[0][1]; p = np.array(o["p"]); v = 1e12; xu, xd = o["x3"]["u"], o["x3"]["d"]
    M = np.exp(p[:3]); S = np.diag(M); a = I.sh(p[4:7]); MD = math.exp(p[7]) * M[0] * (np.diag(M / M[0]) + I.sh(p[3]) * np.eye(3) + 1j * I.cross(a)); return S, MD, xu, xd, v
def bound(S, MD, xu, v, n=40000, seed=0):
    md, V = np.linalg.eigh(MD); rng = np.random.default_rng(seed); best = 0; med = []
    for _ in range(n):
        k, k1, k2 = v * 10 ** rng.uniform(-1, 1, 3); h1, h2 = (np.diag(q * q / (q * q + np.diag(S)**2)) for q in (k1, k2)); Gk = V @ np.diag(md / (md**2 + k * k)) @ V.conj().T; T = abs(np.trace(MD @ h1 @ Gk @ h2).imag); best = max(best, T); med.append(T)
    return best, float(np.median(med))
if __name__ == "__main__":
    rng = np.random.default_rng(1); O = {}; e = np.eye(3)
    uni = [traces(herm(rng), herm(rng), .6 * e, .01 * e, rng) for _ in range(50)]; S, MD, xu, xd, v = fitted("1e12"); Z = np.diag(1 + np.array([.05, .03, -.04])); fit0 = [traces(S, MD, xu * e, xd * e, rng) for _ in range(50)]; fitZ = [traces(S, MD, xu * Z, xd * Z, rng) for _ in range(50)]; non = [traces(herm(rng), herm(rng), .6 * herm(rng), .01 * herm(rng), rng) for _ in range(50)]
    for nm, L in (("universal x, random Hermitian M", uni), ("fitted M", fit0), ("fitted M, x -> Z(S) x from running", fitZ), ("non-universal x", non)): O[nm] = {k: float(max(abs(t[k]) for t in L)) for k in L[0]}; print(nm, {k: f"{z:.1e}" for k, z in O[nm].items()})
    b, m = bound(S, MD, xu, v); L2 = (xu**2 / (16 * math.pi**2))**2; O["bound"] = dict(xu=xu, loop=L2, Tmax=b, Tmed=m, theta_max=10 * L2 * b, theta_typ=L2 * m, dn=1.48e-16 * 10 * L2 * b, limit=1.2e-10); print("partners (GeV): M_U", [f"{x:.1e}" for x in np.diag(S)], "M_D", [f"{x:.1e}" for x in sorted(abs(np.linalg.eigvalsh(MD)))[::-1]]); print({k: f"{z:.2e}" for k, z in O["bound"].items()})
    J = I.light  # unused
    T0 = abs(np.trace(MD @ np.diag([0, 0, 1.]) @ np.linalg.inv(MD) @ np.diag([0, 1., 0])).imag); O["J_full"] = T0; print("without the heavy-charm suppression the flavour factor would be", T0, "-> theta", L2 * T0)
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13017_theta.json"), "w"), indent=1, default=float)
