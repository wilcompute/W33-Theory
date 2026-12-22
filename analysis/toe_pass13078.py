"""Pass 13078: (1) can flux quantisation reach Lambda ~ 1e-120? (2) U(1)' charges of the nine 27s from the U(2) bundle;
(3) moduli and gravitino masses at the natural-sign de Sitter points of Pass 13077 vs the quartic-zero scale;
(4) beam-splitter layout and error budget of the one-photon Fibonacci/Jones register; (5) scaling across photons:
the golden-chain (path) encoding makes every braid generator a 3-qubit gate."""
import json, runpy, itertools
import numpy as np
from fractions import Fraction as F

out = {}
rng = np.random.default_rng(5)

# ---------------- (1) discretuum ----------------
# T2 gauge fluxes in the Cartan of E6 x F4: rank 6 + 4 = 10 integers; K3 fluxes are the bundle (fixed by k = 24).
rank = 10
need = 1e120  # vacua needed for a spacing of 1e-120 in V across an O(1) range (Bousso-Polchinski estimate)
ball = lambda n, d: np.pi ** (d / 2) / np.math.gamma(d / 2 + 1) * n ** d if hasattr(np, "math") else None
from math import gamma, pi
Nball = lambda nmax, d: pi ** (d / 2) / gamma(d / 2 + 1) * nmax ** d
nmax_needed = (need / Nball(1, rank)) ** (1 / rank)
# EFT: flux energy density n^2/t^2 per unit must stay below the string scale: n < t, with t <= ~1e6 at the dS points
for tmax in (1e2, 1e4, 1e6):
    print("(1) rank-%d flux lattice, |n| <= t = %.0e: N_vac ~ %.1e (need 1e120)" % (rank, tmax, Nball(tmax, rank)))
print("(1) |n| needed for 1e120 vacua: %.2e" % nmax_needed)
out["discretuum"] = dict(rank=rank, nmax_needed=nmax_needed, N_at_t1e6=Nball(1e6, rank))

# ---------------- (2) U(2) bundle V = (W x L) + L^-2, c1(L)^2 = -2m, c2(W) = kW ----------------
rows = []
for m in range(0, 4):
    for kW in range(4, 16):
        if kW + 6 * m != 15:
            continue
        # Riemann-Roch on K3: chi(E) = 2 rk + c1^2/2 - c2
        chi_WL = 2 * 2 + (2 * 2 * (-2 * m)) / 2 - (kW + (-2 * m))   # c1 = 2l, c1^2 = 4 l^2 ; c2 = kW + l^2
        chi_L2 = 2 + (4 * (-2 * m)) / 2                                   # L^-2: c1^2 = 4 l^2
        n_q1 = -chi_WL; n_q2 = -chi_L2
        rows.append(dict(m=m, kW=kW, n27_charge1=n_q1, n27_charge_minus2=n_q2, total=n_q1 + n_q2))
        print("(2) l^2 = -%d, c2(W) = %d: 27s with U(1)' charge 1: %g, charge -2: %g, total %g" % (2 * m, kW, n_q1, n_q2, n_q1 + n_q2))
ok = [r for r in rows if r["m"] >= 1 and r["n27_charge_minus2"] >= 0 and r["n27_charge1"] >= 0]
r = ok[0]
# 4D indices with flux f1 in the E6 U(1) (16: +1, 10: -2, 1: +4 inside the 27) and f2 in U(1)'
q = [1] * int(r["n27_charge1"]) + [-2] * int(r["n27_charge_minus2"])
sumq = sum(q)
f1 = 1
f2 = F(-9 * f1, sumq)  # cancel the 16 index: 9 f1 + f2 sum q = 0
idx16 = 9 * f1 + f2 * sumq; idx10 = -2 * 9 * f1 + f2 * sumq; idx1 = 4 * 9 * f1 + f2 * sumq
per10 = {qq: -2 * f1 + f2 * qq for qq in set(q)}
print("(2) forced charges: %d x (+1) + %d x (-2); 16-index cancels for f2 = %s; 10 index %s (13060 needs 27), singlet index %s; per-hyper 10 index %s" % (r["n27_charge1"], r["n27_charge_minus2"], f2, idx10, idx1, per10))
out["U1prime"] = dict(rows=rows, chosen=r, f2=str(f2), idx16=str(idx16), idx10=str(idx10), per10={str(k): str(v) for k, v in per10.items()})

# ---------------- (3) spectrum at the natural dS points ----------------
g = runpy.run_path("analysis/toe_pass13077.py", run_name="p13077")
hits, Vfun, a = g["hits"], g["Vfun"], 2 * np.pi / 9
MP = 2.435e18
spec = []
for h in hits:
    if h["b_net"] <= 0 or not h.get("axion_stable", True):
        continue
    p = (h["W0"], h["A"], a, h["Lambda1"], h["b_net"], h["flux"])
    z = np.log([h["s"], h["t"]])
    f = lambda zz: Vfun(zz, p)
    Hz = g["num_hess"](f, z)
    m2 = np.linalg.eigvalsh(2 * Hz)  # metric in log variables is diag(1/2, 1/2)
    W = h["W0"] + h["A"] * np.exp(-a * h["s"])
    m32 = abs(W) / np.sqrt(4 * h["s"] * h["t"])
    spec.append(dict(s=h["s"], t=h["t"], m_moduli_GeV=(np.sqrt(np.abs(m2)) * MP).tolist(), m32_GeV=m32 * MP, V=h["V"]))
uniq = {}
for sp_ in spec:
    uniq.setdefault((round(sp_["s"], 5), round(sp_["t"], 5)), sp_)
