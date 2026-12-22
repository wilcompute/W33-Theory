"""Pass 13073: self-similarity across flux scales.  For flux N in {3, 9, 12, 27} on the hexagonal torus (rotation-covariant phases), compute the
120-degree rotation U, the qutrit translations X^(N/3), Z^(N/3); split the mode space into irreducible triplets of <U, X^(N/3), Z^(N/3)>
and test which carry the family group (order 54 mod phases, element orders 1/9/26/18)."""
import json, math, itertools, numpy as np
from collections import Counter
w = np.exp(2j * np.pi / 3)
def modes(p, N, a1, at, K_=6):
    x, y = p; out = []
    for a in range(N):
        s = 0
        for k in range(-K_, K_ + 1):
            m = k + (a + a1) / N; s += np.exp(1j * math.pi * N * w * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
def solve(N, a1, at):
    rng = np.random.default_rng(1); rows = []
    for _ in range(max(60, 3 * N)):
        p = rng.random(2); A = modes(p, N, a1, at); B = modes(np.array([-p[1], p[0] - p[1]]) % 1, N, a1, at)
        rows.append(np.kron(np.outer(A, A.conj()).T, np.eye(N)) - np.kron(np.eye(N), np.outer(B, B.conj())))
    _, s, vh = np.linalg.svd(np.vstack(rows), full_matrices=False); U = vh[-1].conj().reshape(N, N, order="F"); return U / abs(np.linalg.det(U)) ** (1 / N), s[-1] / s[0]
def key(A):
    k = np.argmax(np.abs(A.flatten()) > 1e-6); ph = A.flatten()[k] / abs(A.flatten()[k]); return tuple(np.round((A / ph).flatten(), 4))
def group_profile(gens):
    G = {key(np.eye(3)): np.eye(3, dtype=complex)}; fr = [np.eye(3, dtype=complex)]
    while fr and len(G) < 2000:
        a = fr.pop()
        for g in gens:
            b = g @ a; k = key(b)
            if k not in G: G[k] = b; fr.append(b)
    def order(A):
        B = np.eye(3, dtype=complex)
        for n in range(1, 100):
            B = B @ A
            if key(B) == key(np.eye(3)): return n
    return len(G), dict(sorted(Counter(order(g) for g in G.values()).items()))
out = {}
for N, ph in ((3, (.5, .5)), (9, (.5, .5)), (12, (0, 0)), (27, (.5, .5))):
    U, res = solve(N, *ph)
    X = np.roll(np.eye(N), 1, axis=0); Z = np.diag(np.exp(2j * np.pi * np.arange(N) / N)); m = N // 3
    Xq, Zq = np.linalg.matrix_power(X, m), np.linalg.matrix_power(Z, m)
    gens = [U, Xq, Zq]; d = N
    rows = [np.kron(np.eye(d), g) - np.kron(g.T, np.eye(d)) for g in gens]
    _, s, vh = np.linalg.svd(np.vstack(rows), full_matrices=False); nc = int(np.sum(s < 1e-7))
    rng = np.random.default_rng(3); C = sum(rng.normal() * vh[-k - 1].conj().reshape(d, d, order="F") for k in range(nc)); C = (C + C.conj().T) / 2
    ev, V = np.linalg.eigh(C); blocks = []; i = 0
    while i < d:
        j = i
        while j < d and abs(ev[j] - ev[i]) < 1e-6: j += 1
        blocks.append(V[:, i:j]); i = j
    profs = []
    for B in blocks:
        if B.shape[1] != 3: profs.append(("dim", B.shape[1])); continue
        profs.append(group_profile([B.conj().T @ g @ B for g in gens]))
    fam = sum(1 for p in profs if p == (54, {1: 1, 2: 9, 3: 26, 6: 18}) or (isinstance(p, tuple) and p[0] == 27))
    out[N] = dict(rotation_residual=float(res), commutant=nc, blocks=[str(p) for p in profs])
    print(N, "residual", f"{res:.1e}", "commutant", nc, "blocks:", profs, flush=True)
json.dump(out, open("data/toe_pass13073.json", "w"), indent=1, default=str)
