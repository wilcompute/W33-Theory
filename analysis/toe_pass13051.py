"""Pass 13051.
(1) Lepton delta prediction from the S hierarchy.  u = (tau - omega)/(tau - omegabar); with tau = omega (1 + eps) (Pass 13032 convention),
    |u| = |omega eps / (omega (1+eps) - omegabar)| ~ eps / sqrt3.  The fitted steps give u = exp(-T), T from the two steps (6.273, 6.087);
    the quadratic-phase breaking is 0.74 eps (Pass 13032); the lepton diagonal term must stay below 2e-3 of the arrow term.
(2) Flux origin of eps: base flux energy E(tau) = sum_k p_k^2 |n_k tau - m_k|^2 / Im tau with quanta (p, p, p + 1) along x, y, x+y.
    Deviation of the minimum from omega as a function of p; which p gives the needed eps?
(3) Can a Hermitian S carry the hierarchy?  On one triplet with charges (q1,q2,q3), a Hermitian matrix with entries u^d(q_i,q_j) (d the
    distance mod 3) has O(1) diagonal: no hierarchy.  An effective Hermitian S = D D^+ from a Dirac D between differently charged triplets
    has singular values squared: steps 2 ln(1/u), so u = exp(-T/2) and eps 30 times larger.  Check numerically.
(4) Heterotic volume runaway as dark energy: for d = 2 extra dimensions the canonical radion is phi = 2 M_P ln L; a term scaling as L^-n
    in the 4D Einstein frame gives V ~ exp(-lambda phi/M_P) with lambda = n/2.  Curvature (n = 4), Casimir (n = 8), three-form flux (n = 6
    ... per leg count): lambda >= 2 > sqrt2, so no acceleration."""
import json, math, os
import numpy as np
from scipy.optimize import minimize
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
w = np.exp(2j * np.pi / 3)
s1, s2 = math.log(1.75e17 / 3.3e14), math.log(3.3e14 / 7.5e11); T = (s1 + s2) / 2; u = math.exp(-T)
def u_of_eps(eps): t = w * (1 + eps); return abs((t - w) / (t - np.conj(w)))
eps = u / u_of_eps(1.0) if False else None
lo, hi = 1e-6, 0.5
for _ in range(80):
    mid = math.sqrt(lo * hi); (lo, hi) = (mid, hi) if u_of_eps(mid) < u else (lo, mid)
eps = hi; breaking = 0.74 * eps
O["delta_prediction"] = dict(T=T, u=u, eps=eps, quadratic_phase_breaking=breaking, bound=2e-3, ratio_to_bound=breaking / 2e-3)
print(f"(1) T = {T:.3f}, u = {u:.3e} -> eps = {eps:.3e} (eps/sqrt3 check {eps/math.sqrt(3):.3e}); breaking 0.74 eps = {breaking:.2e}, bound 2e-3: ratio {breaking/2e-3:.2f}")
# (2) flux triple
def E(tv, q):
    t = complex(tv[0], tv[1])
    if t.imag <= 0: return 1e9
    dirs = [(0, 1), (1, 0), (1, 1)]
    return sum(qq ** 2 * abs(n * t - m) ** 2 for qq, (n, m) in zip(q, dirs)) / t.imag
res = {}
for p in (1, 2, 5, 10, 30, 100, 300):
    r = minimize(E, [0.5, 0.866], args=([p, p, p + 1],), method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-14, maxiter=4000))
    t = complex(*r.x); dev = abs(t / (-np.conj(w)) - 1); res[p] = dict(tau=[t.real, t.imag], eps=dev)   # start point is -conj(omega), the equivalent hexagonal point
needed = None
for p in range(1, 2000):
    r = minimize(E, [0.5, 0.866], args=([p, p, p + 1],), method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-14, maxiter=4000))
    if abs(complex(*r.x) / (-np.conj(w)) - 1) < eps: needed = p; break
O["flux_triple"] = dict(by_p={str(k): v for k, v in res.items()}, p_for_eps=needed)
print("(2) flux quanta (p, p, p+1): deviation eps of the minimum:", {k: f"{v['eps']:.2e}" for k, v in res.items()}, f"; eps <= {eps:.1e} first at p = {needed}")
# (3) Hermitian vs Dirac
rng = np.random.default_rng(9)
def herm_on(q):
    out = []
    for _ in range(300):
        C = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); C = (C + C.conj().T) / 2 + 2 * np.eye(3)
        Mx = np.array([[C[i, j] * u ** min((q[i] - q[j]) % 3, (q[j] - q[i]) % 3) for j in range(3)] for i in range(3)])
        e = np.sort(np.abs(np.linalg.eigvalsh(Mx)))[::-1]; out.append([math.log(e[0] / e[1]), math.log(e[1] / e[2])])
    return np.median(np.array(out), axis=0).tolist()
def ddag(qv, qw):
    out = []
    for _ in range(300):
        Cf = np.exp(rng.normal(0, .5, (3, 3))) * np.exp(2j * np.pi * rng.random((3, 3)))
        D = np.array([[Cf[i, k] * u ** ((qv[i] - qw[k]) % 3) for k in range(3)] for i in range(3)])
        e = np.sort(np.linalg.eigvalsh(D @ D.conj().T))[::-1]; out.append([math.log(e[0] / e[1]), math.log(e[1] / e[2])])
    return np.median(np.array(out), axis=0).tolist()
O["hermitian"] = {"one triplet (0,0,1)": herm_on([0, 0, 1]), "one triplet (1,1,2)": herm_on([1, 1, 2]), "one triplet (0,2,2)": herm_on([0, 2, 2]),
                  "D D^+ between (0,0,1) and (1,1,2)": ddag([0, 0, 1], [1, 1, 2])}
u_dd = math.exp(-T / 2); lo, hi = 1e-6, 0.9
for _ in range(80):
    mid = math.sqrt(lo * hi); (lo, hi) = (mid, hi) if u_of_eps(mid) < u_dd else (lo, mid)
O["DDdag_needed"] = dict(u=u_dd, eps=hi, breaking=0.74 * hi, ratio_to_bound=0.74 * hi / 2e-3)
print("(3) median log steps:", {k: np.round(v, 2).tolist() for k, v in O["hermitian"].items()})
print(f"(3) Hermitian S = D D^+ would need u = {u_dd:.3f}, eps = {hi:.3f}, breaking {0.74*hi:.3f} = {0.74*hi/2e-3:.0f} x the lepton bound")
# (4) runaway slopes
lam = {"twisted-torus curvature (V ~ L^-4)": 2.0, "H-flux on the base (V ~ L^-6)": 3.0, "Casimir (V ~ L^-8)": 4.0}
O["runaway"] = dict(slopes=lam, acceleration_needs="lambda < sqrt2 = 1.414; w ~ -0.9 today needs lambda ~ 0.6")
print("(4) radion slopes lambda:", lam, " -> no acceleration (needs < 1.414)")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13051.json"), "w"), indent=1, default=str)
