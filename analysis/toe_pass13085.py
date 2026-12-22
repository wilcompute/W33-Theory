"""Pass 13085: (1) five-brane U(1)s as dark radiation; (2) five-brane-free hidden bundles on F0, F2, dP2-dP8;
(3) audit of the dS vacuum with all four real moduli (s, sigma, t, Im T); (5) the 4-site golden-chain photon experiment."""
import json, math, itertools, contextlib, io, runpy
import numpy as np
from fractions import Fraction as F

out = {}
# ---------------- (1) dark radiation ----------------
g_dec = 106.75
per_dof = (4 / 7) * (10.75 / g_dec) ** (4 / 3)
for nU1 in (28, 73, 100, 112):
    print("(1) %3d massless brane U(1)s once in equilibrium: Delta N_eff = %.1f (Planck+BAO: < ~0.3)" % (nU1, 2 * nU1 * per_dof))
# modulus decay: Delta N_eff = (43/7) (B_dr/B_SM) (g*(T_d)/10.75)^(-1/3)
for gd in (10.75, 61.75, 106.75):
    Bmax = 0.3 / ((43 / 7) * (gd / 10.75) ** (-1 / 3))
    print("(1) modulus decaying at g* = %.2f: B(dark U(1)s)/B(SM) must be < %.3f; with ~100 U(1)s vs 12 SM gauge bosons and equal couplings the ratio is %.1f" % (gd, Bmax, 100 / 12))
out["dark_radiation"] = dict(per_dof=per_dof, thermal_100=200 * per_dof, B_max_g61=0.3 / ((43 / 7) * (61.75 / 10.75) ** (-1 / 3)))

# ---------------- (2) other bases ----------------
def base_data(name):
    if name.startswith("F"):
        r = int(name[1:])
        G = np.array([[-r, 1], [1, 0]]); c1 = np.array([2, r + 2]); chi = 4
        curves = [np.array([1, 0]), np.array([0, 1])]  # S, E generate the Mori cone
        neg = [np.array([1, 0])] if r >= 1 else []
        conic = [np.array([0, 1])] + ([np.array([1, 0])] if r == 0 else [])
        return G, c1, chi, curves, neg, conic
    k = int(name[2:])
    G = np.diag([1] + [-1] * k); c1 = np.array([3] + [-1] * k); chi = 3 + k  # classes aH + sum b_i E_i (b_i = coefficient)
    curves = []
    for a in range(0, 4):
        for bs in itertools.product(range(-3, 1), repeat=k):
            v = np.array((a,) + bs)
            if v @ G @ v == -1 and c1 @ G @ v == 1:
                curves.append(v)
    neg = curves[:]
    conic = [np.array([1] + [-1 if j == i else 0 for j in range(k)]) for i in range(k)]
    return G, c1, chi, curves, neg, conic


def search(name):
    G, c1, chi, curves, neg, conic = base_data(name)
    d = lambda u, v: int(u @ G @ v)
    c1sq = d(c1, c1)
    nef = lambda D: all(d(D, C) >= 0 for C in curves)
    eff = lambda D: nef(D) or any(np.array_equal(D, C) for C in curves) or not D.any()
    def omega(n, lam, eta):
        Dm = eta - n * c1
        return -F(n ** 3 - n, 24) * c1sq + (lam * lam - F(1, 4)) * F(n, 2) * d(eta, Dm)
    found = []
    for D, lam1 in [(D_, F(3, 2)) for D_ in neg[:3]] + [(D_, F(1, 2)) for D_ in conic[:2]]:
        eta1 = 3 * c1 + D
        if not nef(eta1) or lam1 * d(eta1, D) != 3:
            continue
        room = 12 * c1 - eta1
        room_f = chi + 11 * c1sq - omega(3, lam1, eta1)
        for hname, n, idx, lams, par in [("SU2_i1->E7", 2, 1, range(-8, 9), True), ("SU2_i3->F4xSU2", 2, 3, range(-8, 9), True), ("SU3->E6", 3, 1, [F(2 * m + 1, 2) for m in range(-8, 8)], False)]:
            if (room % idx).any():
                continue
            eta2 = room // idx
            if not (nef(eta2) and eff(eta2 - n * c1)):
                continue
            if par and ((eta2 - c1) % 2).any():
                continue
            for lam in lams:
                if idx * omega(n, F(lam), eta2) == room_f:
                    found.append(dict(base=name, visible_D=D.tolist(), hidden=hname, eta2=eta2.tolist(), lam=str(lam)))
    return found