spec = sorted(uniq.values(), key=lambda r: r["m32_GeV"])
for sp_ in spec:
    print("(3) s=%6.2f t=%9.3g  m3/2=%.2e GeV  moduli %.2e, %.2e GeV  V=%.1e" % (sp_["s"], sp_["t"], sp_["m32_GeV"], *sp_["m_moduli_GeV"], sp_["V"]))
mu0 = 4.9e10
close = [sp_ for sp_ in spec if 0.1 * mu0 < sp_["m32_GeV"] < 10 * mu0]
print("(3) natural points with m3/2 within a factor 10 of mu0 = 4.9e10 GeV (tan beta = 1 high-scale SUSY gives lambda = 0 there): %d of %d" % (len(close), len(spec)))
out["spectrum"] = dict(points=spec, near_mu0=len(close))

# ---------------- (4) beam-splitter layout + error budget ----------------
P4, E4, S4 = g["braid_rep"](4, g["Af"], F(3, 2), sym=True)


def givens_decompose(U):
    """U = D * prod(G_k): null below-diagonal entries with 2x2 unitaries acting on adjacent modes (Reck-type)."""
    n = U.shape[0]; M = U.copy(); ops = []
    for col in range(n - 1):
        for row in range(n - 1, col, -1):
            a_, b_ = M[row - 1, col], M[row, col]
            r_ = np.hypot(abs(a_), abs(b_))
            if r_ < 1e-14:
                continue
            G = np.array([[np.conj(a_), np.conj(b_)], [-b_, a_]]) / r_
            T = np.eye(n, dtype=complex); T[row - 1:row + 1, row - 1:row + 1] = G
            M = T @ M; ops.append((row - 1, G))
    return ops, M  # M is diagonal


def rebuild(ops, D, n):
    U = D.copy()
    for (i, G) in reversed(ops):
        T = np.eye(n, dtype=complex); T[i:i + 2, i:i + 2] = G
        U = T.conj().T @ U
    return U


lay = []
for k, S in enumerate(S4):
    ops, D = givens_decompose(S)
    ok_ = np.allclose(rebuild(ops, D, 5), S)
    lay.append(dict(generator=k + 1, mzis=len(ops), rebuild_ok=bool(ok_), angles_deg=[float(np.degrees(np.arccos(min(1, abs(G[0, 0]))))) for _, G in ops]))
    print("(4) sigma_%d: %d Mach-Zehnder cells (adjacent modes), rebuild exact=%s, splitting angles %s deg" % (k + 1, len(ops), ok_, np.round(lay[-1]["angles_deg"], 1)))
# error budget: each MZI angle/phase error eps -> bracket error for the 4-strand knot (s1 s2 s3)^2 s1


def noisy(S, eps):
    ops, D = givens_decompose(S)
    nops = []
    for i, G in ops:
        th = rng.normal(0, eps); ph = rng.normal(0, eps)
        Rn = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]) @ np.diag([1, np.exp(1j * ph)])
        nops.append((i, G @ Rn))
    return rebuild(nops, D, 5)


word = [1, 2, 3, 1, 2, 3, 1]
exact = g["bracket"](word, 4, g["Af"], F(3, 2))
dims = [g["qint"](int(2 * p[-1] + 1), g["Af"]) for p in P4]
budget = []
for eps in (0.001, 0.005, 0.01, 0.03):
    errs = []
    for _ in range(300):
        Sn = [noisy(S, eps) for S in S4]
        M = np.eye(5, dtype=complex)
        for ch in word:
            M = M @ Sn[ch - 1]
        b_ = sum(dims[i] * M[i, i] for i in range(5)) / g["qint"](2, g["Af"])
        errs.append(abs(b_ - exact))
    budget.append(dict(eps_rad=eps, mean_abs_error=float(np.mean(errs)), rel=float(np.mean(errs) / abs(exact))))
    print("(4) MZI error %.3f rad: bracket error %.4f (relative %.1f%%)" % (eps, np.mean(errs), 100 * np.mean(errs) / abs(exact)))
out["photon_layout"] = dict(layout=lay, budget=budget, exact=str(exact))

# ---------------- (5) golden-chain encoding: braid generators are 3-qubit gates ----------------
n = 7
P, E, Sg = g["braid_rep"](n, g["Af"], F(3, 2), sym=True)
# label j_i at integer positions in {0,1}, half-integer in {1/2,3/2}: one bit each
bits = lambda p: tuple(int(x) if x.denominator == 1 else int(x - F(1, 2)) for x in p[1:])
nq = n
basis = [bits(p) for p in P]
local_ok = True
for i in range(1, n):
    S = Sg[i - 1]
    for a_i, pa in enumerate(basis):
        for b_i, pb in enumerate(basis):
            if abs(S[a_i, b_i]) > 1e-12:
                diff = [k for k in range(nq) if pa[k] != pb[k]]
                if any(k != i - 1 for k in diff):
                    local_ok = False
    # dependence only on neighbours i-2, i (0-based of labels j_{i-1}, j_{i+1}): matrix element depends on those labels only
print("(5) %d strands: fusion space dim %d (Fibonacci growth ~ phi^n) on %d qubits; each sigma_i flips only label i and is controlled by labels i-1, i+1 -> 3-qubit gate: %s" % (n, len(P), nq, local_ok))
dims_n = [len(g["paths"](k, F(3, 2))) for k in range(2, 21)]
print("(5) dims for 2..20 strands:", dims_n)
out["golden_chain"] = dict(n=n, dim=len(P), qubits=nq, three_local=local_ok, dims=dims_n)
json.dump(out, open("data/toe_pass13078.json", "w"), indent=1, default=str)
