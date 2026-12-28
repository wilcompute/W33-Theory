"""Pass 13119c: evolution inside one unchanging state, with no schedule of gates.
World: ring of n cells, 4 levels each: 0 blank, types 1,2,3.  One law, the same at every link and at all times:
 H = sum_links sum_x g_x (|x,x><x,0| + h.c.) both ways + mu (|x,x+1><x,0| + h.c.)  [a copy that comes out as the next type]
     + eps * random Hermitian link term (one for each link, so the law has no symmetry).
g = (1, 1.6, 2.2): better types copy faster.  Control: g = (1,1,1).  Beginning: one founder of type 1, all else blank.
Static state: Psi = sum_i c_i |-E_i>|E_i> for a clock with levels -E_i: (H_C+H)Psi = 0 exactly; read at clock time t it gives exp(-iHt)|p>.
So copying, new types and their spread are read off one state that never changes."""
import json, numpy as np
from multiprocessing import Pool
from scipy.sparse import csr_matrix, identity, kron
from scipy.sparse.linalg import expm_multiply
d = 4


def law(n, g, mu, eps, seed):
    r = np.random.default_rng(seed); h = np.zeros((16, 16)); E = lambda a, b: a * d + b
    for x in (1, 2, 3):
        for y, c in ((x, g[x - 1]),) + (((x + 1, mu),) if x < 3 else ()):
            for i, j in ((E(x, y), E(x, 0)), (E(y, x), E(0, x))): h[i, j] += c; h[j, i] += c
    H = csr_matrix((d**n,) * 2, dtype=complex); D = d**n; idx = np.arange(D)
    for k in range(n):
        l = (k + 1) % n; z = r.normal(size=(16, 16)) + 1j * r.normal(size=(16, 16)); m = h + eps * (z + z.conj().T) / 2; a, b = d**(n - 1 - k), d**(n - 1 - l); A, B = idx // a % d, idx // b % d
        for q in range(16): H = H + csr_matrix((m[q, A * d + B], (idx + (q // d - A) * a + (q % d - B) * b, idx)), shape=(D, D))
    return H


def one(j):
    n, name, g, eps, seed = j; H = law(n, g, .3, eps, seed); D = d**n; dig = np.array([np.arange(D) // d**(n - 1 - k) % d for k in range(n)]); v = np.zeros(D, complex); v[d**(n - 1)] = 1; dt, S = .25, 40; X = expm_multiply(-1j * H, v, start=0, stop=dt * S, num=S + 1, endpoint=True); rows = []
    for t, s in enumerate(X):
        q = abs(s)**2; c = [float((q * (dig == x).sum(0)).sum()) for x in range(4)]; I = 0.
        for k in range(n): m = np.moveaxis(s.reshape((d,) * n), k, 0).reshape(d, -1); w = np.linalg.eigvalsh(m @ m.conj().T); w = w[w > 1e-14]; I += float(-(w * np.log2(w)).sum())
        rows.append([t * dt] + c + [I, 2 * n - I])
    return dict(cells=n, name=name, noise=eps, seed=seed, history=rows)


def static(n=4, seed=1):
    """explicit check of the static state for a small ring; and of the number of clean beginnings' data: distinct levels"""
    H = law(n, (1, 1.6, 2.2), .3, .1, seed).toarray(); w, V = np.linalg.eigh(H); v = np.zeros(len(w), complex); v[d**(n - 1)] = 1; c = V.conj().T @ v; Psi = c[:, None] * V.T                       # rows: clock level -E_i
    R = -w[:, None] * Psi + Psi @ H.T; t = 1.7; read = np.exp(-1j * w * t) @ Psi; return float(np.linalg.norm(R)), float(np.linalg.norm(read - expm_multiply(-1j * csr_matrix(H) * t, v))), float(np.diff(w).min())


if __name__ == "__main__":
    J = [(n, nm, g, .1, s) for n in (6, 7) for nm, g in (("better types copy faster", (1, 1.6, 2.2)), ("all types equal", (1, 1, 1))) for s in (1, 2, 3)]
    with Pool(3) as p: R = p.map(one, J, chunksize=1)
    st = static(); json.dump(dict(static=dict(zip(("norm", "reading_error", "smallest_level_gap"), st)), runs=R), open("data/toe_pass13119_inside.json", "w"), indent=1); print(st)
    for r in R: h = np.array(r["history"]); T = h[:, 2:5].sum(1); sh = h[:, 2:5] / T[:, None]; late = h[:, 0] >= 5; print(r["cells"], r["name"], r["seed"], "copiers at 0,1,2,5,10", np.round(T[[0, 4, 8, 20, 40]], 2), "late shares", np.round(sh[late].mean(0), 2), "records late", round(h[late, 5].mean(), 1), "sum", np.ptp(h[:, 5] + h[:, 6]).round(10))