allf = []
for b in ("F0", "F1", "F2", "dP2", "dP3", "dP4", "dP5", "dP6", "dP7", "dP8"):
    f = search(b)
    allf += f
    print("(2) %-4s five-brane-free completions: %d" % (b, len(f)), f[:2] if f else "")
out["fivebrane_free"] = allf

# ---------------- (3) four-field audit ----------------
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("analysis/toe_pass13077.py", run_name="p13077")
hits = [h for h in g["hits"] if h["b_net"] > 0 and h.get("axion_stable")]
a = 2 * np.pi / 9


def V4(x, h):
    s, sig, t, tau = x
    S = s + 1j * sig
    W = h["W0"] + h["A"] * np.exp(-a * S)  # W independent of T
    DS = -a * h["A"] * np.exp(-a * S) - W / (2 * s)
    DT = -W / (2 * t)
    VF = (4 * s * s * abs(DS) ** 2 + 4 * t * t * abs(DT) ** 2 - 3 * abs(W) ** 2) / (4 * s * t)
    U = h["Lambda1"] * t / s ** 2 - h["b_net"] / (s * t) + h["flux"] / (s * t * t)
    return VF + U


rows3 = []
for h in hits[:30]:
    x0 = np.array([h["s"], 0.0, h["t"], 0.0])
    eps = np.array([1e-4 * h["s"], 1e-4, 1e-4 * h["t"], 1e-4])
    Hm = np.zeros((4, 4)); gr = np.zeros(4)
    for i in range(4):
        e = np.zeros(4); e[i] = eps[i]
        gr[i] = (V4(x0 + e, h) - V4(x0 - e, h)) / (2 * eps[i])
        for j in range(4):
            f_ = np.zeros(4); f_[j] = eps[j]
            Hm[i, j] = (V4(x0 + e + f_, h) - V4(x0 + e - f_, h) - V4(x0 - e + f_, h) + V4(x0 - e - f_, h)) / (4 * eps[i] * eps[j])
    ev = np.linalg.eigvalsh((Hm + Hm.T) / 2)
    rows3.append(dict(s=h["s"], t=h["t"], grad_rel=float(np.max(np.abs(gr * np.array([h["s"], 1, h["t"], 1]))) / abs(V4(x0, h))),
                      eig=ev.tolist(), ImT_flat=bool(abs(Hm[3, 3]) < 1e-12 * abs(V4(x0, h)) / 1e-0)))
uniq = {}
for r_ in rows3:
    uniq.setdefault((round(r_["s"], 4), round(r_["t"], 4)), r_)
for r_ in uniq.values():
    print("(3) s=%.2f t=%.3g: |grad| rel %.1e, Hessian eigenvalues %s, Im T flat: %s" % (r_["s"], r_["t"], r_["grad_rel"], ["%.1e" % e for e in r_["eig"]], r_["ImT_flat"]))
out["audit4"] = list(uniq.values())

# ---------------- (5) 4-site photon experiment ----------------
def qint(n, A):
    return ((-1) ** (n - 1) * (A ** (2 * n) - A ** (-2 * n)) / (A ** 2 - A ** (-2))).real


L = 4; jmax = F(3, 2); A = np.exp(1j * (math.pi - math.pi / 5) / 2)
labels = [F(x, 2) for x in range(0, 4)]
P = [[j] for j in labels]
for _ in range(L - 1):
    P = [p + [p[-1] + dd] for p in P for dd in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + dd <= jmax]
