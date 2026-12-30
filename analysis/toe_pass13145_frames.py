"""Pass 13145a,b: directions from space itself, and an electron that respects uneven neighbourhoods.  Input: pairs of a world, nothing else.
1) every text draws a map of the texts within two steps from the step counts between them (three largest axes of classical scaling);
2) two partners compare their maps on the texts both know: best rotation = how directions are carried from one to the other;
3) mirror images are made consistent; each rotation is lifted to a spin rotation, signs fixed by the trios;
4) electron: M = D + i W, |E| = singular values.  D = sum -(i/2) s.a U with a VECTOR a per pair (start w e), corrected as little as possible such that
   at every text  sum a = 0 and sum a e^T = 2 V 1  (constant and linear waves are treated exactly);  W = Wilson term.
5) radius from the sound waves of the same maps, so E R has no free number: sphere 1.5 (4 states), 2.5 (12).
(sum over partners of w e e = 2, so the second difference is sum w (f_j - f_i))
usage: frames.py PAIRFILE|A15 LABEL RADIUS plain|balanced"""
import json
import sys

import numpy as np
from scipy.sparse import coo_matrix, csr_matrix, diags
from scipy.sparse.linalg import LinearOperator, cg, eigsh, splu

s = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def load(p):
    if p == "A15":
        from itertools import combinations

        from toe_pass13140_cell import torus

        T, X, A = torus("A15", 6)
        e = np.array(sorted({tuple(sorted(c)) for t in T for c in combinations(map(int, t), 2)}))
    else:
        e = np.array([list(map(int, x.split())) for x in open(p).read().strip().split("\n")[1:]])[:, :2]
    _, e = np.unique(e, return_inverse=True)
    e = np.sort(e.reshape(-1, 2), 1)
    return e, e.max() + 1


def maps(e, n, rad):
    A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n))
    A = (A + A.T).tocsr()
    nb = [A.indices[A.indptr[i] : A.indptr[i + 1]] for i in range(n)]
    dist = []
    for i in range(n):
        d, f = {i: 0}, [i]
        for k in range(1, 2 * rad + 1):
            g = []
            for a in f:
                for b in nb[a]:
                    if b not in d:
                        d[b] = k
                        g.append(b)
            f = g
        dist.append(d)
    out, fit = [], []
    for i in range(n):
        ball = np.array([a for a, k in dist[i].items() if k <= rad])
        D = np.array([[dist[a][b] for b in ball] for a in ball], float) ** 2
        J = np.eye(len(ball)) - 1 / len(ball)
        w, v = np.linalg.eigh(-J @ D @ J / 2)
        x = v[:, -3:] * np.sqrt(w[-3:])
        fit.append(w[-3:].sum() / np.abs(w).sum())
        out.append((ball, x - x[0]))
    return out, nb, float(np.mean(fit))


def carry(e, mp):
    """R[p]: vector in frame j -> frame i, for pair p = (i, j); also position of j seen by i and back"""
    R, vi, vj, err, S = [], [], [], [], []
    ix = [{b: k for k, b in enumerate(m[0])} for m in mp]
    for i, j in e:
        c = [b for b in mp[i][0] if b in ix[j]]
        x, y = mp[i][1][[ix[i][b] for b in c]], mp[j][1][[ix[j][b] for b in c]]
        x0, y0 = x - x.mean(0), y - y.mean(0)
        u, z, v = np.linalg.svd(x0.T @ y0)
        R.append(u @ v)
        S.append(x0.T @ y0)
        err.append(np.sqrt(((x0 - y0 @ (u @ v).T) ** 2).sum() / (x0**2).sum()))
        vi.append(mp[i][1][ix[i][j]])
        vj.append(mp[j][1][ix[j][i]])
    return np.array(R), np.array(vi), np.array(vj), float(np.mean(err)), np.array(S)


def spanning(e, n):
    adj = [[] for _ in range(n)]
    for p, (i, j) in enumerate(e):
        adj[i].append((j, p))
        adj[j].append((i, p))
    seen, order = {0}, []
    q = [0]
    for a in q:
        for b, p in adj[a]:
            if b not in seen:
                seen.add(b)
                q.append(b)
                order.append((a, b, p))
    return order, adj


