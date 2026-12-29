"""Pass 13129e: a wall from ordinary parts.  Law: a page has an end, and only finished pages act.  No owner, no restraint, no wall or check symbol; any neighbour may act on any page at any time.
The only thing left of a finished copy is where the two heads stand: beyond the end.  Every further visit of the family pushes them further out.  To damage the page a stranger must first walk them back.  Distance as a wall.
free: heads may walk any distance;  clamp: they stop at the edge (control: same law, no distance can build up).
 contact: number of times a program runs in one meeting; with 16 a page is finished in one visit, so no page is left half written.
 harm: cells changed by a program other than the one that wrote the page last, on finished pages and on half-written ones."""
import json, numpy as np
from collections import Counter
from numba import njit
from multiprocessing import Pool
L = 16


@njit(cache=True)
def act(S, H, i, j, clamp, contact, harm):
    p = S[i]; q = S[j]; seven = False
    for c in range(L): seven |= p[c] == 7
    if not seven or H[i, 1] < L: return
    a, b = H[j, 0], H[j, 1]; state = 0 if b >= L or b < 0 else 1 if (a, b) != (0, 0) else 2
    for z in range(contact * L):
        c = z % L; o = p[c]
        if z and c == 0 and b >= L: break
        if o == 1: a -= 1
        elif o == 2: a += 1
        elif o == 3: b -= 1
        elif o == 4: b += 1
        elif o == 7 and 0 <= a < L and 0 <= b < L: harm[state] += p[a] != 0; q[b] ^= p[a]
        if clamp: a = min(max(a, -1), L); b = min(max(b, -1), L)
    H[j, 0], H[j, 1] = a, b


@njit(cache=True)
def run(S, H, side, w, mut, T, seed, clamp, contact, harm):
    np.random.seed(seed); N = side * side
    for t in range(T * N):
        i = np.random.randint(N); d = np.random.randint(4); x, y = i // side, i % side; j = ((x + (d == 0) - (d == 1)) % side) * side + (y + (d == 2) - (d == 3)) % side; act(S, H, i, j, clamp, contact, harm)
        if np.random.random() < w: j = np.random.randint(N); S[j] = 0; H[j] = 0
        if np.random.random() < mut * L: S[np.random.randint(N), np.random.randint(L)] = np.random.randint(16)


@njit(cache=True)
def clean(x):
    S = np.zeros((2, L), np.int64); H = np.zeros((2, 2), np.int64); S[0] = x; H[0] = L
    for t in range(80):
        act(S, H, 0, 1, False, 1, np.zeros(3))
        if (S[1] == S[0]).all() and H[1, 1] >= L: return t + 1
    return 0


def fam(S): return [(x, n) for x, n in Counter(map(tuple, S.tolist())).most_common(60) if n >= 5 and any(x) and clean(np.array(x))]
F = np.array([7, 2, 4] * 4 + [13, 11, 14, 12]); BACK = np.array([3, 1, 7] * 4 + [13, 11, 14, 12]); side = 40; N = side * side


def one(j):
    kind, w, mut, clamp, contact, s = j; harm = np.zeros(3); r = np.random.default_rng(s); S = np.zeros((N, L), np.int64); H = np.zeros((N, 2), np.int64); h = []
    if kind == "dice": S[:] = r.integers(0, 16, S.shape); H[:] = L
    else: f = r.random(N) < .05; S[f] = F; H[f] = L
    for b in range(40):
        if kind == "raid" and b == 20: f = r.random(N) < .05; S[f] = BACK; H[f] = L
        run(S, H, side, w, mut, 200, 1000 * s + b, clamp, contact, harm); c = fam(S); v = np.zeros(N, bool)
        for x, n in c: v |= (S == np.array(x)).all(1)
        h.append([sum(n for _, n in c) / N, float(np.median(H[v, 1])) if v.any() else 0., float((S[:, :12] == F[:12]).all(1).mean()), float(((S == 3) | (S == 1)).any(1).mean())])
    return dict(kind=kind, loss=w, errors=mut, clamp=clamp, contact=contact, writes_finished_started_blank=harm.tolist(), seed=s, history=h, winners=[[list(map(int, x)), n] for x, n in c[:2]])


if __name__ == "__main__":
    J = [("found", .003, e, c, n, s) for e in (0., 1e-6, 1e-5, 1e-4) for c in (False, True) for n in (1, 16) for s in range(4)] + [("raid", .003, 1e-6, c, n, s) for c in (False, True) for n in (1, 16) for s in range(4)] + [("dice", .003, 1e-5, c, n, s) for c in (False, True) for n in (1, 16) for s in range(6)]
    with Pool(4) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13129_distance.json", "w"))
    for k in dict.fromkeys(j[:5] for j in J): q = [r for r in R if (r["kind"], r["loss"], r["errors"], r["clamp"], r["contact"]) == k]; print(*k, [[round(r["history"][b][0], 2) for b in (9, 19, 24, 39)] for r in q], "head", [round(r["history"][-1][1]) for r in q], "writes on finished/started/blank", np.round(np.mean([r["writes_finished_started_blank"] for r in q], 0)).tolist(), q[0]["winners"][:1])
