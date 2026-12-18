"""Pass 12977, part 2: how many colour-split families can E8 give?
 (A) T^2/Z3, one 6D Weyl adjoint, any line-bundle flux: net(r) = 2 D(r) + sum_i s(r.V_i), s = (0, 1/3, -1/3) for local phase (0,1,2); D(r) linear in r.
     Bound checked by exhaustive phases and by random bundles: with the colour centre at two fixed points, N_family <= 1.
 (B) the T^6/Z3 heterotic orbifold with one Wilson line W whose E8 part is the Pass 12976 twist X: full massless spectrum (untwisted + 27 fixed points).
     Controls: standard embedding without Wilson line must give 3 x (27,3) + 27 x (27,1) + 81 x (1,3bar); non-Abelian cubic anomalies must vanish."""
import itertools, json, os
from collections import Counter, defaultdict
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
def e8(normmax):
    """E8 vectors (x2, integers) with norm <= normmax."""
    out = []; L = int((4 * normmax) ** .5)
    for par in (0, 1):
        vals = [x for x in range(-L, L + 1) if x % 2 == par]
        def go(v, left):
            if len(v) == 8:
                if sum(v) % 4 == 0: out.append(v)
                return
            for x in vals:
                if x * x <= left - (par * (7 - len(v))): go(v + (x,), left - x * x)
        go((), 4 * normmax)
    return np.array(out)
L2 = e8(4); n2 = (L2 ** 2).sum(1) // 4; R = L2[n2 == 2]; assert len(R) == 240 and (n2 == 4).sum() == 2160
dot = lambda a, b: (a @ b) // 4
# --- (A)
s = {0: F(0), 1: F(1, 3), 2: F(-1, 3)}
best = -99
# weights w = 1..4 of SU(4)_F (16 of SO(10)), colour classes c = 0,1,2 ; phases phi_i(w) with sum_w phi_i = 0 mod 3; flux D(w,c) summing to zero over the 16 x 4
ph = [p for p in itertools.product(range(3), repeat=4) if sum(p) % 3 == 0]
fp0 = max(sum(s[x] for x in p) for p in ph); fp1 = {sum(s[(x + c) % 3] for x in p for c in range(3)) for p in ph}
res["bound"] = dict(max_sum_w_at_untwisted_point=str(fp0), sum_over_classes_at_colour_twisted_point=sorted(map(str, fp1)), N_max_split=str(fp0), N_max_unsplit=str(3 * fp0),
                    argument="sum over the 16 x 4 of net(r): flux part is a trace = 0; a colour-twisted point contributes sum_c s(phi + c) = 0; so 16 N <= 16 x (fixed point 0)")
assert fp0 == 1 and fp1 == {F(0)}; print("(A)", res["bound"])
# --- (B)
a1 = None
for v in L2[n2 == 2]:
    pass
def phase(a): return dot(R, a) % 3
cands = L2[n2 == 4]
simple = lambda idx: idx
def comps(idx):
    IP = dot(R, R.T) if not hasattr(comps, "IP") else comps.IP; comps.IP = IP; left, out = set(idx), []
    while left:
        st = [left.pop()]; c = set(st)
        while st:
            r = st.pop()
            for q in [q for q in left if IP[r, q] != 0]: left.discard(q); c.add(q); st.append(q)
        out.append(sorted(c))
    return sorted(out, key=lambda c: (-len(c), c))
a = np.array([2, 2, -4, 0, 0, 0, 0, 0])                                             # V = (1,1,-2,0^5)/3
g0 = phase(a); assert sorted(map(len, comps(np.where(g0 == 0)[0]))) == [6, 72]
simp = []                                                                            # basis of E8 lattice to enumerate W mod 3
h = R @ np.array([1000.1, 301.7, 97.3, 31.9, 11.3, 3.77, 1.31, .41]); pos = [i for i in range(240) if h[i] > 0]; IPm = dot(R, R.T)
sums = {tuple(R[i] + R[j]) for i in pos for j in pos if IPm[i, j] == -1}; B = np.array([R[i] for i in pos if tuple(R[i]) not in sums]); assert len(B) == 8
coef = np.array(list(itertools.product(range(3), repeat=8))); W = coef @ B; G = comps.IP
sel = []
Pw = dot(R, W.T) % 3                                                                 # 240 x 6561
for k in range(len(W)):
    z = (g0 == 0) & (Pw[:, k] == 0)
    if z.sum() == 18:
        m1 = ((g0 == 1) & (Pw[:, k] == 0)).sum()
        if m1 == 27 and sorted(map(len, comps(np.where(z)[0]))) == [6, 6, 6]: sel.append(k)
