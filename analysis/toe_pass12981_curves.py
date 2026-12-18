"""Pass 12981: the degree part of level matching on the six sigma-fixed curves, missed in Pass 12980.
On C x BZ3 the class c2(V_vis) + c2(V_hid) - c2(TX + T^2) has, besides the constant (Z3) part, a part (Z3 character) x (degree): sum_i x_i d_i mod 3.
Geometry gives the target: for the tangent data (T_C: character 0, degree 2; N: character -1, degree -2; T^2: character +1, degree 0) the sum is 2.
Equivalently: twisted states on C must be sections of honest line bundles (integral degree)."""
import io, contextlib, json, os, itertools
from collections import Counter
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(ROOT, "analysis", "toe_pass12981_spectrum.py"), encoding="utf-8").read().split("P = pairs(8, 1)")[0], G)
local, store, shells, idx = (G[k] for k in ("local", "store", "shells", "idx")); CUR = [("F", i) for i in range(3)] + [("G", j) for j in range(3)]; PT = list(itertools.product(range(3), repeat=2))
def data(k):
    d, c, p = local(k); t = lambda L, x: 2 * (len({a[x] for a in L}) == 3)
    s = []
    for x in CUR:
        ch = [int(a[x]) for a in c]; ch[2] -= sum(ch); s.append(int(sum(a * b[idx[x]] for a, b in zip(ch, d))) % 3)
    return tuple(t(c, x) for x in CUR), tuple(t(p, x) for x in PT), tuple(s)
vis = Counter(data(k) for k, *_ in store[10]); hid = Counter(data(k) for k in shells[6]); tot = 0; by = Counter(); good = {}
for a, b in itertools.product(vis, hid):
    if any(x + y != 4 for x, y in zip(a[0], b[0])) or any(x + y != 2 for x, y in zip(a[1], b[1])): continue
    n = vis[a] * hid[b]; tot += n; s = {(x + y) % 3 for x, y in zip(a[2], b[2])}; by[tuple(sorted(s))] += n
    if s == {2}: good[a, b] = n
res = dict(constant_part_only=tot, degree_sums=dict((str(k), v) for k, v in by.items()), fully_consistent=sum(good.values()), type_classes=len(good)); print(res); assert tot == 535248
gv, gh = {a for a, _ in good}, {b for _, b in good}; res["visible_L"] = sum(vis[a] for a in gv); res["hidden_L"] = sum(hid[b] for b in gh)
print("visible classes in some consistent pair:", res["visible_L"], "of 6048; hidden:", res["hidden_L"], "of 4032")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12981_curves.json"), "w"), indent=1)
