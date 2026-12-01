r"""Pass 12771 (1): Gauss-law-projected pure Z3 lattice gauge theory on triangular Lx x Ly tori, in tree (maximal) gauge.
Pass 12770 found that in unitary gauge the low manifold at J = 0 is 3^(V-1)*9 = 243-fold (static charges x holonomies). Here the Hilbert
space is restricted to gauge-invariant states (G_v = 1 at every vertex, no static charges): link variables on a spanning tree are fixed to 0,
the remaining E - V + 1 links are free, and the electric term on a tree link t becomes a simultaneous shift of every non-tree link crossing the
cut that t separates (X_t G_S^{-1}).  H = -2K sum_f cos(flux_f) - h sum_e (X_e + X_e^dag), K = 1.
Lowest 10 levels: in the deconfined phase the 9 electric-flux (centre-symmetry) sectors are quasi-degenerate with splittings ~ h^(cut length)
and a gap ~ 6K to the first flux-pair excitation.  Tori 2x2 (9 free links, 3^9 states) and 2x3 (13 free links, 3^13 = 1.6M states).
usage: py -3 analysis/explore_pass12771_gauss.py"""
import json, math, os, time
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


def tri_torus(Lx, Ly):
    vid = lambda i, j: (i % Lx) * Ly + (j % Ly)
    E, idx = [], {}
    for i in range(Lx):
        for j in range(Ly):
            for d, (di, dj) in (("x", (1, 0)), ("y", (0, 1)), ("d", (1, 1))):
                idx[(i, j, d)] = len(E); E.append((vid(i, j), vid(i + di, j + dj)))
    F = []
    for i in range(Lx):
        for j in range(Ly):
            F.append([(idx[(i, j, "x")], 1), (idx[((i + 1) % Lx, j, "y")], 1), (idx[(i, j, "d")], -1)])
            F.append([(idx[(i, j, "y")], 1), (idx[(i, (j + 1) % Ly, "x")], 1), (idx[(i, j, "d")], -1)])
    return Lx * Ly, E, F


def tree_gauge(V, E):
    seen = {0}; tree = []; frontier = [0]
    while frontier:
        nxt = []
        for v in frontier:
            for k, (a, b) in enumerate(E):
                for (p, q) in ((a, b), (b, a)):
                    if p == v and q not in seen:
                        seen.add(q); tree.append(k); nxt.append(q)
        frontier = nxt
    free = [k for k in range(len(E)) if k not in tree]
    ax = {k: n for n, k in enumerate(free)}
    moves = [{ax[k]: 1} for k in free]
    for t in tree:
        u, w = E[t]
        adj = {v: [] for v in range(V)}
        for k in tree:
            if k != t:
                a, b = E[k]; adj[a].append(b); adj[b].append(a)
        S = {w}; st = [w]
        while st:
            v = st.pop()
            for q in adj[v]:
                if q not in S:
                    S.add(q); st.append(q)
        assert u not in S
        mv = {}
        for k in free:
            a, b = E[k]
            if (b in S) and (a not in S):
                mv[ax[k]] = -1
            elif (a in S) and (b not in S):
                mv[ax[k]] = 1
        moves.append(mv)
    return free, ax, moves


def centre_ops(Lx, Ly, E, ax, moves, free):
    """Electric centre (1-form) symmetries: shift every link crossing a non-contractible dual cycle by +1 (tree links via their cut moves)."""
    nf = len(free); tree_moves = {}
    tree = [k for k in range(len(E)) if k not in ax]
    for t, m in zip(tree, moves[nf:]):
        tree_moves[t] = m
    def edges_of(cut):
        out = []
        for i in range(Lx):
            for j in range(Ly):
                for n, d in enumerate("xyd"):
                    k = (i * Ly + j) * 3 + n
                    if cut == 1 and i == Lx - 1 and d in "xd":
                        out.append(k)
                    if cut == 2 and j == Ly - 1 and d in "yd":
                        out.append(k)
        return out
    ops = []
    for cut in (1, 2):
        tot = {}
        for k in edges_of(cut):
            m = {ax[k]: 1} if k in ax else tree_moves[k]
            for a, s_ in m.items():
                tot[a] = (tot.get(a, 0) + s_) % 3
        ops.append({a: s_ for a, s_ in tot.items() if s_})
    return ops


