"""Pass 13126c: copying without a loop under a law that never erases.  13125 needed a look before writing, and paid a record for every refusal.  Here the PAGE remembers who writes it:
page = 16 cells + writer + heads + number of steps.  A blank page belongs to the first neighbour that writes; others leave it alone; heads walk off its end; a place acts only when its own page is finished.
Every condition depends only on things the step does not change (or on the step counter), so each step can be undone.  Loss: the page is exchanged for a blank one from a store.  Mutation: add recorded dice.
Trait mode: the three aids are not law but symbols in the acting program: 8 page end, 9 lock, 10 wait until finished.  Wall mode (trait 2): symbol 9 does not restrain the writer but protects the page that contains it."""
import json, numpy as np
from collections import Counter
from numba import njit
from multiprocessing import Pool
L = 16


@njit(cache=True)
def step(S, O, H, K, i, j, d, back, trait, loops):
    """one meeting: i acts on j; d = direction seen from j.  K[j]: steps done on page j (0: untouched)"""
    p = S[i]; q = S[j]; E = Lk = M = not trait; seven = False
    for c in range(L):
        if p[c] == 7: seven = True
        if trait: E = E or p[c] == 8; Lk = Lk or (trait == 1 and p[c] == 9); M = M or p[c] == 10
    if not seven: return
    if M and not (O[i] == -1 or O[i] == 9 or H[i, 1] >= L): return              # O: 9 blank/untouched, -1 founder, else direction of the writer
    h = 0
    if Lk:
        if O[j] == 9:
            if back: return
            O[j] = d
        elif O[j] != d: return
    if trait == 2:                                                              # wall: the page itself, once it has received symbol 9, refuses all but its writer; finished founders too
        for c in range(L):
            if q[c] == 9 and O[j] != d: return
        if O[j] == 9: O[j] = d
    for z in range(loops):
        a, b = H[j, 0], H[j, 1]
        for c in range(L):
            o = p[L - 1 - c] if back else p[c]; sg = -1 if back else 1
            if o == 1: a -= sg
            elif o == 2: a += sg
            elif o == 3: b -= sg
            elif o == 4: b += sg
            elif o == 7:
                if not E: a %= L; b %= L
                if 0 <= a < L and 0 <= b < L: q[b] ^= p[a]
        H[j, 0], H[j, 1] = a, b
    if back:
        K[j] -= 1
        if K[j] == 0 and Lk: O[j] = 9
    else: K[j] += 1


@njit(cache=True)
def dice(N, wipe, mut, T, seed):
    np.random.seed(seed); n = N * T; I = np.random.randint(0, N, n); D = np.random.randint(0, 4, n); w = np.random.random(n) < wipe; m = np.random.random(n) < mut * L; c = np.random.randint(0, L, n); v = np.random.randint(1, 16, n); return I, D, w, m, c, v


@njit(cache=True)
def world(S, O, H, K, side, R, store, cnt, back, trait, loops):
    I, D, w, m, c, v = R; n = len(I)
    for u in range(n):
        t = n - 1 - u if back else u; i = I[t]; x, y = i // side, i % side; d = D[t]; j = ((x + (d == 0) - (d == 1)) % side) * side + (y + (d == 2) - (d == 3)) % side
        if not back: step(S, O, H, K, i, j, d, False, trait, loops)
        if w[t] and not back: store[cnt, :L] = S[j]; store[cnt, L] = O[j]; store[cnt, L + 1:L + 3] = H[j]; store[cnt, L + 3] = K[j]; cnt += 1; S[j] = 0; O[j] = 9; H[j] = 0; K[j] = 0
        if m[t]: S[j, c[t]] = (S[j, c[t]] + (-v[t] if back else v[t])) % 16
        if w[t] and back: cnt -= 1; S[j] = store[cnt, :L]; O[j] = store[cnt, L]; H[j] = store[cnt, L + 1:L + 3]; K[j] = store[cnt, L + 3]
        if back: step(S, O, H, K, i, j, d, True, trait, loops)
    return cnt


def fresh(N): return np.zeros((N, L), np.int64), np.full(N, 9), np.zeros((N, 2), np.int64), np.zeros(N, np.int64)


def clean(x, trait=0, loops=1):
    S, O, H, K = fresh(2); S[0] = x; O[0] = -1
    for t in range(80):
        step(S, O, H, K, 0, 1, 0, False, trait, loops)
        if (S[1] == S[0]).all(): return t + 1
    return 0


def families(S, trait, loops): return [(x, n) for x, n in Counter(map(tuple, S.tolist())).most_common(40) if n >= 5 and any(x) and clean(np.array(x), trait, loops)]


F = np.array([13, 11, 14] + [7, 2, 4] * 4 + [12]); side = 40; N = side * side


