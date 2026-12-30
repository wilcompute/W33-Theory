"""Pass 13151c: curved blocks of space-time.  World: Einstein's empty world with an even push only (de Sitter, 1917), size cosh t; every block is a piece of
that same world.  Unknowns: the numbers g_ij = <X_i, X_j> of all pairs (cos of length across, cosh of clock time along).  Second variation of the action of
one block = - sum dA dTheta; the roots cancel but one:  sqrt|det G| x (ratio of polynomials).  Layers: the same list of N texts at times t_k, each family times
one tick = four blocks.  Struts and slanted pairs of one tick are eliminated; what is left links neighbouring layers.
Checks: pushes in space and time cost nothing (4 per text), number of waves, growth of every wave from first to last layer.
usage: curved.py N SEED TICK LAYERS START"""
import json
import sys
from itertools import combinations

import numpy as np
from toe_pass13151_rule import sphere

P4 = np.array(list(combinations(range(5), 2)))
IX = {tuple(p): k for k, p in enumerate(P4.tolist())}
TRI = list(combinations(range(5), 3))
ETA = np.array([-1.0, 1, 1, 1, 1])


def dang(G, dG, i, j):
    """numerator of d(angle) opposite to the side pair i, j: dC_ij - C_ij/2 (dC_ii/C_ii + dC_jj/C_jj)"""
    C = np.linalg.inv(G)
    dC = -np.einsum("bpq,kqr,brs->bkps", C, dG, C)
    return dC[:, :, i, j] - (C[:, i, j] / 2)[:, None] * (dC[:, :, i, i] / C[:, i, i][:, None] + dC[:, :, j, j] / C[:, j, j][:, None])


def second(G):
    """G: blocks x 5 x 5.  returns blocks x 10 x 10"""
    E = np.zeros((10, 5, 5))
    for k, (a, b) in enumerate(P4):
        E[k, a, b] = E[k, b, a] = 1
    H = 0
    for t in TRI:
        i, j = [v for v in range(5) if v not in t]
        th = dang(G, E, i, j)
        g, e = G[:, t][:, :, t], E[:, t][:, :, t]
        ar = sum(dang(g, e, p, q) for p, q in ((0, 1), (0, 2), (1, 2)))
        H = H - ar[:, :, None] * th[:, None, :]
    return H * np.sqrt(abs(np.linalg.det(G)))[:, None, None]


