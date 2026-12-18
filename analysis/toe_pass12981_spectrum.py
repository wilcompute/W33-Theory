"""Pass 12981, part 1: matter at the fixed points of (X x T^2)/(Z3 x Z3) for the explicit bundles of Pass 12980.
Sectors with fixed points: sigma (one T^2 point E6-symmetric: 6 curves + 9 points of X), sigma tau and sigma tau^2 (3 points of X each).
Massless condition for lambda = P + V_vis + V_hid:  isolated point 12/9 (N = 0) or 6/9 (N = 1/3, 3 oscillators);  curve 14/9, 8/9 (N = 1/3), 2/9 (N = 2/3).
 (A) which E6 (or SU(3)^3) representations appear, for every local type.   (B) check: cubic anomaly of the hidden SU(4), summed over bulk, curves and points, with the curve
 chirality = degree of the line bundle L^lambda N^(...); four orientation signs are unknown a priori and must come out the SAME for all test pairs."""
import itertools, json, math, os, io, contextlib
from collections import Counter, defaultdict
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
# --- Pass 12980 machinery (j-shift 1)
src = open(os.path.join(ROOT, "analysis", "toe_pass12980_k3.py"), encoding="utf-8").read().replace("for s in (1, 0):", "for s in (1,):").rsplit("json.dump", 1)[0]
K = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()): exec(src, K)
idx, T, shells, store, lef, SG, decomp = (K[k] for k in ("idx", "T", "shells", "store", "lefschetz", "SG", "decomp")); inv = np.argsort(T)
# --- E8 (coordinates x2)
R = []
for i, j in itertools.combinations(range(8), 2):
    for a, b in itertools.product((2, -2), repeat=2): v = [0] * 8; v[i], v[j] = a, b; R.append(v)