P = [p for p in P if abs(p[-1] - p[0]) == F(1, 2)]
idx = {tuple(p): i for i, p in enumerate(P)}
E = []
for i in range(L):
    M = np.zeros((len(P), len(P)))
    for k, p in enumerate(P):
        jm, jp = p[(i - 1) % L], p[(i + 1) % L]
        if jm != jp:
            continue
        for ji in (jm - F(1, 2), jm + F(1, 2)):
            if 0 <= ji <= jmax:
                q = list(p); q[i] = ji; kq = idx.get(tuple(q))
                if kq is not None:
                    M[kq, k] += math.sqrt(qint(int(2 * p[i] + 1), A) * qint(int(2 * ji + 1), A)) / qint(int(2 * jm + 1), A)
    E.append(M)
H = -sum(E)
w, vecs = np.linalg.eigh(H)
psi = vecs[:, 0]
ev_e = [float(psi @ e @ psi) for e in E]
print("(5) 4-site ring: %d modes, E0 = %.6f, <e_i> = %s (each e_i = phi x projector; eigenvalues %s)" % (len(P), w[0], np.round(ev_e, 6), np.round(np.unique(np.round(np.linalg.eigvalsh(E[0]), 6)), 4)))
# measurement: <e_i> = phi * P(outcome 'fused to vacuum') in the eigenbasis of e_i; error budget for a mesh with per-cell error eps
rng = np.random.default_rng(2)
def rand_unitary_near(n, eps):
    X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); Hh = (X + X.conj().T) / 2
    wv, V = np.linalg.eigh(Hh)
    return V @ np.diag(np.exp(1j * eps * wv * math.sqrt(n))) @ V.conj().T  # ~ n(n-1)/2 cells with error eps
budget = []
for eps in (0.001, 0.003, 0.01):
    errs = []
    for _ in range(300):
        Up = rand_unitary_near(len(P), eps)
        ph = Up @ psi
        errs.append(abs(float(np.real(ph.conj() @ H @ ph)) - w[0]))
    budget.append(dict(eps=eps, E0_err=float(np.mean(errs)), rel=float(np.mean(errs) / abs(w[0]))))
    print("(5) state-preparation error %.3f rad per cell: |dE0| = %.2e (relative %.2e)" % (eps, np.mean(errs), np.mean(errs) / abs(w[0])))
# sensitivity of c to an error in E0(4) with exact E0(6), E0(8)
def ringE(Lr):
    Pr = [[j] for j in labels]
    for _ in range(Lr - 1):
        Pr = [p + [p[-1] + dd] for p in Pr for dd in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + dd <= jmax]
    Pr = [p for p in Pr if abs(p[-1] - p[0]) == F(1, 2)]
    ix = {tuple(p): i for i, p in enumerate(Pr)}
    Hr = np.zeros((len(Pr), len(Pr)))
    for k, p in enumerate(Pr):
        for i in range(Lr):
            jm, jp = p[(i - 1) % Lr], p[(i + 1) % Lr]
            if jm != jp:
                continue
            for ji in (jm - F(1, 2), jm + F(1, 2)):
                if 0 <= ji <= jmax:
                    q = list(p); q[i] = ji; kq = ix.get(tuple(q))
                    if kq is not None:
                        Hr[kq, k] -= math.sqrt(qint(int(2 * p[i] + 1), A) * qint(int(2 * ji + 1), A)) / qint(int(2 * jm + 1), A)
    return np.linalg.eigvalsh(Hr)[0]
Es = {4: w[0], 6: ringE(6), 8: ringE(8)}
v = math.pi * math.sin(math.pi / 5) / (math.pi / 5)
def cfit(E4):
    Ls = [4, 6, 8]; Ev = [E4, Es[6], Es[8]]
    M = np.vstack([Ls, -math.pi * v / (6 * np.array(Ls, float)), 1 / np.array(Ls, float) ** 3]).T
    return np.linalg.lstsq(M, np.array(Ev), rcond=None)[0][1]
dc = (cfit(w[0] + 1e-3) - cfit(w[0] - 1e-3)) / 2e-3
print("(5) dc/dE0(4) = %.2f: an E0(4) error of 1e-3 shifts c by %.3f" % (dc, abs(dc) * 1e-3))
out["photon4"] = dict(modes=len(P), E0=float(w[0]), e_exp=ev_e, budget=budget, dc_dE4=float(dc))
json.dump(out, open("data/toe_pass13085.json", "w"), indent=1, default=str)
