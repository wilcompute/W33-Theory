"""Reusable prime-dimension qudit stabilizer engine (Claude track, Pass 12758).
Tableau rows = stabilizer generators, columns [x(n) | z(n)] mod d (d prime).  Graph-state tiles, Bell contraction of bonds (X_a X_b,
Z_a Z_b^{-1}), Z-measurement-and-drop of legs, entropies S_A = |A| - dim S_A in units of log d, AME graph-state search."""
import itertools
import numpy as np


def rank_mod(M, d):
    M = np.array(M, dtype=np.int64) % d; r = 0; R, C = M.shape
    inv = {a: pow(int(a), d - 2, d) for a in range(1, d)}
    for c in range(C):
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        piv = r + nz[0]
        if piv != r:
            M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * inv[int(M[r, c])]) % d
        rows = np.nonzero(M[:, c])[0]; rows = rows[rows != r]
        if len(rows):
            M[rows] = (M[rows] - np.outer(M[rows, c], M[r])) % d
        r += 1
        if r == R:
            break
    return r


def find_ame_graph(n, d, rng, tries=200000):
    cuts = [A for A in itertools.combinations(range(n), n // 2) if 0 in A]
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    for t in range(tries):
        G = np.zeros((n, n), dtype=np.int64)
        for (i, j) in pairs:
            G[i, j] = G[j, i] = rng.integers(0, d)
        if all(rank_mod(G[np.ix_(list(A), [k for k in range(n) if k not in A])], d) == n // 2 for A in cuts):
            return G, t + 1
    return None, tries


class QState:
    def __init__(self, d):
        self.d = d; self.n = 0; self.T = np.zeros((0, 0), dtype=np.int64); self.labels = []

    def add_graph(self, G, names):
        k = len(names); n0 = self.n; m = self.T.shape[0]
        newT = np.zeros((m + k, 2 * (n0 + k)), dtype=np.int64)
        newT[:m, :n0] = self.T[:, :n0]; newT[:m, n0 + k:2 * n0 + k] = self.T[:, n0:]
        newT[m:, n0:n0 + k] = np.eye(k, dtype=np.int64); newT[m:, 2 * n0 + k:] = np.array(G) % self.d
        self.T = newT; self.n += k; self.labels += names

    def _sym(self, g):
        n = self.n; return (self.T[:, :n] @ g[n:] - self.T[:, n:] @ g[:n]) % self.d

    def measure(self, g):
        d = self.d; prods = self._sym(g); nz = np.nonzero(prods)[0]
        if len(nz) == 0:
            return
        k = nz[0]; inv = pow(int(prods[k]), d - 2, d)
        for i in nz[1:]:
            self.T[i] = (self.T[i] - prods[i] * inv * self.T[k]) % d
        self.T[k] = g % d

    def _eliminate(self, legs):
        d = self.d; n = self.n; cols = [a for a in legs] + [n + a for a in legs]; T = self.T; used = []
        for c in cols:
            piv = next((i for i in range(T.shape[0]) if i not in used and T[i, c] % d), None)
            if piv is None:
                continue
            T[piv] = (T[piv] * pow(int(T[piv, c]), d - 2, d)) % d
            rows = [i for i in range(T.shape[0]) if i != piv and T[i, c] % d]
            for i in rows:
                T[i] = (T[i] - T[i, c] * T[piv]) % d
            used.append(piv)
        keep_r = [i for i in range(T.shape[0]) if i not in used]; keep_c = [c for c in range(2 * n) if c not in cols]
        self.T = T[np.ix_(keep_r, keep_c)]
        self.labels = [l for i, l in enumerate(self.labels) if i not in legs]; self.n -= len(legs)

    def contract(self, la, lb):
        a, b = self.labels.index(la), self.labels.index(lb); n = self.n; d = self.d
        g1 = np.zeros(2 * n, dtype=np.int64); g1[a] = 1; g1[b] = 1
        g2 = np.zeros(2 * n, dtype=np.int64); g2[n + a] = 1; g2[n + b] = d - 1
        self.measure(g1); self.measure(g2); self._eliminate([a, b])

    def fix_drop(self, label):
        a = self.labels.index(label); n = self.n
        g = np.zeros(2 * n, dtype=np.int64); g[n + a] = 1
        self.measure(g); self._eliminate([a])

    def entropy_idx(self, idx):
        s = set(idx); comp = [i for i in range(self.n) if i not in s]
        if not comp:
            return len(idx) - self.T.shape[0]
        cols = comp + [self.n + i for i in comp]
        return len(idx) - (self.T.shape[0] - rank_mod(self.T[:, cols], self.d))
