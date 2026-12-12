"""Pass 12908 (Claude track): the Dimopoulos-Wilczek / Goldstone-quality no-go on groups with three or four cyclic factors (outside Passes
 12904-12906): Z2 x Z2 x Z_N (N = 2, 4, 6, 8, 10, 12; N = 2 is Z2^3), Z2^4, Z3^3, Z2 x Z2 x Z3 x Z3. Conditions exactly as toe_pass12905_zmzn.py,
 imposed factor by factor (generic moduli tuple). Control: the same pre-filters with the quality test without X insertions.
usage: py -3 analysis/toe_pass12908_zk.py   (~5 min)"""
import itertools, json, math, os, time
from functools import lru_cache

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T0 = time.time()
aG, MPl = 1e16, 2.4e18


def run(MOD):
    k = len(MOD)
    zero = lambda q: all(c % m == 0 for c, m in zip(q, MOD))
    add = lambda *qs: tuple(sum(c) for c in zip(*qs))
    mul = lambda n, q: tuple(n * c for c in q)
    red = lambda q: tuple(c % m for c, m in zip(q, MOD))

    def min_dim(gens, base, bdim, kmin=0):
        best = 99
        for ns in itertools.product(*[range(g[2] + 1) for g in gens]):
            if kmin and ns[0] < kmin: continue
            d = bdim + sum(n * g[1] for n, g in zip(ns, gens))
            if d >= best: continue
            if zero(add(base, *[mul(n, g[0]) for n, g in zip(ns, gens)])): best = d
        return best

    @lru_cache(maxsize=None)
    def harm(s, pH, x, withX=True):
        return min_dim(((s, 1, 4), (pH, 2, 8)) + (((x, 1, 10),) if withX else ()), pH, 2, kmin=1)

    @lru_cache(maxsize=None)
    def dec(s, b, pH, x):
        return min_dim(((s, 1, 8), (pH, 2, 6), (x, 1, 10)), b, 3)

    halves = [[0, m // 2] if m % 2 == 0 else [0] for m in MOD]
    svals = [s for s in itertools.product(*halves) if any(s)]
    hm = [m // 2 if m % 2 == 0 else m for m in MOD]
    Gs = list(itertools.product(*[range(m) for m in MOD]))
    out = dict(pre=0, ge11_noX=0, max_noX=0, max_X=0, n=0)
    for s in svals:
        for q16 in Gs:
            q10 = red(mul(-2, q16))
            if zero(mul(2, q10)): continue
            q10p = red(add(mul(-1, q10), mul(-1, s)))
            if zero(add(q10, q10p)): continue
            x = red(mul(-2, q10p))
            for qh in Gs:
                for qhb in Gs:
                    pH = red(add(qh, qhb))
                    if not any(zero(mul(n, pH)) for n in range(1, 7)): continue
                    if not any(zero(add(mul(2, q16), mul(2, qhb), mul(c, pH), mul(e, x))) for c in range(4) for e in range(3)): continue
                    an = add(mul(6, q16), q10, q10p, mul(8, s), mul(2, qh), mul(2, qhb))
                    if any(a % h for a, h in zip(an, hm)): continue
                    out["pre"] += 1
                    h0, h1 = harm(s, pH, x, False), harm(s, pH, x, True)
                    out["max_noX"] = max(out["max_noX"], h0); out["max_X"] = max(out["max_X"], h1); out["ge11_noX"] += h0 >= 11
                    if h1 < 11: continue
                    dd = dec(s, red(add(s, q16, qhb)), pH, x); mm = aG * (aG / MPl) ** (dd - 3) if dd < 99 else 0.0
                    if not (1.7e-10 <= mm <= 300): continue
                    mus = [(e, c) for e in range(12) for c in range(6) if e + c > 0 and zero(add(mul(2, q10), mul(e, x), mul(c, pH)))]
                    if not mus: continue
                    e_, c_ = min(mus, key=lambda t: t[0] + 2 * t[1]); mu = aG ** (e_ + 2 * c_) / MPl ** (e_ + 2 * c_ - 1)
                    if 1e3 <= mu <= 1e10: out["n"] += 1
    return out


groups = [(2, 2, N) for N in (2, 4, 6, 8, 10, 12)] + [(2, 2, 2, 2), (3, 3, 3), (2, 2, 3, 3)]
res = {}
for MOD in groups:
    o = run(MOD); lab = "x".join(f"Z{m}" for m in MOD); res[lab] = o
    print(f"{lab:16s}: pass all {o['n']}; control: {o['pre']} pre-filtered, {o['ge11_noX']} reach dim >= 11 without X (max {o['max_noX']}), "
          f"max with X {o['max_X']}  ({time.time() - T0:.0f} s)", flush=True)
json.dump(dict(groups=res, total_passing=sum(o["n"] for o in res.values())), open(os.path.join(ROOT, "data", "toe_pass12908_zk.json"), "w"), indent=1)
print("wrote data/toe_pass12908_zk.json")