R = np.array(R + [list(x) for x in itertools.product((1, -1), repeat=8) if np.prod(x) == 1])
cache = {}
def coset(V3, nmax=14):
    """V3 = 3V in E8 (x2).  All 3(P + V) (x2) with (P+V)^2 = n/9, n <= nmax, keyed by n."""
    key = tuple(int(x) for x in V3)
    if key in cache: return cache[key]
    x = np.array(key)
    while True:                                                                      # shortest representative
        c = x - 3 * R; n = (c ** 2).sum(1); i = n.argmin()
        if n[i] >= (x ** 2).sum(): break
        x = c[i]
    out = defaultdict(list)
    for p in (0, 1):
        rg = [[y for y in range(-6, 7) if y % 2 == p and (3 * y + int(x[i])) ** 2 <= 4 * nmax] for i in range(8)]
        def go(i, v, s):
            if i == 8:
                if sum(v) % 4 == 0 and s % 4 == 0: out[s // 4].append([3 * a + int(b) for a, b in zip(v, x)])
                return
            for y in rg[i]:
                t = s + (3 * y + int(x[i])) ** 2
                if t <= 4 * nmax: go(i + 1, v + [y], t)
        go(0, [], 0)
    cache[key] = {n: np.array(v) for n, v in out.items()}; return cache[key]
def su3(ch):
    """3V (x2) of diag(w^c1, w^c2, w^c3) on (L1, L2, L3), c1+c2+c3 = 0 mod 3"""
    c = list(ch); c[2] -= sum(c); assert (ch[0] + ch[1] + ch[2]) % 3 == 0; return np.array([2 * x for x in c] + [0] * 5)
# --- (A) visible representations by local type
a, b = np.array([2, -2] + [0] * 6), np.array([0, 2, -2] + [0] * 5); r6 = R[(R @ a == 0) & (R @ b == 0)]; assert len(r6) == 72
def e6dim(vs):
    """dimension content: number of states charged under E6"""
    return int(sum(1 for v in vs if (r6 @ v).any())), len(vs)
types = {"trivial": (0, 0, 0), "centre w": (1, 1, 1), "centre w^2": (2, 2, 2), "regular": (0, 1, 2)}
res["visible_content"] = {t: {n: e6dim(v) for n, v in sorted(coset(su3(c)).items())} for t, c in types.items()}
print("(A) visible states by norm (x9): (charged under E6, total)"); [print("   ", t, v) for t, v in res["visible_content"].items()]
# hidden flat twists: S, H in E6_h, norm 4 mod 6, orthogonal mod 3
B = None; gen = r6 @ np.array([1000.1, 301.7, 97.3, 31.9, 11.3, 3.77, 1.31, .41]); pos = r6[gen > 0]; sums = {tuple(x + y) for x in pos for y in pos if x @ y == -4}; B = np.array([x for x in pos if tuple(x) not in sums])
W = np.array(list(itertools.product(range(3), repeat=6))) @ B; four = W[((W ** 2).sum(1) // 4) % 6 == 4]
rng = np.random.default_rng(3); SH = []
while len(SH) < 4:
    s, h = four[rng.integers(len(four))], four[rng.integers(len(four))]
    if (s @ h // 4) % 3 == 0 and ((s + h) @ (s + h) // 4) % 3 == 2: SH.append((s, h))
def local(k):
    ds = [np.array(k), np.array(k)[inv], np.array(k)[inv][inv]]; cs = []
    for m, x in enumerate(ds): t, ch, pts = lef(x, SG); off = ch[("F", m % 3)]; cs.append((ch, pts, off))
    return ds, [{q: (c[0][q] - c[2]) % 3 for q in c[0]} for c in cs], [{q: (c[1][q] - c[2]) % 3 for q in c[1]} for c in cs]
def pairs(n, seed):
    r = np.random.default_rng(seed); V = [x[0] for x in store[10]]; Hk = list(shells[6]); out = []
    while len(out) < n:
        k, q = V[r.integers(len(V))], Hk[r.integers(len(Hk))]; (_d, cv, pv), (_e, ch, ph) = local(k), local(q); tp = lambda c, x: 2 * (len({d[x] for d in c}) == 3)
        if all(sum(int(a[x]) * int(b[idx[x]]) for c, d in ((cv, _d), (ch, _e)) for a, b in zip(c, d)) % 3 == 2 for x in cv[0]) and all(tp(cv, x) + tp(ch, x) == 4 for x in cv[0]) and all(tp(pv, x) + tp(ph, x) == 2 for x in pv[0]): out.append((k, q))
    return out
P = pairs(8, 1); mult = Counter(); fam = Counter()
def cub(S, H):
    z = [i for i, r in enumerate(r6) if (r @ S // 4) % 3 == 0 and (r @ H // 4) % 3 == 0]; g = r6[z]; assert len(g) == 12
    gp = g[g @ np.array([1000.1, 301.7, 97.3, 31.9, 11.3, 3.77, 1.31, .41]) > 0]; s2 = {tuple(x + y) for x in gp for y in gp if x @ y == -4}; si = np.array([x for x in gp if tuple(x) not in s2]); ends = [i for i in range(3) if (si @ si[i] == -4).sum() == 1]
    return np.linalg.pinv(si.astype(float) / 4) @ np.eye(3)[ends[0]]                  # h with h.alpha_end = 1, others 0 ; pairing <v,h> = v.h for v in x2 units
tw27 = r6  # placeholder
w27 = None; full = R[[i for i in range(240) if (R[i] @ a, R[i] @ b) != (0, 0)]]
def terms(k, q, S, H):
    """anomaly pieces; signs to be fitted"""
    h = cub(S, H); g = lambda v: ((v @ h) ** 3).sum() if len(v) else 0.; out = {}
    (dv, cv, pv), (dh, ch, ph) = local(k), local(q); c = decomp(lef(np.array(q), SG)[0], 1).index(1)
    c = c                                                                             # sigma character on H^1(L'), F_0 normalised to 0
    for f in (1, -1):
        s = g(r6[((r6 @ S // 4 + f) % 3 == 0) & ((r6 @ H // 4) % 3 == 0)])
        mu = R[((R @ a) == 4) & ((R @ b) == 0)]; mu = mu - 0                         # (27 or 27bar, highest SU(3) weight): one E6 multiplet
        x = (mu @ S // 4) % 3 if (mu @ S % 4 == 0).all() else None
        s += g(mu[(x + c) % 3 == 0]) - g(mu[(x + c + f) % 3 == 0]); out["bulk", f] = s
    for n in (1, 2):                                                                  # sigma tau^n: regular x colour centre (9 visible states at 8/9)
        hid = coset(su3((0, 1, 2)) + S + n * H); out.setdefault("pts", 0.); out["pts"] += 3 * 9 * g(hid.get(4, np.zeros((0, 8)))) / 27; mult[n, len(hid.get(4, []))] += 1
    for p in pv[0]:
        vis, hid = coset(su3([d[p] for d in pv])), coset(su3([d[p] for d in ph]) + S)
        for nv, vv in vis.items():
            for tot, m in ((12, 1), (6, 3)):
                if tot - nv in hid: out["pts"] += m * len(vv) * g(hid[tot - nv]) / 27; fam[e6dim(vv)[0] > 0] += 1
    for s in (1, -1):
        for e3 in (1, -1):
            tt = 0.; good = True
            for x in cv[0]:
                vis, hid = coset(su3([d[x] for d in cv])), coset(su3([d[x] for d in ch]) + S); D = np.array([d[idx[x]] for d in dv]), np.array([d[idx[x]] for d in dh])
                for nv, vv in vis.items():
                    for N, osc in ((14, (0,)), (8, (s, 0)), (2, (2 * s, s, 0, -s, 0))):
                        if N - nv not in hid: continue
                        fam["curve 27", e6dim(vv)[0] > 0] += 1
                        for lv in vv:
                            for lh in hid[N - nv]:
                                d0 = F(int(lv[:3] @ D[0] + lh[:3] @ D[1]), 6) + F(e3, 3)
                                for o in osc:
                                    dg = d0 - 2 * o
                                    if dg.denominator != 1: good = False
                                    tt += float(dg) * (lh @ h) ** 3 / 27
            out["curve", s, e3] = tt if good else None
    return out
rows = [terms(k, q, *SH[i % len(SH)]) for i, (k, q) in enumerate(P)]
fits = []
for f, e2, ec, s, e3 in itertools.product((1, -1), repeat=5):
    if any(r["curve", s, e3] is None for r in rows): continue
    z = [r["bulk", f] + e2 * r["pts"] + ec * r["curve", s, e3] for r in rows]; fits.append((max(map(abs, z)), dict(f=f, points=e2, curves=ec, osc=s, e3=e3), [round(x, 3) for x in z]))
fits.sort(key=lambda t: t[0]); print("(B) integrality of curve degrees selects e3 in", sorted({x[1]["e3"] for x in fits})); [print("   max |SU(4)^3 anomaly| over 8 pairs:", round(x[0], 4), x[1], x[2]) for x in fits[:4]]
print("    bulk / points / curve pieces, first pair:", {str(k): v for k, v in rows[0].items()})
print("(A) states charged under E6 in sector sigma: points", dict((str(k), v) for k, v in fam.items())); print("    hidden multiplicity of the visible 9 at sigma tau^n:", dict(mult))
res["fit"] = [dict(max_abs=x[0], signs=x[1]) for x in fits[:4]]; res["E6_charged_twisted_states"] = {str(k): v for k, v in fam.items()}; res["nine_multiplicity"] = {str(k): v for k, v in mult.items()}
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12981_spectrum.json"), "w"), indent=1, default=str)