def spin(R):
    """rotation -> SU(2), sign free"""
    from scipy.spatial.transform import Rotation

    q = Rotation.from_matrix(R).as_quat()
    return q[:, 3, None, None] * np.eye(2) - 1j * np.einsum("pc,cxy->pxy", q[:, :3], s)


def world(path, rad=2):
    e, n = load(path)
    mp, nb, fit = maps(e, n, rad)
    R, vi, vj, err, S = carry(e, mp)
    order, adj = spanning(e, n)
    dt = np.sign(np.linalg.det(R))
    Z = coo_matrix((dt, (e[:, 0], e[:, 1])), shape=(n, n))
    Z = (Z + Z.T).tocsr()
    m = np.sign(eigsh(Z, 1, which="LA")[1][:, 0])  # best common choice of handedness for all maps
    bad = int((dt * m[e[:, 0]] * m[e[:, 1]] < 0).sum())
    F = np.stack([np.ones(n), np.ones(n), m], 1)
    S = S * F[e[:, 0]][:, :, None] * F[e[:, 1]][:, None, :]
    u, _, v = np.linalg.svd(S)
    u[:, :, 2] *= np.linalg.det(u @ v)[:, None]
    R = u @ v  # best rotation without mirror
    vi, vj = vi * F[e[:, 0]], vj * F[e[:, 1]]
    U = spin(R)
    pid = {(int(a), int(b)): p for p, (a, b) in enumerate(e)}
    P = lambda a, b: (U[pid[a, b]], pid[a, b]) if a < b else (U[pid[b, a]].conj().T, pid[b, a])
    ns = [set(map(int, x)) for x in nb]
    tri = [(a, b, c) for a, b in e.tolist() for c in ns[a] & ns[b] if c > b]
    hol = np.array([np.trace(P(a, b)[0] @ P(b, c)[0] @ P(c, a)[0]).real / 2 for a, b, c in tri])
    par = np.where(hol < 0, 1, 0)
    te = np.array([[P(a, b)[1], P(b, c)[1], P(c, a)[1]] for a, b, c in tri])
    sg = -np.ones(len(e), int)
    for *_, p in order:
        sg[p] = 0
    of = [[] for _ in e]
    for t, x in enumerate(te):
        for p in x:
            of[p].append(t)
    st = [t for t in range(len(te))]
    free = 0
    while st or (sg < 0).any():
        if not st:  # a closed way around the world: free choice
            p = int(np.argmax(sg < 0))
            sg[p] = 0
            free += 1
            st = list(of[p])
            continue
        t = st.pop()
        u = [p for p in te[t] if sg[p] < 0]
        if len(u) == 1:
            sg[u[0]] = (par[t] + sum(sg[p] for p in te[t] if p != u[0])) % 2
            st += of[u[0]]
    clash = int((((sg[te].sum(1) + par) % 2) == 1).sum())
    U = U * (1 - 2 * np.clip(sg, 0, 1))[:, None, None]
    ang = 2 * np.arccos(np.clip(abs(hol), 0, 1))
    return dict(e=e, n=n, R=R, U=U, vi=vi, vj=vj, info=dict(texts=int(n), three_axes_share=fit, map_mismatch=err, mirror_clash=bad, sign_choices=free, sign_clash=clash, trios=len(te), turn_per_trio=float(ang.mean())))


