"""Pass 13176 E: moving theory with the REAL colour-type law.  4-d grid, links U in SU(3), three families of matter f_k(x) = unit vectors in C^3.
 odds exp( b/3 sum_loops Re tr U_loop + K sum_k sum_links Re f_k(x)^+ U f_k(x+m) ).  Families may be mixed by any U(3) turn at no cost.
 No force sees  O_kl = f_k^+ f_l.  Order R = |mean over grid of (O - 1)| / sqrt(6)   (1: all equal).  Kept: R falls like 1/sqrt(places).   usage: su3.py b K L sweeps seed start(cold|hot|cool)"""
import json, sys
import numpy as np, numba as nb
@nb.njit(cache=True)
def rndsu3(e):
    a = np.zeros((3, 3), np.complex128)
    for i in range(3):
        for j in range(3): a[i, j] = e * (np.random.normal() + 1j * np.random.normal()) + (1. if i == j else 0.)
    for i in range(3):
        for j in range(i):
            z = 0j
            for k in range(3): z += np.conj(a[j, k]) * a[i, k]
            for k in range(3): a[i, k] -= z * a[j, k]
        n = 0.
        for k in range(3): n += abs(a[i, k]) ** 2
        for k in range(3): a[i, k] /= np.sqrt(n)
    dt = a[0, 0] * (a[1, 1] * a[2, 2] - a[1, 2] * a[2, 1]) - a[0, 1] * (a[1, 0] * a[2, 2] - a[1, 2] * a[2, 0]) + a[0, 2] * (a[1, 0] * a[2, 1] - a[1, 1] * a[2, 0])
    for k in range(3): a[2, k] *= np.conj(dt)
    return a
@nb.njit(cache=True)
def mul(a, b):
    c = np.zeros((3, 3), np.complex128)
    for i in range(3):
        for j in range(3): c[i, j] = a[i, 0] * b[0, j] + a[i, 1] * b[1, j] + a[i, 2] * b[2, j]
    return c
@nb.njit(cache=True)
def dag(a): return np.conj(a.T).copy()
@nb.njit(cache=True)
def go(U, f, nbr, b, Ks, seed, out):
    np.random.seed(seed); n = f.shape[0]; eu = .25; ef = .6
    for s in range(len(Ks)):
        K = Ks[s]; acc = 0; af = 0
        for x in range(n):
            for m in range(4):
                W = np.zeros((3, 3), np.complex128); xm = nbr[x, m, 1]
                for a in range(4):
                    if a == m: continue
                    W += b / 3 * mul(mul(U[xm, a], dag(U[nbr[x, a, 1], m])), dag(U[x, a])); y = nbr[x, a, 0]; W += b / 3 * mul(mul(dag(U[nbr[y, m, 1], a]), dag(U[y, m])), U[y, a])
                for k in range(3):
                    for i in range(3):
                        for j in range(3): W[j, i] += K * f[xm, k, j] * np.conj(f[x, k, i])
                o = mul(U[x, m], W); e0 = (o[0, 0] + o[1, 1] + o[2, 2]).real
                for h in range(4):
                    V = mul(rndsu3(eu), U[x, m]) if h % 2 == 0 else mul(dag(rndsu3(eu)), U[x, m]); o = mul(V, W); e = (o[0, 0] + o[1, 1] + o[2, 2]).real
                    if np.log(np.random.random()) < e - e0: U[x, m] = V; e0 = e; acc += 1
        for h in range(3):
            for x in range(n):
                for k in range(3):
                    w = np.zeros(3, np.complex128)
                    for m in range(4):
                        y = nbr[x, m, 1]; z = nbr[x, m, 0]
                        for i in range(3):
                            for j in range(3): w[i] += K * (U[x, m, i, j] * f[y, k, j] + np.conj(U[z, m, j, i]) * f[z, k, j])
                    if h < 2:                                   # exact mirror move (keeps the energy, moves far)
                        nw = 0.; d = 0j
                        for i in range(3): nw += abs(w[i]) ** 2; d += np.conj(w[i]) * f[x, k, i]
                        if nw > 1e-20:
                            for i in range(3): f[x, k, i] = 2 * d.real / nw * w[i] - f[x, k, i]
                    else:
                        g = np.zeros(3, np.complex128); nn = 0.; de = 0.
                        for i in range(3): g[i] = f[x, k, i] + ef * (np.random.normal() + 1j * np.random.normal()); nn += abs(g[i]) ** 2
                        for i in range(3): g[i] /= np.sqrt(nn); de += (np.conj(w[i]) * (g[i] - f[x, k, i])).real
                        if np.log(np.random.random()) < de: af += 1; f[x, k] = g
        if s < len(Ks) // 4:
            r = acc / (16. * n); eu = min(1.5, max(.02, eu * (1 + .5 * (r - .45)))); ef = min(5., max(.05, ef * (1 + .5 * (af / (3. * n) - .45))))
        O = np.zeros((3, 3), np.complex128); hop = 0.; pl = 0.
        for x in range(n):
            for k in range(3):
                for l in range(3): O[k, l] += np.conj(f[x, k, 0]) * f[x, l, 0] + np.conj(f[x, k, 1]) * f[x, l, 1] + np.conj(f[x, k, 2]) * f[x, l, 2]
        q = 0.
        for k in range(3):
            for l in range(3):
                if k != l: q += abs(O[k, l] / n) ** 2
        for x in range(0, n, 3):
            for a in range(4):
                for c in range(a + 1, 4): o = mul(mul(U[x, a], U[nbr[x, a, 1], c]), mul(dag(U[nbr[x, c, 1], a]), dag(U[x, c]))); pl += (o[0, 0] + o[1, 1] + o[2, 2]).real / 3
        lam = np.linalg.eigvalsh(O / n); out[s] = np.array([np.sqrt(q / 6), pl / 6 / len(np.arange(0, n, 3)), lam[2], lam[1], lam[0]])
if __name__ == "__main__":
    b, K, L, S, seed, start = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; n = L ** 4; r = np.random.default_rng(seed)
    X = np.array(np.unravel_index(np.arange(n), (L,) * 4)).T; nbr = np.zeros((n, 4, 2), np.int64)
    for m in range(4):
        for i, s in enumerate((-1, 1)): Y = X.copy(); Y[:, m] = (Y[:, m] + s) % L; nbr[:, m, i] = np.ravel_multi_index(Y.T, (L,) * 4)
    U = np.zeros((n, 4, 3, 3), complex); U[:] = np.eye(3); f = np.zeros((n, 3, 3), complex); f[:, :, 0] = 1
    if start != "cold": f = r.normal(size=f.shape) + 1j * r.normal(size=f.shape); f /= np.linalg.norm(f, axis=2)[:, :, None]
    Ks = np.full(S, K)
    if start == "cool": Ks[:S // 2] = np.linspace(.3 * K, K, S // 2)
    out = np.zeros((S, 5)); go(U, f, nbr, b, Ks, seed, out); a = out[S * 2 // 3:].mean(0); d = dict(b=b, K=K, L=L, sweeps=S, seed=seed, start=start, order=a[0], loops=a[1], sizes=a[2:].tolist(), half=float(out[S // 3:S * 2 // 3, 0].mean())); json.dump(d, open(f"../data/toe_pass13176_su3_{b:g}_{K:g}_{L}_{seed}_{start}.json", "w")); print(b, K, L, start, np.round(a, 3), "earlier", round(d["half"], 3), flush=True)
