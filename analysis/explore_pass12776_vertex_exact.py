r"""Pass 12776 (3): nonperturbative matter and hopping couplings of a single vertex code, balanced SM code vs original SM code.
Matter term: errors of type B (shift x_i -> x_i +- 1, amplitude g) on all n qutrits, energy Delta x #violated SB checks; the conserved SA
checks act as shifts, so the problem lives exactly on cosets F_3^n / rowspace(SA) (3^10 states balanced, 3^11 original).  The lowest three
levels are the logical qutrit in a translation-momentum basis, E_q = -2 g_m cos(2 pi q / 3): g_m(g) = (E_1 - E_0)/3.
Hopping term: type-A errors on the support of one minimal hopping logical (27 states), penalty 2 Delta per violated SA check (two blocks):
J(g) = (E_1 - E_0)/3.  Compare with C_m g^dB / Delta^(dB-1) and C_J g^3 / Delta^2 and find where g_m / J crosses the finite-size crossover
values g*/J (2.36 - 2.61).  Also the gap above the logical manifold (does it close first?).
usage: py -3 analysis/explore_pass12776_vertex_exact.py"""
import json, os, io, contextlib, itertools, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12774_round.py"), encoding="utf-8").read().split("codes = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12774_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
W15, stats, nullspace_mod, rowspace, amp = (G[k] for k in ("W15", "stats", "nullspace_mod", "rowspace", "amp"))
W = np.array(W15); c = (-W[:, 4]) % 3
GX = (((1 - W[:, :4].T) // 2) * c) % 3
a = np.zeros(15, dtype=np.int64); a[[0, 13, 14]] = [1, 2, 1]
r = (c - a) % 3


def rref(M):
    M = np.array(M) % 3; piv = []; rk = 0
    for col in range(M.shape[1]):
        p = next((i for i in range(rk, M.shape[0]) if M[i, col]), None)
        if p is None:
            continue
        M[[rk, p]] = M[[p, rk]]; M[rk] = M[rk] * pow(int(M[rk, col]), -1, 3) % 3
        for i in range(M.shape[0]):
            if i != rk and M[i, col]:
                M[i] = (M[i] - M[i, col] * M[rk]) % 3
        piv.append(col); rk += 1
    return M[:rk], piv


def matter_levels(SA, SB, gs, vB):
    """Lowest level in each translation-momentum sector q of T = shift by the B-logical vB (exact; one nondegenerate eigenvalue each)."""
    from scipy.sparse.linalg import LinearOperator
    n = SA.shape[1]; R, piv = rref(SA); free = [i for i in range(n) if i not in piv]; nf = len(free); dim = 3 ** nf
    idx = np.arange(dim); X = np.zeros((dim, n), dtype=np.int64)
    for j, f in enumerate(free):
        X[:, f] = (idx // 3 ** (nf - 1 - j)) % 3
    viol = ((X @ SB.T) % 3 != 0).sum(1).astype(float)
    pw = 3 ** (nf - 1 - np.arange(nf))
    def red(Y):
        for p_, col in enumerate(piv):
            Y = (Y - np.outer(Y[:, col], R[p_])) % 3
        return Y[:, free] @ pw
    rows, cols = [], []
    for i in range(n):
        for s_ in (1, 2):
            Y = X.copy(); Y[:, i] = (Y[:, i] + s_) % 3; rows.append(idx); cols.append(red(Y))
    S = sp.csr_matrix((np.ones(len(rows) * dim), (np.concatenate(rows), np.concatenate(cols))), shape=(dim, dim))
    Tp = red((X + vB) % 3); w3 = np.exp(2j * np.pi / 3)
    out = []
    for g in gs:
        Es = []
        for q in range(3):
            def Pq(x):
                y = x.copy(); t1 = np.zeros_like(x); t1[Tp] = x; t2 = np.zeros_like(x); t2[Tp] = t1
                return (x + w3 ** (-q) * t1 + w3 ** (-2 * q) * t2) / 3
            def mv(x, q=q):
                y = Pq(x); hy = viol * y - g * (S @ y); return Pq(hy) + 50.0 * (x - y)
            Op = LinearOperator((dim, dim), matvec=mv, dtype=complex)
            x0 = Pq(np.ones(dim, complex) + 0.01 * np.arange(dim) / dim)
            Es.append(float(eigsh(Op, k=1, which="SA", v0=x0, tol=1e-12, ncv=30, maxiter=5000, return_eigenvectors=False)[0].real))
        out.append(Es)
    return dim, np.array(out)


def hop_levels(rep, SA, gs):
    sup = list(np.nonzero(rep)[0]); states = list(itertools.product(range(3), repeat=len(sup))); ix = {s: i for i, s in enumerate(states)}
    E = np.zeros(len(states)); H1 = np.zeros((len(states), len(states)))
    for s in states:
        e = np.zeros(SA.shape[1], dtype=np.int64); e[sup] = s; E[ix[s]] = 2 * ((SA @ e) % 3 != 0).sum()
        for k in range(len(sup)):
            for d in (1, 2):
                t = list(s); t[k] = (t[k] + d) % 3; H1[ix[s], ix[tuple(t)]] += 1
    return np.array([np.sort(np.linalg.eigvalsh(np.diag(E) - g * H1))[:4] for g in gs])


gs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5]
GSTAR = (2.362, 2.614)
res = {}
for name, SA in (("balanced", np.vstack([GX, r]) % 3), ("original", GX)):
    t0 = time.time(); SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
    with contextlib.redirect_stdout(io.StringIO()):
        st = stats(SA, SB, name)
    dB, dA = st["dB"], st["dA"]; Cm = float(Fraction(st["C_m"])); CJs = sorted(float(Fraction(x)) for x in st["C_J"])
    KB = nullspace_mod(SB % 3, 3) % 3; RA = {tuple(x) for x in rowspace(SA)}
    vB = next(v for v in rowspace(KB) if (v != 0).sum() == dB and tuple(v) not in RA)
    dim, lev = matter_levels(SA, SB, gs, vB)
    gm = (0.5 * (lev[:, 1] + lev[:, 2]) - lev[:, 0]) / 3; deg = lev[:, 2] - lev[:, 1]; gap = np.full(len(gs), np.nan)
    # hopping reps: one representative with the smallest and one with the largest C_J
    KA = nullspace_mod(SA % 3, 3) % 3; RB = {tuple(x) for x in rowspace(SB)}
    reps = [v for v in rowspace(KA) if (v != 0).sum() == dA and tuple(v) not in RB]
    byc = {}
    for v in reps:
        byc.setdefault(float(amp(v, SA, scale=2)), v)
    hop = {}
    for cj in (min(byc), max(byc)):
        hl = hop_levels(byc[cj], SA, gs); hop[cj] = (hl[:, 1] - hl[:, 0]) / 3
    rows = []
    for k, g in enumerate(gs):
        row = dict(g=g, g_m_exact=float(gm[k]), g_m_pert=Cm * g ** dB, degeneracy_check=float(deg[k]), q_levels=[float(x) for x in lev[k]])
        for cj, J in hop.items():
            row[f"J_exact_CJ{cj:.4f}"] = float(J[k]); row[f"J_pert_CJ{cj:.4f}"] = cj * g ** 3
            row[f"ratio_exact_CJ{cj:.4f}"] = float(gm[k] / J[k]); row[f"ratio_pert_CJ{cj:.4f}"] = Cm * g ** dB / (cj * g ** 3)
        rows.append(row)
    res[name] = dict(dA=dA, dB=dB, C_m=Cm, C_J=CJs, coset_dim=dim, rows=rows)
    print(f"{name}: (dA,dB)=({dA},{dB}) C_m {Cm:.3f}, C_J {min(byc):.4f}-{max(byc):.4f}, cosets {dim} ({time.time()-t0:.0f}s)", flush=True)
    for row in rows:
        rr = {k: round(v, 4) for k, v in row.items() if k.startswith("ratio")}
        print(f"  g/D={row['g']}: g_m exact/pert {row['g_m_exact']/row['g_m_pert']:.3f}, q1-q2 {row['degeneracy_check']:.1e}, ratios {rr}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12776_vertex_exact.json"), "w"), indent=1)