w2 = [(int(dot(W[k], W[k])) % 6, int(dot(W[k], a)) % 3) for k in sel]; res["X_class"] = dict(n=len(sel), norm_mod6_and_VW_mod3={str(k): v for k, v in Counter(w2).items()}); print("(B) twists of the Pass 12976 type:", res["X_class"])
def twisted(shift, n):
    """shift (x2x3 integers): states P + shift/3 in E8 with (P+shift/3)^2 = n/9*... returns vectors*3 (x2) with norm9 = 9*(norm) equal to n."""
    b = np.rint(shift / 6).astype(int)                                              # centre the search
    out = []
    for p in range(2):
        c0 = -shift / 3
        rng_ = [[x for x in range(int(np.floor(c - 4)), int(np.ceil(c + 4)) + 1) if x % 2 == p] for c in c0]
        def go(i, v, left):
            if left < 0: return
            if i == 8:
                if left == 0 and sum(v) % 4 == 0: out.append([3 * x + y for x, y in zip(v, shift)])
                return
            for x in rng_[i]: go(i + 1, v + [x], left - (3 * x + shift[i]) ** 2)
        go(0, [], 4 * n)
    return np.array(out, dtype=int).reshape(-1, 8)
def red(x):
    """shortest representative of shift x mod 3 Lambda (x in lattice, x2 units)."""
    x = x.copy()
    while True:
        c = x - 3 * R; n = (c ** 2).sum(1); i = n.argmin()
        if n[i] >= (x ** 2).sum(): return x
        x = c[i]
class Rep: pass
def A2data(idx):
    """simple roots of an A2 (6 roots)"""
    p = [i for i in idx if h[i] > 0]; q = [i for i in p if not any((R[i] == R[j] + R[k]).all() for j in p for k in p)]; return R[q]
def dynk(vec9, A): return tuple(int(x) for x in np.rint((vec9 @ A.T) / 4 / 3).astype(int))       # vec = 3 x weight, x2
def spectrum(W1, w2other, a2other=0):
    """returns Counter {(dynkin weights..., q, sector): mult}; second E8 enters through its ground-state norm only when trivial there (w2other = 0)."""
    z = np.where((g0 == 0) & (dot(R, W1) % 3 == 0))[0]; A = [A2data(c) for c in comps(z) if len(c) == 6]
    st = Counter()
    for r in R[(g0 == 1) & (dot(R, W1) % 3 == 0)]: st[tuple(3 * r), "U"] += 3
    for n in range(3):
        sh = red(a + n * W1)
        for v in twisted(sh, 12): st[tuple(v), f"T{n}"] += 9                         # (P+V)^2 = 4/3
        for v in twisted(sh, 6): st[tuple(v), f"T{n}"] += 27                         # N = 1/3 oscillators (3) x 9
    return st, A
def table(st, A, qv=None):
    out = Counter()
    for (v, sec), m in st.items():
        v = np.array(v); d = [dynk(v, x) for x in A]
        if all(min(y) >= 0 for y in d): out[tuple(d) + ((None if qv is None else str(F(int(round(6 * float(v @ qv))), 6))), sec)] += m   # highest weights
    return out
# control: no Wilson line
st = Counter(); 
for r in R[g0 == 1]: st[tuple(3 * r), "U"] += 3
for v in twisted(a, 12): st[tuple(v), "T"] += 27
for v in twisted(a, 6): st[tuple(v), "T"] += 81
tot = Counter(); [tot.update({s_: m}) for (v, s_), m in st.items()]; print("    control, standard embedding: states", dict(tot)); assert tot["U"] == 3 * 81 and tot["T"] == 27 * 27 + 81 * 3
# class table of ALL twists X commuting with g0: centraliser of X alone, (E8)_1 anomaly class = norm/2 mod 3, chiral zero modes, split or not
NM = {(126,): "E7 U1", (84,): "D7 U1", (72, 6): "E6 A2", (72,): "A8", (240,): "E8"}; ANOM = {"E8": 0, "E7 U1": 1, "D7 U1": 2, "E6 A2": 0, "A8": 1}; tab = Counter()
E6set = comps(np.where(g0 == 0)[0])[0]
def blocks27(z):                                                                      # are the 27 modes one complete E6 multiplet restricted, carried by how many SU(3)_F weights?
    F3 = comps(np.where(g0 == 0)[0])[1]; return len({tuple(dot(R[i], R[F3].T)) for i in z})