def one(j):
    kind = j[0]; s = j[-1]; r = np.random.default_rng(s); S, O, H, K = fresh(N)
    if kind == "life":
        w = j[1]; f = r.random(N) < .05; S[f] = F; O[f] = -1; h = []
        for b in range(20): world(S, O, H, K, side, dice(N, w, 1e-5, 100, 1000 * s + b), np.zeros((int(N * 100 * w * 1.5) + 400, L + 4), np.int64), 0, False, 0, 1); h.append(float((S == F).all(1).mean()))
        return dict(kind=kind, wipe=w, seed=s, history=h, payload=float((S[:, :3] == F[:3]).all(1).mean()))
    if kind in ("blank", "random"):
        w = j[1]; h = []
        if kind == "random": S[:] = r.integers(0, 16, S.shape); O[:] = -1                                     # every place starts with 16 throws of the dice
        for b in range(60): world(S, O, H, K, side, dice(N, w, 3e-4 if kind == "blank" else 1e-5, 100, 1000 * s + b), np.zeros((int(N * 100 * w * 1.5) + 400, L + 4), np.int64), 0, False, 0, 1); c = families(S, 0, 1); h.append(sum(n for _, n in c) / N)
        return dict(kind=kind, wipe=w, seed=s, history=h, winners=[[list(map(int, x)), n, clean(np.array(x)), int(np.count_nonzero(x))] for x, n in c[:3]])
    if kind == "chance":
        X = r.integers(0, 16, (200000, L)); c = Counter(clean(x) for x in X); return dict(kind=kind, seed=s, copying=sum(v for k, v in c.items() if k), of=len(X))
    if kind == "back":
        n = 144; S, O, H, K = fresh(n); f = r.random(n) < .1; S[f] = F; O[f] = -1; A = [z.copy() for z in (S, O, H, K)]; st = np.zeros((20000, L + 4), np.int64); D = [dice(n, .01, 1e-4, 100, 77 * s + b) for b in range(6)]; c = 0
        for x in D: c = world(S, O, H, K, 12, x, st, c, False, 0, 1)
        ex = float((S == F).all(1).mean()); mid = int((S != A[0]).sum()); c1 = c
        for x in D[::-1]: c = world(S, O, H, K, 12, x, st, c, True, 0, 1)
        return dict(kind=kind, seed=s, pages_used=int(c1), copies_before_return=ex, cells_changed=mid, exact_return=bool(c == 0 and all((x == y).all() for x, y in zip(A, (S, O, H, K)))))
    mode = 2 if kind == 'wall' else 1; _, aids, plan, mut, s = j; G = F.copy(); w = .003                                                                                    # traits
    for k in range(3):
        if aids[k] == "1": G[k] = 8 + k
    f = r.random(N) < .05; S[f] = G; O[f] = -1; h = []
    for b in range(40):
        lp = {"one": 1, "help": 4, "slow": max(1, 4 - b // 8), "sudden": 4 if b < 8 else 1}[plan]; world(S, O, H, K, side, dice(N, w, mut, 100, 1000 * s + b), np.zeros((3000, L + 4), np.int64), 0, False, mode, lp)
        c = families(S, mode, lp); h.append([lp, sum(n for _, n in c) / N, *[sum(n for x, n in c if q in x) / N for q in (8, 9, 10)]])
    return dict(kind=kind, aids=aids, plan=plan, mut=mut, seed=s, history=h, winners=[[list(map(int, x)), n] for x, n in c[:2]])


if __name__ == "__main__":
    J = [("back", s) for s in range(3)] + [("life", w, s) for w in (.003, .01, .03, .1) for s in range(3)] + [("blank", w, s) for w in (.003, .01, .03) for s in range(4)] + [("random", w, s) for w in (.003, .01, .03) for s in range(4)] + [("trait", a, "one", 1e-4, s) for a in ("111", "011", "101", "110", "000") for s in range(3)] + [("trait", "000", p, 1e-4, s) for p in ("help", "slow", "sudden") for s in range(4)] + [("wall", a, "one", 1e-4, s) for a in ("111", "101", "011", "110", "000") for s in range(4)] + [("wall", "000", "slow", 1e-4, s) for s in range(4)]
    J += [("chance", s) for s in range(3)]
    with Pool(4) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13126_lock.json", "w")); print([r for r in R if r["kind"] == "chance"]); print([r for r in R if r["kind"] == "back"])
    for w in (.003, .01, .03, .1): print("life", w, [(round(r["history"][4], 2), round(r["history"][-1], 2)) for r in R if r["kind"] == "life" and r["wipe"] == w])
    for r in R:
        if r["kind"] in ("blank", "random"): print(r["kind"], r["wipe"], [round(x, 2) for x in r["history"][9::10]], r["winners"][:1])
    for r in R:
        if r["kind"] in ("trait", "wall") and (r["kind"] == "wall" or r["seed"] == 0): print(r["kind"], r["aids"], r["plan"], r["seed"], [[round(x, 2) for x in r["history"][b]] for b in (7, 23, 39)], r["winners"][:1])
