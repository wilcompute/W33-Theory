"""Pass 13180 E: are forces error correction?  Smallest honest model: charge counts modulo 3, one carrier register per point, one force register per link, periodic L^3 box.
 checks:  Gauss law at each point (X on the point and its links), height law on each link (Z: carrier here, link, carrier there).
 (1) forces only; (2) forces and heights everywhere; (3) a slab of w links where the force is unbroken (no heights, no carriers, magnetic checks) between two height regions.  ranks over F3, all single faults."""
import itertools, json
import numpy as np
def rank3(M):
    M = np.array(M, dtype=np.int8) % 3; r = 0
    for c in range(M.shape[1]):
        p = np.nonzero(M[r:, c])[0]
        if not len(p): continue
        p = p[0] + r; M[[r, p]] = M[[p, r]]; M[r] = M[r] * M[r, c] % 3; k = np.nonzero(M[:, c])[0]; k = k[k != r]; M[k] = (M[k] - M[k, c][:, None] * M[r]) % 3; r += 1
        if r == len(M): break
    return r
def build(Ls, w=None):
    P = list(itertools.product(*map(range, Ls))); D = len(Ls); N = {p: i for i, p in enumerate(P)}; V = len(P); mv = lambda p, a: tuple((x + (i == a)) % Ls[i] for i, x in enumerate(p)); lk = lambda p, a: V + N[p] * D + a; n = V * (1 + D); hi = lambda p: w is None or not 0 < p[0] < w
    Xs, Zs, mag, hop = [], [], [], []
    for p in P: v = np.zeros(n, int); v[N[p]] = 1; [v.__setitem__(lk(p, a), v[lk(p, a)] + 1) for a in range(D)]; [v.__setitem__(lk(q, a), v[lk(q, a)] - 1) for a in range(D) for q in P if mv(q, a) == p]; Xs.append(v)
    for p in P:
        for a in range(D):
            v = np.zeros(n, int); v[N[p]] -= 1; v[lk(p, a)] += 1; v[N[mv(p, a)]] += 1                          # commutes with Gauss
            inside = w is not None and a == 0 and p[0] < w
            if hi(p) and hi(mv(p, a)) and not inside: hop.append(v)
        for a, b in itertools.combinations(range(D), 2): v = np.zeros(n, int); v[lk(p, a)] += 1; v[lk(mv(p, a), b)] += 1; v[lk(mv(p, b), a)] -= 1; v[lk(p, b)] -= 1; mag.append(v)
    empty = [np.eye(n, dtype=int)[N[p]] for p in P if not hi(p)]; return n, np.array(Xs), np.array(hop), np.array(mag), np.array(empty).reshape(-1, n)
def sgn(X, Z): return int((X @ Z.T % 3 != 0).sum())
def single(X, Z, n):                                                                                         # syndromes of all 8n single faults X^a Z^b
    s = {}; sx = Z.T % 3; sz = X.T % 3
    for q in range(n):
        for a, b in itertools.product(range(3), repeat=2):
            if a or b: s.setdefault((tuple(a * sx[q] % 3), tuple(b * sz[q] % 3)), []).append((q, a, b))
    zero = (tuple([0] * Z.shape[0]), tuple([0] * X.shape[0])); return dict(faults=8 * n, unseen=len(s.get(zero, [])), distinct_signals=len(s) - (zero in s))
if __name__ == "__main__":
    o = {}
    n, X, h, m, _ = build((3, 3, 3)); nz = np.zeros((1, n), int); o["forces only"] = dict(registers=n, checks=rank3(X), free=n - rank3(X), **single(X, nz, n)); o["forces and heights"] = dict(registers=n, clash=sgn(X, h), checks=rank3(X) + rank3(h), free=n - rank3(X) - rank3(h), smallest_check=int(min((X % 3 != 0).sum(1).min(), (h % 3 != 0).sum(1).min())), **single(X, h, n)); o["magnetic checks follow from heights"] = bool(rank3(np.concatenate([h, m])) == rank3(h))
    o["slab"] = []
    for L, w in ((3, 2), (3, 3), (4, 3)):
        n, X, h, m, emp = build((w + 2, L, L), w); XX = np.concatenate([X, emp]); ZZ = np.concatenate([h, m]); k = n - rank3(XX) - rank3(ZZ); line = np.zeros(n, int); V = (w + 2) * L * L; N = lambda p: p[0] * L * L + p[1] * L + p[2]; line[N((0, 0, 0))] = -1; line[N((w, 0, 0))] = 1
        for i in range(w): line[V + 3 * N((i, 0, 0))] = 1
        sheet = np.zeros(n, int)
        for y in range(L):
            for z in range(L): sheet[V + 3 * N((0, y, z))] = 1
        o["slab"].append(dict(L=L, w=w, registers=n, clash=sgn(XX, ZZ), stored_trits=k, line_allowed=not (XX @ line % 3).any(), line_new=rank3(np.vstack([ZZ, line])) > rank3(ZZ), line_links=w, sheet_allowed=not (ZZ @ sheet % 3).any(), sheet_new=rank3(np.vstack([XX, sheet])) > rank3(XX), sheet_links=L * L, **single(XX, ZZ, n)))
    print(json.dumps(o, indent=1)); json.dump(o, open("../data/toe_pass13180_code.json", "w"), indent=1)