if __name__ == "__main__":
    N, seed, tick, K = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    Y, T = sphere(N, seed)
    T = np.sort(T, 1)
    E = np.unique(np.concatenate([T[:, list(p)] for p in combinations(range(4), 2)]), axis=0)
    m = len(E)
    key = {tuple(e): k for k, e in enumerate(E.tolist())}
    t0 = float(sys.argv[5])  # not 0: at the narrowest moment a push in time changes no length
    X = lambda t: np.c_[np.full(N, np.sinh(t0 + t)), np.cosh(t0 + t) * Y]
    V, ids = [], []
    for t in T.tolist():
        for c in range(4):
            v = [(t[i], 0) for i in range(c + 1)] + [(t[i], 1) for i in range(c, 4)]
            V.append([p + N * s for p, s in v])
            r = []
            for a, b in P4:
                (p, s), (q, u) = v[a], v[b]
                r.append(2 * m + p if p == q else (key[p, q] + (0 if (s, u) == (0, 0) else m if s == 1 else 2 * m + N)))
            ids.append(r)
    V, ids = np.array(V), np.array(ids)
    ns = m + N
    slabs, out = [], dict(texts=N, pairs=m, seed=seed, tick=tick, layers=K)
    worst, lor = 0, True
    for k in range(K - 1):
        Z = np.r_[X(k * tick), X((k + 1) * tick)]
        G = np.einsum("bic,c,bjc->bij", Z[V], ETA, Z[V])
        lor &= bool((np.linalg.det(G) < 0).all())
        h = second(G)
        H = np.zeros((2 * m + ns, 2 * m + ns))
        np.add.at(H, (ids[:, :, None].repeat(10, 2), ids[:, None].repeat(10, 1)), h)
        out["asymmetry"] = float(abs(H - H.T).max() / abs(H).max())
        # pushes of all texts: d g = <dX_i, X_j> + <X_i, dX_j>, kept on the world: four directions per text
        ends = np.zeros((2 * m + ns, 2), int)
        ends[ids.ravel()] = np.sort(np.stack([V[:, P4[:, 0]], V[:, P4[:, 1]]], 2).reshape(-1, 2), 1)
        B = np.zeros((2 * N, 4, 5))
        for z in range(2 * N):
            n = Z[z] * ETA
            B[z] = np.linalg.svd(n[None])[2][1:]
        D = np.zeros((2 * m + ns, 8 * N))
        a, b = ends.T
        for d in range(4):
            D[range(len(D)), 4 * a + d] += (B[a, d] * ETA * Z[b]).sum(1)
            D[range(len(D)), 4 * b + d] += (B[b, d] * ETA * Z[a]).sum(1)
        # a push of texts of both layers changes nothing inside the slab except at its two faces (momenta): test the inner equations
        worst = max(worst, abs((H @ D)[2 * m :]).max() / abs(H).max())
        s = slice(2 * m, None)
        Q = H[: 2 * m, : 2 * m] - H[: 2 * m, s] @ np.linalg.pinv((H[s, s] + H[s, s].T) / 2, rcond=1e-11, hermitian=True) @ H[s, : 2 * m]
        slabs.append((Q, D[:m, : 4 * N], D[m : 2 * m, 4 * N :], Z))
    out["blocks_are_spacetime"], out["push_error_inner"] = lor, float(worst)
    # push error at a middle layer: sum of both slabs
    e = 0
    for k in range(1, K - 1):
        A = slabs[k - 1][0][m:, m:] + slabs[k][0][:m, :m]
        L, R = slabs[k - 1][0][m:, :m], slabs[k][0][:m, m:]
        D = slabs[k][1]
        e = max(e, abs(A @ D).max() / abs(A).max(), abs(L.T @ D).max() / abs(L).max(), abs(R.T @ D).max() / abs(R).max())
    out["push_error_layers"] = float(e)
    sv = np.linalg.svd(slabs[0][0][:m, m:], compute_uv=False)
    rank = int((sv > 1e-9 * sv[0]).sum())
    out["waves"], out["two_per_text"], out["gap_in_rank"] = rank, m - 4 * N + 10, [float(sv[rank - 1] / sv[0]), float(sv[rank] / sv[0]) if rank < m else 0.0]
    # physical part of a layer: dl/l modulo pushes
    phys = []
    for k in range(K):
        Z = X(k * tick)
        c = (Z[E[:, 0]] * ETA * Z[E[:, 1]]).sum(1)
        l = np.arccos(c.astype(complex)).real
        W = -np.sin(l) * l  # dg = W dl/l
        D = (slabs[k][1] if k < K - 1 else slabs[k - 1][2]) / W[:, None]
        u, q, _ = np.linalg.svd(D, full_matrices=True)
        phys.append((u[:, int((q > 1e-10 * q[0]).sum()) :], W))
    out["physical_per_layer"] = phys[0][0].shape[1]
    # evolution: state = (x_k, p_k), p_k = momentum handed on by the slab before
    amp = []
    exact = None
    if t0 < 0:  # start = -tick/2: the first two layers are mirror images; waves let go at rest at the narrowest moment
        from scipy.integrate import solve_ivp

        Q, F, W = slabs[0][0], *phys[1]
        x = W[:, None] * F
        p = (Q[m:, :m] + Q[m:, m:]) @ x
        D = slabs[1][1]
        c = np.linalg.svd(D.T @ p)
        free = c[2][int((c[1] > 1e-8 * c[1][0]).sum()) :].T
        out["free_at_rest"] = free.shape[1]
        x, p = x @ free, p @ free
        F0 = F @ free
        exact = []
        for n in (3, 4, 5):  # pitches n^2 - 1 on the round world of size cosh t
            z = solve_ivp(lambda t, y: [y[1], -3 * np.tanh(t) * y[1] - (n * n - 1) / np.cosh(t) ** 2 * y[0]], (0, t0 + K * tick), [1, 0], rtol=1e-10, atol=1e-12, dense_output=True)
            assert z.success
            exact.append(z.sol)
        rows = []
        for k in range(1, K - 1):
            Q = slabs[k][0]
            y = np.linalg.pinv(Q[:m, m:], rcond=1e-9) @ (-p - Q[:m, :m] @ x)
            p = Q[m:, :m] @ x + Q[m:, m:] @ y
            x = y
            F, W = phys[k + 1]
            f = F.T @ (x / W[:, None])
            sa = np.linalg.svd(f, compute_uv=False)
            t = t0 + (k + 1) * tick
            # waves sorted by pitch: fixed combinations found at the first step
            if k == 1:
                v = np.linalg.svd(f)[2][::-1] if False else np.linalg.svd(f)[2]
            g = v @ (F0.T @ F @ f) @ v.T
            u = np.diag(g)
            rows.append([t, float(sa[0]), *[[float(u[q].mean()), float(u[q].std()), float(z(t)[0])] for q, z in zip((slice(0, 10), slice(10, 34), slice(34, 76)), exact)]])
        out["rings"] = rows
    else:
        F, W = phys[0]
        x = np.concatenate([W[:, None] * F, np.zeros((m, rank))], 1)
        p = np.concatenate([np.zeros((m, rank)), F / W[:, None]], 1)
        first = None
        for k in range(K - 1):
            Q = slabs[k][0]
            r = -p - Q[:m, :m] @ x
            y = np.linalg.pinv(Q[:m, m:], rcond=1e-9) @ r
            miss = abs(Q[:m, m:] @ y - r).max() / abs(r).max()  # first step only: starts not allowed by the law are dropped
            p = Q[m:, :m] @ x + Q[m:, m:] @ y
            x = y
            F, W = phys[k + 1]
            f = F.T @ (x / W[:, None])
            sa, sb = (np.linalg.svd(f[:, q], compute_uv=False) for q in (slice(0, rank), slice(rank, None)))
            first = first or float(sb[0])
            amp.append([float((k + 1) * tick), float(sa[0]), float(np.median(sa)), float(sb[0] / first), float(miss)])
    out["growth"] = amp
    print(json.dumps({a: (b if a != "growth" else [[float("%.3g" % q) for q in r] for r in b[:: max(1, len(b) // 6)]]) for a, b in out.items() if a != "rings"}), flush=True)
    for r in out.get("rings", [])[:: max(1, K // 9)]:
        print([np.round(q, 3).tolist() for q in r])
    json.dump(out, open(f"../data/toe_pass13151_curved_{N}_{seed}_{tick}_{K}_{t0}.json", "w"), indent=1)
