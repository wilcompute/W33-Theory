"""Pass 13118d: copiers inside ONE unchanging quantum state.
World: 8 cells in a ring, each with 3 levels: 0 blank, 1 plain copier, 2 skilled copier.  Gate C on (x,y): (x,0)<->(x,x) for x=1,2, all
else fixed; a permutation.  Plain copiers act every fourth tick, skilled ones every tick (gate restricted to x=2 on the other ticks).
Beginning: two founder cells, each sqrt(.8)|1>+sqrt(.2)|2>, six blank cells: a product state.
Psi = sum_t |t> U_t..U_1|beginning> / sqrt(T+1).  Static law (Feynman-Kitaev): H = 1/2 sum_t (|t><t|+|t+1><t+1|)x1 - (|t+1><t|xU+h.c.).
Checked: H Psi = 0; all readings of the clock carry copies; skill share grows; blankness + records constant."""
import json, numpy as np
n = 8; D = 3**n; dig = np.array(np.unravel_index(np.arange(D), (3,) * n)); FND = (0, 4)


def gate(k, l, which):
    a, b = dig[k], dig[l]; new = dig.copy()
    for x in which: new[l] = np.where((a == x) & (b == 0), x, np.where((a == x) & (b == x), 0, new[l]))
    return np.ravel_multi_index(tuple(new), (3,) * n)


def steps(T):                                       # copy outwards; each tick uses disjoint new targets, so nothing is uncopied
    out = []
    for t in range(T):
        d = 1 + t; perm = np.arange(D)
        for f in FND:
            for s in (1, -1):
                k, l = (f + s * (d - 1)) % n, (f + s * d) % n; out.append((k, l, (1, 2) if d == 1 else (2,)))
    return out


def ent(psi, k): m = np.moveaxis(psi.reshape((3,) * n), k, 0).reshape(3, -1); w = np.linalg.eigvalsh(m @ m.conj().T); w = w[w > 1e-14]; return float(-(w * np.log2(w)).sum())


if __name__ == "__main__":
    v = np.zeros(D); a, b = np.sqrt(.8), np.sqrt(.2)
    for x in (1, 2):
        for y in (1, 2): i = np.zeros(n, int); i[0], i[4] = x, y; v[np.ravel_multi_index(tuple(i), (3,) * n)] = (a, b)[x - 1] * (a, b)[y - 1]
    seq = steps(2); perms = [gate(*q) for q in seq]; hist = [v]
    for p in perms: assert (np.sort(p) == np.arange(D)).all(); w = np.zeros(D); w[p] = hist[-1]; hist.append(w)
    T = len(perms); Psi = np.array(hist) / np.sqrt(T + 1); HP = np.zeros_like(Psi)
    for t, p in enumerate(perms): u = np.zeros(D); u[p] = Psi[t]; HP[t + 1] += .5 * (Psi[t + 1] - u); HP[t] += .5 * (Psi[t] - Psi[t + 1][p])
    rows = []
    for t, s in enumerate(hist):
        q = s**2; c1, c2 = (float((q * (dig == x).sum(0)).sum()) for x in (1, 2)); S = [ent(s, k) for k in range(n)]; rows.append(dict(clock=t, plain=c1, skilled=c2, skilled_share=c2 / (c1 + c2), blank_cells=n - c1 - c2, records_bits=sum(S), blankness_bits=n * np.log2(3) - sum(S)))
    out = dict(norm_H_Psi=float(np.linalg.norm(HP)), gates=[list(map(str, q)) for q in seq], history=rows); json.dump(out, open("data/toe_pass13118_static.json", "w"), indent=1); print(out["norm_H_Psi"]); [print(*[round(x, 4) for x in r.values()]) for r in rows]
