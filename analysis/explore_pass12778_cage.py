r"""Pass 12778 (new): Aharonov-Bohm caging of the Higgs hopping -- phase-engineered link drives.
The hopping coupling J is a sum over the representatives of the hopping logical class (Pass 12777); representatives differ by X-type
stabilizers.  Give the link drive a phase per site, -h sum_i (e^{i theta_i} X_i^A X_i^B^dag + h.c.): representative v picks up
exp(i theta.sigma(v)) (sigma(1) = +1, sigma(2) = -1), and the relative phases theta.s (s a stabilizer) are physical (flux through
stabilizer loops; for theta_i in 2 pi/3 Z, equivalent to a nontrivial X-stabilizer eigenvalue sector on one block).  The matter class has a
single representative, so g_m is untouched.  Choose Z3 phases (discrete local search over many starts; among leading-order minima pick
the pattern with the largest exact ratio at g/Delta = 0.2), then compute the exact two-block J (Peierls phases on the coset graph,
|J| from the Fourier component of the three momentum levels) and the ratio g_m/|J| for: original SM code, balanced 15-qutrit, local 8+6.
Also: the residual phase arg J (a background flux in the effective Z3 model) and robustness to Gaussian phase noise.
usage: py -3 analysis/explore_pass12778_cage.py"""
import json
import os, io, contextlib, itertools, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh, LinearOperator
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12777_twoblock.py"), encoding="utf-8").read().split("codes = {")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12777_twoblock.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
GX, r, c, nullspace_mod, rowspace, amp, code_8p6 = (G[k] for k in ("GX","r","c","nullspace_mod","rowspace","amp","code_8p6"))
VG = G["G"]
rref, matter_levels = VG["rref"], VG["matter_levels"]
def levels_phase(Q, D, gs, vT, th):
    """quotient rowspace(Q), energies = # violated rows of D, hopping with Peierls phases th; momentum levels of translation by vT."""
    n = Q.shape[1]; R, piv = rref(Q); free = [i for i in range(n) if i not in piv]; nf = len(free); dim = 3 ** nf
    idx = np.arange(dim); X = np.zeros((dim, n), dtype=np.int64)
    for j, f in enumerate(free): X[:, f] = (idx // 3 ** (nf - 1 - j)) % 3
    viol = ((X @ D.T) % 3 != 0).sum(1).astype(float); pw = 3 ** (nf - 1 - np.arange(nf))
    def red(Y):
        for p_, col in enumerate(piv): Y = (Y - np.outer(Y[:, col], R[p_])) % 3
        return Y[:, free] @ pw
    rows, cols, vals = [], [], []
    for i in range(n):
        for s_ in (1, 2):
            Y = X.copy(); Y[:, i] = (Y[:, i] + s_) % 3; rows.append(idx); cols.append(red(Y))
            vals.append(np.full(dim, np.exp(-1j * th[i]) if s_ == 1 else np.exp(1j * th[i])))
    S = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(dim, dim))
    assert abs(S - S.getH()).max() < 1e-12
    Tp = red((X + vT) % 3); w3 = np.exp(2j * np.pi / 3); out = []
    for g in gs:
        Es = []
        for q in range(3):
            def Pq(x):
                t1 = np.zeros_like(x); t1[Tp] = x; t2 = np.zeros_like(x); t2[Tp] = t1
                return (x + w3 ** (-q) * t1 + w3 ** (-2 * q) * t2) / 3
            def mv(x, q=q):
                y = Pq(x); return Pq(viol * y - g * (S @ y)) + 50.0 * (x - y)
            x0 = Pq(np.ones(dim, complex) + 0.01 * np.arange(dim) / dim)
            Es.append(float(eigsh(LinearOperator((dim, dim), matvec=mv, dtype=complex), k=1, which="SA", v0=x0, tol=1e-12, ncv=30, maxiter=5000, return_eigenvectors=False)[0].real))
        out.append(Es)
    return np.array(out)


def disc_search(aA, Sg, n, sup, starts=300, seed=0):
    rng = np.random.default_rng(seed); best = None
    W = np.exp(2j*np.pi*np.arange(3)/3)
    for _ in range(starts):
        k = np.zeros(n, int); k[sup] = rng.integers(0, 3, len(sup))
        cur = abs((aA * W[(Sg @ k).astype(int) % 3]).sum())
        improved = True
        while improved:
            improved = False
            for i in sup:
                for t in range(3):
                    if t == k[i]: continue
                    k2 = k.copy(); k2[i] = t; v = abs((aA * W[(Sg @ k2).astype(int) % 3]).sum())
                    if v < cur - 1e-12: k, cur, improved = k2, v, True
        if best is None or cur < best[0]: best = (cur, k.copy())
    return best


def run(SA, cc, name, gs, n_keep=6):
    SB = nullspace_mod(np.vstack([SA, cc]) % 3, 3) % 3
    KA = nullspace_mod(SA % 3, 3) % 3; KB = nullspace_mod(SB % 3, 3) % 3
    RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
    lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
    dA = int(min((v != 0).sum() for v in lA)); dB = int(min((v != 0).sum() for v in lB))
    rA = [v for v in lA if (v != 0).sum() == dA]; rB = [v for v in lB if (v != 0).sum() == dB]
    vA = rA[0]; vB = next(v for v in rB if int(vA @ v) % 3 == 1); cA = [v for v in rA if int(vB @ v) % 3 == 1]
    aA = np.array([float(amp(v, SA, scale=2)) for v in cA]); Sg = np.array([[1 if x == 1 else (-1 if x == 2 else 0) for x in v] for v in cA], float)
    n = SA.shape[1]; sup = sorted(set(np.nonzero(np.abs(Sg).sum(0))[0]))
    cands = {}
    for seed in range(n_keep):
        v, k = disc_search(aA, Sg, n, sup, starts=200, seed=seed); cands[tuple(k)] = v
    _, lm = matter_levels(SA, SB, gs, vB); gm = (0.5 * (lm[:, 1] + lm[:, 2]) - lm[:, 0]) / 3
    w3 = np.exp(2j * np.pi / 3); i02 = gs.index(0.2)
    def Jof(th):
        lj = levels_phase(SB, SA, [g / 2 for g in gs], vA, th); F = lj @ (w3 ** np.arange(3))
        return 2 * np.abs(F) / 3, np.angle(-F)
    J0, _ = Jof(np.zeros(n))
    best = None
    for k, v in cands.items():
        J, ph = Jof(2 * np.pi * np.array(k) / 3)
        if best is None or gm[i02] / J[i02] > best["ratio"][i02]:
            best = dict(k=list(map(int, k)), leading_CJ=float(v), J=J.tolist(), argJ=ph.tolist(), ratio=(gm / J).tolist())
    rng = np.random.default_rng(7); noise = {}
    for sig in (0.05, 0.15, 0.3):
        Jn, _ = Jof(2 * np.pi * np.array(best["k"]) / 3 + rng.normal(0, sig, n)); noise[str(sig)] = (gm / Jn).tolist()
    res = dict(n=n, dA=dA, dB=dB, n_hop_reps=len(cA), leading_CJ_nophase=float(aA.sum()), g=gs, g_m=gm.tolist(), J_nophase=J0.tolist(),
               ratio_nophase=(gm / J0).tolist(), n_leading_minima_tried=len(cands), best=best, ratio_with_phase_noise=noise)
    print(f"{name}: n={n} (dA,dB)=({dA},{dB}) {len(cA)} hopping reps; leading |C_J| {aA.sum():.4f} -> {best['leading_CJ']:.4f} (Z3 pattern {best['k']})", flush=True)
    print("   ratio no phase:  " + ", ".join(f"{g}:{x:.2f}" for g, x in zip(gs, res["ratio_nophase"])), flush=True)
    print("   ratio Z3 phases: " + ", ".join(f"{g}:{x:.2f}" for g, x in zip(gs, best["ratio"])), flush=True)
    print("   arg J / (2pi/3): " + ", ".join(f"{x/(2*np.pi/3):.3f}" for x in best["argJ"]), flush=True)
    for s, v in noise.items():
        print(f"   phase noise {s} rad: " + ", ".join(f"{g}:{x:.2f}" for g, x in zip(gs, v)), flush=True)
    return res


gs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3]
out = {}
SA86, c86 = code_8p6()
for name, (SA, cc) in (("balanced15", (np.vstack([GX, r]) % 3, c)), ("local_8p6", (SA86, c86)), ("original", (GX % 3, c))):
    out[name] = run(SA, cc, name, gs)
    json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12778_cage.json"), "w"), indent=1)
