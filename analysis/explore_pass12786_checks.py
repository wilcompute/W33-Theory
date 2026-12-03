r"""Pass 12786 (2, 3, 5, 6): four quantitative checks.
(A) GUT-threshold scan for proton decay: two-loop-SM / one-loop-LR unification (Pass 12785) with generic threshold corrections
    delta_i ~ N(0, sigma) added to each 1/alpha_i at M_U (sigma = 0.5, 1.0, 1.5); distribution of tau_p proxy, fraction above Super-K.
(B) GW amplitude for the QCD-locked emergent transition: alpha = latent heat / rho_rad with latent heat 0.16 J per vertex (3D 3-state
    Potts, weakly first order) and the emergent scale ~ T*; standard sound-wave fit Omega h^2 = 2.65e-6 (H/beta) (kappa alpha/(1+alpha))^2
    (100/g*)^(1/3) v_w, kappa = alpha/(0.73 + 0.083 sqrt(alpha) + alpha); compared with the NANOGrav amplitude ~1e-8.
(C) Minimal LRSM tree-level quartic positivity benchmark (beta_i = 0): sample random field directions of Phi (2x2 complex), Delta_L, Delta_R
    (2x2 complex traceless) and minimise V4 / |fields|^4 for a benchmark coupling set.
(D) Validation of the stochastic-matrix-form mapping: on the L = 2 spin-1 zero-flux component, H_SMF has ground energy 0 with ground state
    proportional to exp(-K sum e^2 / 2).
usage: py -3 analysis/explore_pass12786_checks.py"""
import json, os, math, io, contextlib
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
out = {}
rng = np.random.default_rng(12786)
# ---------------- (A) ----------------
MZ = 91.1876; aem_inv = 127.95; s2w = 0.23122; a3 = 0.1179
gg = lambda ainv: math.sqrt(4 * math.pi / ainv)
g0 = [gg((3 / 5) * aem_inv * (1 - s2w)), gg(aem_inv * s2w), gg(1 / a3), 0.9369]
b1 = np.array([41 / 10, -19 / 6, -7]); B2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]); cY = np.array([17 / 10, 3 / 2, 2])
def rhs(t, y):
    gs = y[:3]; yt = y[3]; k = 1 / (16 * math.pi ** 2)
    return np.concatenate([k * b1 * gs ** 3 + k * k * gs ** 3 * (B2 @ (gs ** 2) - cY * yt ** 2),
                           [k * yt * (4.5 * yt ** 2 - 17 / 20 * gs[0] ** 2 - 9 / 4 * gs[1] ** 2 - 8 * gs[2] ** 2)]])
vR = 2.75e10; sol = solve_ivp(rhs, [0, math.log(vR / MZ)], g0, rtol=1e-10)
i1, i2, i3 = [4 * math.pi / x ** 2 for x in sol.y[:3, -1]]
inv0 = np.array([((5 / 3) * i1 - i2) / (2 / 3), i2, i2, i3]); bLR = np.array([7.0, -7 / 3, -7 / 3, -7.0])
def mu_tau(delta):
    # unification of 2L and 3 with thresholds: solve alpha_L^-1(M) + d_L = alpha_3^-1(M) + d_3
    inv = inv0 + delta
    dt = (inv[1] - inv[3]) / ((bLR[1] - bLR[3]) / (2 * math.pi))
    MU = vR * math.exp(dt); aU = inv[1] - bLR[1] / (2 * math.pi) * dt
    return MU, (MU ** 4) / ((1 / aU) ** 2 * 0.938 ** 5) * 6.58e-25 / 3.15e7
A = {}
for sig in (0.5, 1.0, 1.5):
    taus = np.array([mu_tau(np.array([0, rng.normal(0, sig), 0, rng.normal(0, sig)]))[1] for _ in range(20000)])
    A[str(sig)] = dict(median_tau=float(np.median(taus)), frac_above_superK=float((taus > 2.4e34).mean()), frac_above_hyperK_reach=float((taus > 1e35).mean()))
    print(f"(A) threshold sigma={sig}: median tau {np.median(taus):.1e} yr; P(tau > 2.4e34) = {(taus>2.4e34).mean():.2f}; P(tau > 1e35) = {(taus>1e35).mean():.2f}", flush=True)
out["proton_thresholds"] = dict(v_R=vR, central_tau=mu_tau(np.zeros(4))[1], scan=A)
# ---------------- (B) ----------------
B = []
for Lscale in (0.5, 1.0, 2.0):                          # emergent energy scale relative to T*
    for gstar in (17.0,):
        rho_rad = math.pi ** 2 / 30 * gstar                  # in units T*^4
        alpha = 0.16 * Lscale ** 4 / rho_rad
        kappa = alpha / (0.73 + 0.083 * math.sqrt(alpha) + alpha)
        for bH in (1.0, 10.0):
            Om = 2.65e-6 / bH * (kappa * alpha / (1 + alpha)) ** 2 * (100 / gstar) ** (1 / 3)
            B.append(dict(scale_over_T=Lscale, beta_over_H=bH, alpha=alpha, Omega_h2=Om))
            print(f"(B) emergent scale {Lscale} T*, beta/H={bH}: alpha {alpha:.3f}  Omega h^2 ~ {Om:.1e}  (NANOGrav ~1e-8)", flush=True)