def build(Lx, Ly, K=1.0):
    V, E, F = tri_torus(Lx, Ly)
    free, ax, moves = tree_gauge(V, E)
    nf = len(free); dim = 3 ** nf
    grids = np.indices([3] * nf).reshape(nf, -1)
    diag = np.zeros(dim)
    for f in F:
        tot = np.zeros(dim, dtype=np.int64)
        for e, sg in f:
            if e in ax:
                tot += sg * grids[ax[e]]
        diag += np.cos(2 * math.pi * (tot % 3) / 3)
    diag *= -2 * K
    return dict(V=V, E=E, F=F, free=free, ax=ax, moves=moves, nf=nf, dim=dim, diag=diag, Z=centre_ops(Lx, Ly, E, ax, moves, free))


def roll(X, m, sgn=1):
    axes = tuple(m)
    return np.roll(X, tuple(sgn * m[a] for a in axes), axis=axes) if axes else X


def sector_levels(B, h, q, k=2):
    nf, dim, diag = B["nf"], B["dim"], B["diag"]; w3 = np.exp(2j * math.pi / 3)
    Z1, Z2 = B["Z"]
    def proj(x):
        X = x.reshape([3] * nf); acc = np.zeros_like(X)
        for n1 in range(3):
            Y = X
            for _ in range(n1):
                Y = roll(Y, Z1)
            for n2 in range(3):
                acc += w3 ** (-(q[0] * n1 + q[1] * n2)) * Y
                Y = roll(Y, Z2)
        return acc.reshape(-1) / 9
    def mvp(x):
        x = proj(x); X = x.reshape([3] * nf); acc = np.zeros_like(X)
        for m in B["moves"]:
            acc += roll(X, m) + roll(X, m, -1)
        return diag * x - h * acc.reshape(-1)
    rng = np.random.default_rng(1)
    v0 = proj(rng.standard_normal(dim) + 1j * rng.standard_normal(dim))
    w = eigsh(LinearOperator((dim, dim), matvec=mvp, dtype=complex), k=k, which="SA", v0=v0, tol=1e-12, ncv=24, maxiter=50000,
              return_eigenvectors=False)
    return np.sort(w.real)


SECTORS = [(0, 0), (1, 0), (0, 1), (1, 1), (1, 2)]          # (2,0),(0,2),(2,2),(2,1) are charge conjugates (degenerate)


out = {}
for (Lx, Ly) in ((2, 2), (2, 3)):
    B = build(Lx, Ly); rows = []
    for h in ((0.1, 0.15, 0.2, 0.3, 0.45, 0.7) if (Lx, Ly) == (2, 2) else (0.1,)):   # 2x3: ~65 min per point
        t0 = time.time(); lv = {str(q): sector_levels(B, h, q).tolist() for q in SECTORS}
        E0s = {qq: v[0] for qq, v in lv.items()}; e0 = min(E0s.values())
        rel = {qq: v - e0 for qq, v in E0s.items()}
        spread = max(rel.values()); gap = min(min(v[1] for v in lv.values()), min(v[0] for v in lv.values() if v[0] - e0 > 1.0) if any(v[0] - e0 > 1.0 for v in lv.values()) else 1e9) - e0
        rows.append(dict(h=h, sector_levels=lv, sector_E0_minus_min=rel, spread9=spread, gap_to_first_excitation=gap))
        print(f"{Lx}x{Ly} h/K={h:4.2f}: sector E0 - min {dict((k_, float('%.4g' % v)) for k_, v in rel.items())}; first excitation {gap:.4f}  ({time.time()-t0:.0f}s)", flush=True)
    for a, b in zip(rows, rows[1:]):
        a["spread_exponent_to_next"] = {qq: (math.log(b["sector_E0_minus_min"][qq] / a["sector_E0_minus_min"][qq]) / math.log(b["h"] / a["h"])
                                         if a["sector_E0_minus_min"][qq] > 1e-12 and b["sector_E0_minus_min"][qq] > 1e-12 else None) for qq in a["sector_E0_minus_min"]}
    out[f"{Lx}x{Ly}"] = dict(info=dict(V=B["V"], E=len(B["E"]), free=B["nf"], centre_ops=[len(z) for z in B["Z"]]), rows=rows)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12771_gauss.json"), "w"), indent=1)