def electron(w, balanced, k=16):
    e, n, R, U = w["e"], w["n"], w["R"], w["U"]
    i, j = e.T
    # one direction per pair, seen by i: mean of j seen by i and minus i seen by j carried over
    d = (w["vi"] - np.einsum("pab,pb->pa", R, w["vj"])) / 2
    dj = -np.einsum("pba,pb->pa", R, d)
    t2 = (d**2).sum(1)
    c = 6 * n / (2 * t2.sum())
    a = c * d
    V = (np.bincount(i, c * t2, n) + np.bincount(j, c * t2, n)) / 6
    if not balanced:
        V = np.ones(n)
    N = len(e)
    # conditions at i: sum a = 0, sum a_x e_y = 2 V delta;  at j the vector is -R^T a
    I, J, X = [], [], []
    for x in range(3):
        for z in range(4):
            gi = np.ones(N) if z == 3 else d[:, z]
            gj = np.ones(N) if z == 3 else dj[:, z]
            I.append(12 * i + 4 * x + z), J.append(3 * np.arange(N) + x), X.append(gi)
            for y in range(3):
                I.append(12 * j + 4 * x + z), J.append(3 * np.arange(N) + y), X.append(-R[:, y, x] * gj)
    C = csr_matrix((np.concatenate(X), (np.concatenate(I), np.concatenate(J))), shape=(12 * n, 3 * N))
    goal = np.zeros((n, 3, 4))
    for x in range(3):
        goal[:, x, x] = 2 * V
    r = goal.ravel() - C @ a.ravel()
    before = float(np.sqrt((r**2).mean()))
    if balanced:
        G = C @ C.T
        lam, inf = cg(G + 1e-9 * diags(np.ones(12 * n)), r, rtol=1e-8, maxiter=6000)
        a = a + (C.T @ lam).reshape(-1, 3)
    after = float(np.sqrt(((goal.ravel() - C @ a.ravel()) ** 2).mean()))
    SU = np.einsum("pc,cxy,pyz->pxz", a, s, U)
    wil = c * np.sqrt(t2) / 2
    h = -0.5j * SU - 1j * wil[:, None, None] * U
    # hermitian parts: D_ji = D_ij^+, W_ji = W_ij^+ ; M = D + i W
    hj = (-0.5j * SU).conj().transpose(0, 2, 1) - 1j * wil[:, None, None] * U.conj().transpose(0, 2, 1)
    q = 1 / np.sqrt(V)
    h, hj = (x * (q[i] * q[j])[:, None, None] for x in (h, hj))
    I, J, X = [], [], []
    for x in range(2):
        for y in range(2):
            I += [2 * i + x, 2 * j + x]
            J += [2 * j + y, 2 * i + y]
            X += [h[:, x, y], hj[:, x, y]]
    M = coo_matrix((np.concatenate(X), (np.concatenate(I), np.concatenate(J))), shape=(2 * n, 2 * n)).tocsc()
    M = (M + diags(np.repeat(1j * (np.bincount(i, wil, n) + np.bincount(j, wil, n)) / V, 2))).tocsc()
    lu = splu(M, permc_spec="MMD_AT_PLUS_A", options=dict(SymmetricMode=True, DiagPivotThresh=0.01))
    op = LinearOperator(M.shape, lambda x: lu.solve(lu.solve(x.astype(complex), "H")), dtype=complex)
    val = np.sort(1 / np.sqrt(abs(eigsh(op, k, which="LM", return_eigenvectors=False))))
    L = coo_matrix((np.r_[np.full(N, c)], (i, j)), shape=(n, n))
    L = L + L.T
    L = diags(np.asarray(L.sum(1)).ravel()) - L
    Q = diags(q)
    snd = np.sort(eigsh((Q @ L @ Q).tocsc(), 6, sigma=-1e-4, return_eigenvectors=False))
    lam = snd[1:5].mean()
    rad = float(np.sqrt(3 / lam))
    return dict(balance_before=before, balance_after=after, radius=rad, energies=val.tolist(), times_radius=(val * rad).tolist(), sound=snd.tolist())


if __name__ == "__main__":
    w = world(sys.argv[1], int(sys.argv[3]))
    print(sys.argv[2], w["info"], flush=True)
    out = dict(label=sys.argv[2], **w["info"])
    for b in sys.argv[4:]:
        out[b] = electron(w, b == "balanced")
        print("  ", b, {x: np.round(y, 4).tolist() for x, y in out[b].items() if x != "energies"}, flush=True)
    json.dump(out, open(f"../data/toe_pass13145_frames_{sys.argv[2]}.json", "w"), indent=1)