out["gw"] = B
# ---------------- (C) ----------------
def V4(x, c):
    Phi = (x[0:4] + 1j * x[4:8]).reshape(2, 2)
    def trl(v): a, b, d = v[0] + 1j * v[1], v[2] + 1j * v[3], v[4] + 1j * v[5]; return np.array([[a / np.sqrt(2), b], [d, -a / np.sqrt(2)]])
    DL, DR = trl(x[8:14]), trl(x[14:20])
    s2 = np.array([[0, -1j], [1j, 0]]); Pt = s2 @ Phi.conj() @ s2
    tr = np.trace; PP = tr(Phi.conj().T @ Phi).real; PtP = tr(Pt @ Phi.conj().T)
    LL = tr(DL @ DL.conj().T).real; RR = tr(DR @ DR.conj().T).real
    v = c["l1"] * PP ** 2 + c["l2"] * 2 * (PtP ** 2).real + c["l3"] * abs(PtP) ** 2 + c["l4"] * PP * 2 * PtP.real
    v += c["r1"] * (LL ** 2 + RR ** 2) + c["r2"] * (abs(tr(DL @ DL)) ** 2 + abs(tr(DR @ DR)) ** 2) + c["r3"] * LL * RR
    v += c["r4"] * 2 * (tr(DL @ DL) * tr(DR.conj().T @ DR.conj().T)).real
    v += c["a1"] * PP * (LL + RR) + c["a3"] * (tr(Phi @ Phi.conj().T @ DL @ DL.conj().T) + tr(Phi.conj().T @ Phi @ DR @ DR.conj().T)).real
    n = (x @ x) ** 2
    return float(v.real / n)
bench = dict(l1=0.13, l2=0.0, l3=0.5, l4=0.0, r1=0.1, r2=0.05, r3=0.5, r4=0.0, a1=0.1, a3=1.0)
mins = []
for _ in range(400):
    x0 = rng.normal(size=20); res = minimize(V4, x0, args=(bench,), method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-6, fatol=1e-9))
    mins.append(res.fun)
out["lrsm_positivity"] = dict(benchmark=bench, min_V4_over_norm4=float(min(mins)), note="beta_i = 0, alpha_2 = 0; random-start minimisation, not a proof")
print(f"(C) LRSM benchmark {bench}: min V4/|x|^4 over 400 minimisations = {min(mins):.4f}", flush=True)
# ---------------- (D) ----------------
Q = {"__file__": os.path.join(HERE, "explore_pass12783_qlink.py"), "__name__": "q"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, "explore_pass12783_qlink.py"), encoding="utf-8").read().split("res = {}")[0], Q)
import scipy.sparse as sps
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh
st = Q["gauss_states"](2); E2, P = Q["build"](2, st)
A01 = (P > 0).astype(float); nc, lab = connected_components(A01, directed=False); keep = np.where(lab == np.argmax(np.bincount(lab)))[0]
A01 = A01[keep][:, keep].tocsr(); E2k = E2[keep]
D = {}
for K in (0.5, 1.0):
    w = np.exp(-0.5 * K * E2k)                                   # sqrt(pi)
    Arow = A01.multiply(1.0).tocoo()
    vals = np.exp(-0.5 * K * (E2k[Arow.row] - E2k[Arow.col]))     # W(C->C') = sqrt(pi(C')/pi(C)) with C = col, C' = row
    W = sps.csr_matrix((vals, (Arow.row, Arow.col)), shape=A01.shape)
    H = sps.diags(np.asarray(W.sum(axis=0)).ravel()) - W                                   # generator-like; make it symmetric:
    Hs = sps.diags(1 / w) @ (sps.diags(np.asarray(W.sum(axis=0)).ravel()) - W) @ sps.diags(w)  # similarity check not needed; use symmetric form
    Sym = sps.csr_matrix((np.ones_like(vals), (Arow.row, Arow.col)), shape=A01.shape)        # -1 off-diagonal per allowed flip
    diag = np.asarray((Sym.multiply(sps.csr_matrix((vals, (Arow.row, Arow.col)), shape=A01.shape))).sum(axis=0)).ravel()
    Hsym = sps.diags(diag) - Sym
    e0, v0 = eigsh(Hsym.astype(float), k=1, which="SA")
    v0 = np.abs(v0[:, 0]); wn = w / np.linalg.norm(w)
    D[str(K)] = dict(ground_energy=float(e0[0]), overlap_with_sqrt_pi=float(v0 @ wn), dim=int(len(keep)))
    print(f"(D) L=2 spin-1 SMF, K={K}: ground energy {e0[0]:.2e}, overlap with sqrt(pi) {v0 @ wn:.8f} (dim {len(keep)})", flush=True)
out["smf_validation"] = D
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12786_checks.json"), "w"), indent=1)
