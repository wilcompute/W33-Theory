"""Pass 13143d: electrons you can count.
1) The signed sum d over families IS a creation operator: mark one more text, marks never share a text and must all be partners.
   Check that families = all groups of mutual partners (cliques), so the pairs alone define the rule; d^2 = 0; control: random signs.
2) The two copies: everything that commutes with the wave equation, and how rotations act on it.
3) A hollow (rest energy m outside a ball, 0 inside): levels, how many electrons fit in each, filling energies."""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
from toe_pass13140_cell import torus
from toe_pass13140_spin import build, dirac


def cliques(T):
    nb = {}
    for t in T:
        for a, b in combinations(t, 2):
            nb.setdefault(a, set()).add(b)
            nb.setdefault(b, set()).add(a)
    S = [[(v,) for v in sorted(nb)]]
    while S[-1]:
        S.append([x + (y,) for x in S[-1] for y in sorted(set.intersection(*(nb[a] for a in x))) if y > x[-1]])
    return S[:-1]


def raise_op(S, r=None):
    """Q = sum over texts v of a-dagger_v, kept inside the allowed groups"""
    ix = {x: i for i, x in enumerate(x for s in S for x in s)}
    I, J, V = [], [], []
    for x, i in ix.items():
        for m in range(len(x) if len(x) > 1 else 0):
            I.append(i)
            J.append(ix[x[:m] + x[m + 1 :]])
            V.append((-1) ** m if r is None else r.choice((-1, 1)))
    return coo_matrix((V, (I, J)), shape=(len(ix),) * 2).tocsr().astype(float)


def hollow(n, R0, m, k):
    d, mid = build("A15", (n, n, n))
    rest = [(np.linalg.norm(x % n - n / 2, axis=1) > R0) * m * (1 if i % 2 == 0 else -1) for i, x in enumerate(mid)]
    H = (dirac(d, [1 / 0.8660254, 1 / 0.31839, 1 / 0.18905]) + diags(np.concatenate(rest))).tocsc()
    e = np.sort(eigsh(H, k, sigma=2.35 / R0, return_eigenvectors=False))
    r = dict(n=n, radius=R0, m=m, levels=e.tolist(), times_radius=(e * R0).tolist())
    print(r, flush=True)
    json.dump(r, open(f"../data/toe_pass13143_hollow_{n}.json", "w"), indent=1)


if __name__ == "__main__":
    if len(sys.argv) > 1:  # 3) usage: count.py hollow N
        n = int(sys.argv[2])
        hollow(n, *{4: (1.55, 3.1, 26), 5: (1.95, 2.46, 26), 6: (2.35, 2.04, 26)}[n])
        sys.exit()
    out = {}
    for pat in ("A15", "Z"):
        T, X, A = torus(pat, 4)
        S = cliques(T)
        fam = {tuple(sorted(map(int, t))) for t in T}
        N = [len(s) for s in S]
        Q = raise_op(S)
        rec = dict(groups=N, families=len(fam), all_families=set(S[3]) == fam if len(S) == 4 else False, square=float(abs(Q @ Q).max()), index=int(sum((-1) ** i * x for i, x in enumerate(N))))
        print(pat, rec, flush=True)
        out[pat] = rec
    T, X, A = torus("A15", 4)
    S = cliques(T)
    for lab, r in (("fermion signs", None), ("random signs", np.random.default_rng(2)), ("all plus", 1)):
        Q = raise_op(S, r if r != 1 else None)
        Q = abs(Q) if r == 1 else Q
        H = (Q + Q.T).tocsc()
        e = np.sort(abs(eigsh(H, 12, sigma=1e-4, return_eigenvectors=False)))
        out[lab] = dict(square=float(abs(Q @ Q).max()), lowest=e.tolist())
        print(lab, "square", abs(Q @ Q).max(), "lowest |E|", e.round(4).tolist(), flush=True)
    # 2) forms of flat space: 8 numbers
    a = np.array([[0, 0], [1, 0]])
    z, i2 = np.diag([1, -1]), np.eye(2)
    k3 = lambda *m: np.kron(np.kron(m[0], m[1]), m[2])
    up = [k3(a, i2, i2), k3(z, a, i2), k3(z, z, a)]
    g = [u + u.T for u in up]
    par = k3(z, z, z)
    rot = [sum(e * (up[p] @ up[q].T) for p, q, e in ((i, j, 1), (j, i, -1))) for i, j in ((0, 1), (1, 2), (2, 0))]

    def commute(M):
        n = 8
        K = np.vstack([np.kron(m, np.eye(n)) - np.kron(np.eye(n), m.T) for m in M])
        s = np.linalg.svd(K, compute_uv=False)
        return int((s < 1e-9).sum())

    out["copies"] = dict(wave=commute([1j * x for x in g] + [par]), with_rotations=commute([1j * x for x in g] + [par] + rot))
    spin = [g[i] @ g[j] / 2 for i, j in ((0, 1), (1, 2), (2, 0))]
    copy = [r - s for r, s in zip(rot, [-x for x in spin])]
    alt = [r - s for r, s in zip(rot, spin)]
    good = min((copy, alt), key=lambda c: max(abs(x @ y - y @ x).max() for x in c for y in g))
    c2 = -sum(x @ x for x in good)
    out["copies"]["copy_spin_squared"] = sorted(set(np.linalg.eigvalsh((c2 + c2.T) / 2).round(6).tolist()))
    out["copies"]["copy_part_commutes"] = float(max(abs(x @ y - y @ x).max() for x in good for y in g + [par]))
    print("copies", out["copies"], flush=True)
    json.dump(out, open("../data/toe_pass13143_count.json", "w"), indent=1)
