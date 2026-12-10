r"""Pass 12827 -- the 81 flat-Z2 sectors of W(3,3) are the Steinberg module of Sp(4,3) (Solomon-Tits).
The clique complex of the collinearity graph is homotopy equivalent to the point-line incidence graph = Tits building of
Sp(4,3); its only reduced homology is H_1 of rank q^4 = 81 (Steinberg).  Verify on the full group (51840 elements):
trace of g on H_1 = 1 - L(g), L(g) = #fixed points + #fixed lines - #fixed flags (Lefschetz on the building), against
Steinberg: St(g) = 0 if 3 divides the order of g (in PSp), else |St(g)| = |C_G(g)|_3.
Also: 2 * #points + 1 = q^4 holds only for q = 3 (the spin-40 rotor dimension).
"""
import itertools, json, os
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
p = 3
Om = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
def norm(v):
    v = tuple(int(x) % p for x in v)
    f = next(x for x in v if x); inv = pow(f, p - 2, p)
    return tuple((x * inv) % p for x in v)
pts = sorted({norm(v) for v in itertools.product(range(p), repeat=4) if any(v)})
pidx = {v: i for i, v in enumerate(pts)}
om = lambda x, y: int(np.array(x) @ Om @ np.array(y)) % p
lines = set()
for a in pts:
    for b in pts:
        if a < b and om(a, b) == 0:
            span = frozenset(norm((s * np.array(a) + t * np.array(b)) % p) for s in range(p) for t in range(p) if (s, t) != (0, 0))
            lines.add(span)
lines = sorted(lines, key=lambda L: sorted(L)); assert len(lines) == 40
lidx = {L: i for i, L in enumerate(lines)}
flags = [(pidx[x], i) for i, L in enumerate(lines) for x in L]
# generators: symplectic transvections
def transvection(v):
    v = np.array(v)
    return (np.eye(4, dtype=int) + np.outer(v, v @ Om.T) * 1) % p    # x -> x + om(x? ) v ; check symplectic below
def is_symp(M): return np.all((M.T @ Om @ M - Om) % p == 0)
gens = []
for v in pts:
    M = (np.eye(4, dtype=int) + np.outer(np.array(v), Om.T @ np.array(v) * -1)) % p
    if not is_symp(M):
        M = (np.eye(4, dtype=int) + np.outer(np.array(v), Om.T @ np.array(v))) % p
    assert is_symp(M)
    gens.append(M)
# BFS the group
key = lambda M: tuple(M.flatten())
start = np.eye(4, dtype=int)
seen = {key(start): start}; frontier = [start]
while frontier:
    nxt = []
    for M in frontier:
        for g in gens[:6] + gens[-6:]:
            N = (g @ M) % p; k = key(N)
            if k not in seen: seen[k] = N; nxt.append(N)
    frontier = nxt
G = list(seen.values())
res = dict(group_order=len(G))
# actions
def perm_points(M): return [pidx[norm(M @ np.array(v))] for v in pts]
def order_psp(M):
    A = np.eye(4, dtype=int)
    for n in range(1, 50):
        A = (M @ A) % p
        if np.all(A == np.eye(4, dtype=int)) or np.all(A == (-np.eye(4, dtype=int)) % p): return n
# conjugacy classes by brute force for centralizer orders: use class function invariants (trace? not enough) -> compute centralizer by counting commuting elements for one representative per (order, fixed counts)
Gk = {key(M) for M in G}
rows = Counter(); mismatch = 0; checked = 0
reps = {}
for M in G:
    pp = perm_points(M)
    fp = sum(1 for i, j in enumerate(pp) if i == j)
    lp = [lidx[frozenset(pts[pp[pidx[x]]] for x in L)] for L in lines]
    fl = sum(1 for i, j in enumerate(lp) if i == j)
    ff = sum(1 for (x, l) in flags if pp[x] == x and lp[l] == l)
    tr = 1 - (fp + fl - ff)
    o = order_psp(M)
    sig = (o, fp, fl, ff)
    rows[(o, tr)] += 1
    if sig not in reps: reps[sig] = M
# centralizer orders for representatives
def cent_order(M):
    return sum(1 for N in G if np.all((M @ N - N @ M) % p == 0))
classes = []
for sig, M in reps.items():
    o, fp, fl, ff = sig
    tr = 1 - (fp + fl - ff)
    c = cent_order(M)
    c3 = 1
    while c % 3 == 0: c //= 3; c3 *= 3
    pred = 0 if o % 3 == 0 else c3
    ok = abs(tr) == pred
    mismatch += (not ok); checked += 1
    classes.append(dict(order=o, fixed_pts=fp, fixed_lines=fl, fixed_flags=ff, trace_H1=tr, centralizer_3_part=c3, steinberg_abs=pred, ok=ok))
res["identity_trace"] = 1 - (40 + 40 - 160)
res["classes_checked"] = checked; res["mismatches"] = mismatch
res["classes"] = sorted(classes, key=lambda d: (d["order"], -d["fixed_pts"]))
res["rotor_coincidence"] = {q: dict(points=(q ** 4 - 1) // (q - 1), two_points_plus_1=2 * (q ** 4 - 1) // (q - 1) + 1, q4=q ** 4) for q in (2, 3, 4, 5, 7)}
print(json.dumps({k: v for k, v in res.items() if k != "classes"}, indent=1))
for c in res["classes"]: print(c)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12827_steinberg.json"), "w"), indent=1)