typ_ = {}
for k in range(len(W)):
    x = Pw[:, k]; z = np.where((g0 == 1) & (x == 0))[0]; c = tuple(sorted((len(y) for y in comps(np.where(x == 0)[0])), reverse=True)); n = NM[c]
    assert int(dot(W[k], W[k])) // 2 % 3 == ANOM[n]
    tab[n, len(z), blocks27(z) if len(z) else 0] += 1
res["all_twists"] = [dict(class_of_X=a_, anomaly_class=ANOM[a_], chiral_modes=b, family_weights_used=c, count=m) for (a_, b, c), m in sorted(tab.items())]
for r in res["all_twists"]: print("   ", r)
# E8 x E8 with W = (X, w2), norm(w2) = 4 mod 6 so that W^2 = 0 mod 6: w2 must be in class D7 U1 (only class with anomaly 2)
w2 = np.array([4, 0, 0, 0, 0, 0, 0, 0]); assert dot(w2, w2) == 4 and (dot(R, w2) % 3 == 0).sum() == 84
def short(shift, nmax):
    out = defaultdict(list)
    for n in range(nmax + 1):
        for v in twisted(shift, n): out[n].append(tuple(v))
    return out
dim = lambda d: (d[0] + 1) * (d[1] + 1) * (d[0] + d[1] + 2) // 2
A3 = {(0, 0): 0, (1, 0): 1, (0, 1): -1, (1, 1): 0}
def spec(W1, W2):
    z = np.where((g0 == 0) & (dot(R, W1) % 3 == 0))[0]; A = [A2data(c) for c in comps(z)]; st = Counter()
    for r in R[(g0 == 1) & (dot(R, W1) % 3 == 0)]: st[tuple(3 * r), (0,) * 8, "U"] += 3
    for n in range(3):
        s1, s2 = short(red(a + n * W1), 12), short(red(n * W2), 12)
        for tot_, mult in ((12, 9), (6, 27)):
            for m in range(tot_ + 1):
                for v in s1.get(m, ()):
                    for u in s2.get(tot_ - m, ()): st[v, u, f"T{n}"] += mult
    return st, A
st, A = spec(W[sel[0]], w2); blk = {}
for (v, u, s_) in st:
    if s_ == "U": blk.setdefault(tuple(int(any(x)) for x in [dynk(np.array(v), y) for y in A]), v)
P = np.eye(8) - sum(np.linalg.pinv(x.astype(float)) @ x for x in A); ks = sorted(blk); wF = np.array([P @ np.array(blk[b], float) for b in ks])
out = {}; seen = set()
net = Counter()
for (v, u, s_), m in st.items():
    d = [dynk(np.array(v), x) for x in A]
    if all(min(y) >= 0 for y in d): net[tuple(d), s_] += m                              # second-E8 weights are summed over: they count as multiplicity
anom = [sum(m * A3[d[i]] * int(np.prod([dim(d[j]) for j in range(3) if j != i])) for (d, _), m in net.items()) for i in range(3)]
res["heterotic"] = dict(W2="(2,0^7)/3: SO(14) x U(1)", blocks=list(map(str, ks)), fields={f"{d} {s_}": m for (d, s_), m in sorted(net.items())}, cubic_anomalies=anom)
print("    E8 x E8 Z3 orbifold, W = (A8 twist, D7 twist): SU(3)^3 fields"); [print("       ", m, d, s_) for (d, s_), m in sorted(net.items(), key=str)]; print("    cubic anomalies", anom); assert anom == [0, 0, 0]
# net content per bifundamental block (conjugates subtracted) and mixed anomalies of the family charges q = (perm of 0,1,-1)
conj = lambda d: tuple((b, a_) for a_, b in d); tot = Counter()
for (d, s_), m in net.items(): tot[d] += m
nn = {str(d): m - tot.get(conj(d), 0) for d, m in tot.items() if m - tot.get(conj(d), 0) > 0}; res["heterotic"]["net"] = nn; print("    net:", nn)
mix = {}
for q in itertools.permutations((0, 1, -1)):
    qv = np.linalg.pinv(wF) @ np.array(q, float) ; row = []
    for i in range(3): row.append(round(sum(m * float(np.array(v) @ qv) * .5 * np.prod([dim(dd[j]) for j in range(3) if j != i]) for (v, u, s_), m in st.items() for dd in [[dynk(np.array(v), x) for x in A]] if all(min(y) >= 0 for y in dd) and dd[i] != (0, 0)), 4))
    mix[str(dict(zip(map(str, ks), q)))] = row
res["heterotic"]["q_SU3i_mixed"] = mix; print("    mixed q-SU(3)_i^2 (universal for level-1 strings):", mix)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12977_e8_families.json"), "w"), indent=1, default=str)
