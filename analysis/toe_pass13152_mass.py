"""Pass 13152c: matter inside a world of curved blocks (120 texts, the tidy round list, time cut into ticks, real time).
S' = sum A gap + 3 V - mu sum (clock time of every text);  dS'/dg = sum gap dA/dg - mu dl/dg.  Angles, areas, roots are followed from imaginary to real time step by step,
so all signs are fixed.  Background: exact solution of the block equations for given end sizes.  Then small changes: how many motions, how do they grow?
usage: mass.py SHARE TICK LAYERS START      SHARE = matter / (matter + push) at the start"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root
from toe_pass13151_curved import P4, TRI
from toe_pass13151_rule import sphere

E10 = np.zeros((10, 5, 5))
for k_, (a_, b_) in enumerate(P4):
    E10[k_, a_, b_] = E10[k_, b_, a_] = 1
OPPO = [[v for v in range(5) if v not in t] for t in TRI]
near = lambda z, w: np.where(abs(z - w) <= abs(z + w), z, -z)


def ang(G, i, j, old=None):
    """angle opposite to the pair i, j of a simplex with table G; old = (root, angle) to stay on the branch.  returns angle, d angle / d G (contracted later), root"""
    C = np.linalg.inv(G)
    r = np.sqrt((C[..., i, i] * C[..., j, j]).astype(complex))
    r = r if old is None else near(r, old[0])
    c = -C[..., i, j] / r
    th = np.arccos(c.astype(complex))
    if old is not None:
        o = old[1]
        cand = np.stack([s * th + 2 * np.pi * q for s in (1, -1) for q in (-1, 0, 1)])
        th = np.take_along_axis(cand, abs(cand - o).argmin(0)[None], 0)[0]
    return th, C, r


def dan(C, r, th, i, j, e):
    dC = -np.einsum("...pq,kqr,...rs->...kps", C, e, C)
    dc = -(dC[..., i, j] - (C[..., i, j] / 2)[..., None] * (dC[..., i, i] / C[..., i, i][..., None] + dC[..., j, j] / C[..., j, j][..., None])) / r[..., None]
    return -dc / np.sin(th)[..., None]


def tables(t1, t2, psi, f):
    """four blocks of a prism; f: position on the way from imaginary (0) to real time (1)"""
    q = (0.3 + 0.7 * f) * np.exp(0.5j * np.pi * f) if f < 1 else 1j
    a, b = np.asarray(t1) * q, np.asarray(t2) * q
    G = np.ones(np.shape(a) + (4, 5, 5), complex)
    S, C = [np.sin(a), np.sin(b)], [np.cos(a), np.cos(b)]
    for c in range(4):
        v = [(i, 0) for i in range(c + 1)] + [(i, 1) for i in range(c, 4)]
        for x in range(5):
            for y in range(5):
                (i, s), (j, u) = v[x], v[y]
                if x != y:
                    G[..., c, x, y] = S[s] * S[u] + C[s] * C[u] * (1 if i == j else np.cos(psi))
    return G


def follow(t1, t2, psi, steps=24):
    A, B = [None] * 10, [[None] * 3 for _ in range(10)]
    for f in np.linspace(0, 1, steps):
        G = tables(t1, t2, psi, f)
        for h, t in enumerate(TRI):
            th, C, r = ang(G, *OPPO[h], None if A[h] is None else (A[h][2], A[h][0]))
            A[h] = (th, C, r)
            g = G[..., t, :][..., :, t]
            for z, (p, q) in enumerate(((0, 1), (0, 2), (1, 2))):
                o = B[h][z]
                x = ang(g, p, q, None if o is None else (o[2], o[0]))
                B[h][z] = (x[0], x[1], x[2])
    return G, A, B


def darea(G, h, B):
    """dA/dG of triangle h, on the branch B"""
    t = TRI[h]
    g, e = G[..., t, :][..., :, t], E10[:, t][:, :, t]
    d = 0
    for z, (p, q) in enumerate(((0, 1), (0, 2), (1, 2))):
        th, C, r = ang(g, p, q, (B[h][z][2], B[h][z][0]))
        d = d + dan(C, r, th, p, q, e)
    return d


def block_data(t1, t2, psi):
    G, A, B = follow(t1, t2, psi)
    th = np.stack([a[0] for a in A], -1)
    dth = np.stack([dan(a[1], a[2], a[0], *OPPO[h], E10) for h, a in enumerate(A)], -2)
    dA = np.stack([darea(G, h, B) for h in range(10)], -2)
    return G, th, dth, dA, B


def second_area(G, B, h=3e-5):  # must stay far below cosh(tick) - 1
    out = []
    for k in range(10):
        f = [np.stack([darea(G + s * h * E10[k], z, B) for z in range(10)], -2) for s in (2, 1, -1, -2)]
        out.append((-f[0] + 8 * f[1] - 8 * f[2] + f[3]) / (12 * h))
    return np.stack(out, -1)  # hinge, first, second


class Mesh:
    def __init__(s):
        Y, T = sphere(120, 1)
        T = np.sort(T, 1)
        s.Y, s.T, s.N = Y, T, 120
        s.E = np.unique(np.concatenate([T[:, list(p)] for p in combinations(range(4), 2)]), axis=0)
        s.m = m = len(s.E)
        key = {tuple(e): k for k, e in enumerate(s.E.tolist())}
        N, s.ids, hin = s.N, [], []
        for t in T.tolist():
            for c in range(4):
                v = [(t[i], 0) for i in range(c + 1)] + [(t[i], 1) for i in range(c, 4)]
                r = []
                for a, b in P4:
                    (p, x), (q, u) = v[a], v[b]
                    r.append(2 * m + p if p == q else key[p, q] + (0 if (x, u) == (0, 0) else m if x == 1 else 2 * m + N))
                s.ids.append(r)
                hin.append([tuple(sorted(v[a][0] + N * v[a][1] for a in t3)) for t3 in TRI])
        s.ids = np.array(s.ids)
        hin = np.array(hin).reshape(-1, 3)
        s.H, z = np.unique(hin, axis=0, return_inverse=True)
        s.hid = z.reshape(-1, 10)
        s.face = np.where((s.H < N).all(1), 0, np.where((s.H >= N).all(1), 1, 2))  # below, above, inside
        # hinges below and above are the same list
        s.below, s.above = np.where(s.face == 0)[0], np.where(s.face == 1)[0]
        o = lambda q: np.lexsort((s.H[q] % N).T[::-1])
        s.below, s.above = s.below[o(s.below)], s.above[o(s.above)]
        assert (s.H[s.below] == s.H[s.above] - N).all()
        s.n = 2 * m + N + m


def shape(g1, g2, tau):
    """time of the lower layer and angular side, from the two pair numbers and the clock time"""
    r = (1 - g2) / (1 - g1)
    F = lambda t: np.cosh(t + tau) ** 2 - r * np.cosh(t) ** 2
    t1 = brentq(F, -tau / 2 * 0.999, 12)
    return t1, t1 + tau, np.arccos(1 - (1 - g1) / np.cosh(t1) ** 2)


def gradient(M, u, K, mu, full=False):
    """u = log sizes a_k (K layers) then clock times (K-1).  g_k = 1 - a_k^2 (1 - cos 36)"""
    c36 = 1 - np.cos(np.pi / 5)
    a, tau = np.exp(u[:K]), u[K:]
    g = 1 - a**2 * c36
    par = np.array([shape(g[k], g[k + 1], tau[k]) for k in range(K - 1)]).T
    psi = par[2][:, None, None]
    G, th, dth, dA, B = block_data(par[0], par[1], par[2][:, None] if False else par[2])
    return a, tau, g, par, G, th, dth, dA, B


def assemble(M, th, dA, k_slabs):
    """gap of every hinge in every slab, layers get both sides"""
    ns = len(M.H)
    typ = np.tile(np.arange(4), len(M.T))
    s = np.stack([np.bincount(M.hid.ravel(), th[k][typ].real.ravel(), ns) + 1j * np.bincount(M.hid.ravel(), th[k][typ].imag.ravel(), ns) for k in range(k_slabs)])
    gap = 2 * np.pi - s
    lay = np.zeros((k_slabs + 1, len(M.below)), complex) + 2 * np.pi
    for k in range(k_slabs):
        lay[k] -= s[k][M.below]
        lay[k + 1] -= s[k][M.above]
    for k in range(k_slabs):
        gap[k][M.below] = lay[k]
        gap[k][M.above] = lay[k + 1]
    return gap, typ


if __name__ == "__main__":
    share, tick, K, t0 = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    M = Mesh()
    N, m = M.N, M.m
    a0 = np.cosh(t0)
    # smooth start: (a'/a)^2 = 1 - 1/a^2 + rho/3, rho = N mu / (2 pi^2 a^3); share = (rho/3)/(rho/3 + 1)
    rho0 = 3 * share / (1 - share)
    mu = rho0 * 2 * np.pi**2 * a0**3 / N
    fr = lambda a: np.sqrt(a * a - 1 + rho0 / 3 * a0**3 / a)
    sol = solve_ivp(lambda t, a: fr(a), (0, tick * K), [a0], rtol=1e-11, atol=1e-13, dense_output=True)
    assert sol.success
    ts = tick * np.arange(K)
    u0 = np.r_[np.log(sol.sol(ts)[0]), np.full(K - 1, tick)]
    edge_class = lambda k: None

    def eqs(u):
        a, tau, g, par, G, th, dth, dA, B = gradient(M, u, K, mu)
        gap, typ = assemble(M, th, dA, K - 1)
        gr = np.zeros((K - 1, M.n), complex)
        for k in range(K - 1):
            # every triangle belongs to several blocks: its area is counted once
            w = gap[k][M.hid] / M.count[M.hid] * np.where(M.face[M.hid] == 1, 0 if k < K - 2 else 1, 1)
            v = np.einsum("bh,bhk->bk", w, dA[k][typ])
            np.add.at(gr[k], M.ids, v)
        # layer pairs: upper part of slab k only through areas of layer triangles (counted in slab k+1) and inside triangles
        lay = np.zeros((K, m), complex)
        for k in range(K - 1):
            lay[k] += gr[k][:m]
            lay[k + 1] += gr[k][m : 2 * m]
        ell = 1j * tau
        strut = gr[:, 2 * m : 2 * m + N] + mu / np.sin(ell)[:, None]  # - mu dl/dg = + mu / sin l
        return lay, strut, gr[:, 2 * m + N :]

    M.count = np.bincount(M.hid.ravel(), minlength=len(M.H)).astype(float)

    def small(u_in):
        u = u0.copy()
        u[1 : K - 1] = u_in[: K - 2]
        u[K:] = u_in[K - 2 :]
        lay, strut, _ = eqs(u)
        return np.r_[(lay[1 : K - 1].mean(1) * 1j).real, (strut.mean(1) * 1j).real]

    lay, strut, slant = eqs(u0)
    big = lambda q: float(abs(q).max())
    out = dict(share=share, tick=tick, layers=K, start=t0, mu=float(mu), smooth_error=[big(lay[1:-1]), big(strut), big(slant)])
    u = u0.copy()
    if share > 0:
        z = root(small, np.r_[u0[1 : K - 1], u0[K:]], tol=1e-13)
        u[1 : K - 1], u[K:] = z.x[: K - 2], z.x[K - 2 :]
    lay, strut, slant = eqs(u)
    out["block_error"] = [big(lay[1:-1]), big(strut), big(slant)]
    out["ticks"], out["sizes"] = u[K:].tolist(), np.exp(u[:K]).tolist()
    tt = np.r_[0, np.cumsum(u[K:])]
    out["size_vs_smooth"] = [float(q) for q in np.exp(u[:K]) / sol.sol(np.minimum(tt, tick * K))[0]]
    print(out, flush=True)
    # second variation of a slab: - sum dA dTheta + sum gap d2A + matter; all of it i x real
    a, tau, g, par, G, th, dth, dA, B = gradient(M, u, K, mu)
    d2 = second_area(G, B)
    gap, typ = assemble(M, th, dA, K - 1)
    slabs, im = [], 0
    for k in range(K - 1):
        w = gap[k][M.hid] / M.count[M.hid] * np.where(M.face[M.hid] == 1, 0 if k < K - 2 else 1, 1)
        h = np.einsum("bh,bhkl->bkl", w, d2[k][typ]) - np.einsum("chk,chl->ckl", dA[k], dth[k])[typ]
        S = np.zeros((M.n, M.n), complex)
        np.add.at(S, (M.ids[:, :, None].repeat(10, 2), M.ids[:, None].repeat(10, 1)), h)
        s = 2 * m + np.arange(N)
        S[s, s] += mu * np.cos(1j * tau[k]) / np.sin(1j * tau[k]) ** 3
        if 0 < k < K - 2:  # end layers have open faces
            im = max(im, abs(S.real).max() / abs(S).max(), abs(S - S.T).max() / abs(S).max())
        S = (S.imag + S.imag.T) / 2
        q = slice(2 * m, None)
        slabs.append(S[: 2 * m, : 2 * m] - S[: 2 * m, q] @ np.linalg.pinv(S[q, q], rcond=1e-11, hermitian=True) @ S[q, : 2 * m])
    out["not_real_or_not_symmetric"] = float(im)
    sv = np.linalg.svd(slabs[0][:m, m:], compute_uv=False)
    sv = sv / sv[0]
    cut = np.argsort(sv[1:] / np.maximum(sv[:-1], 1e-300))[:6] + 1
    out["steps_down"] = [[int(r), float(sv[r - 1]), float(sv[r])] for r in sorted(cut)]
    out["links_all"] = sv.tolist()
    # growth: the first two layers get the same strain, then the law moves it on; r = number of links kept
    W = [-np.sin(np.arccos(q)) * np.arccos(q) for q in g]
    out["growth"] = {}
    for r in (250, 600, m):
        x, y = W[0] * np.eye(m), W[1] * np.eye(m)
        p = slabs[0][m:, :m] @ x + slabs[0][m:, m:] @ y
        amp = []
        for k in range(1, K - 1):
            Q = slabs[k]
            uu, ss, vv = np.linalg.svd(Q[:m, m:])
            z = vv[:r].T @ ((uu[:, :r].T @ (-p - Q[:m, :m] @ y)) / ss[:r, None])
            p = Q[m:, :m] @ y + Q[m:, m:] @ z
            y = z
            f = np.linalg.svd(y / W[k + 1], compute_uv=False)
            amp.append([float(tt[k + 1]), float(f[0]), float(f[10]), float(f[100]), float(np.median(f)), int((f > 3).sum())])
        out["growth"][str(r)] = amp
    print({k: v for k, v in out.items() if k in ("not_real_or_not_symmetric", "steps_down")})
    for r, q in out["growth"].items():
        print(r, [[float("%.3g" % c) for c in b] for b in q[:: max(1, len(q) // 5)]])
    json.dump(out, open(f"../data/toe_pass13152_mass_{share}_{tick}_{K}_{t0}.json", "w"), indent=1)
