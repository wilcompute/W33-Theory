"""Pass 12905 (Claude track): Dimopoulos-Wilczek splitting with a singlet-driven 10' mass under NON-cyclic abelian groups Z_M x Z_N (gcd > 1),
 completing Pass 12904 (single Z_N <= 40, Z2 x Z_N <= 30). Same conditions as toe_pass12904_zn.py, imposed component-wise:
   16 16 10; Sigma^2, S^2, Sigma^2 S, S^3 (Sigma charge s with 2s = 0 in each factor, S neutral); 10 Sigma 10'; 10' X 10'; X driver;
   H driver Y (Hbar H)^n (n <= 6); neutrino 16 16 Hbar Hbar (Hbar H)^c X^e (c <= 3, e <= 2); 10 10 and 10 10' forbidden (in at least one factor);
   quality: Hbar Sigma^k H (Hbar H)^c X^e absent below dimension 11; BBN-safe Q + U decay operator; anomaly sum q T(R) = 0 mod M/2 (or M) and N/2
   (or N) per factor; 1 TeV <= mu <= 1e10 GeV.
 A Delta(27) (or any group) under which all these fields are one-dimensional representations reduces to its abelianisation; Delta(27)'s is
 Z3 x Z3, which is covered here. Fields in higher-dimensional representations are not covered.
 Control: the same pre-filters with the quality test WITHOUT X insertions.
usage: py -3 analysis/toe_pass12905_zmzn.py   (~5 min)"""
import itertools, json, math, os, time
from functools import lru_cache
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T0 = time.time(); res = {}
aG, MPl = 1e16, 2.4e18


def zero(q, MN): return q[0] % MN[0] == 0 and q[1] % MN[1] == 0
def add(*qs): return tuple(sum(c) for c in zip(*qs))
def mul(n, q): return tuple(n * c for c in q)
def red(q, MN): return (q[0] % MN[0], q[1] % MN[1])


def min_dim(MN, gens, base, bdim, kmin=0):
    best = 99
    for ns in itertools.product(*[range(0, g[2] + 1) for g in gens]):
        if kmin and ns[0] < kmin: continue
        d = bdim + sum(n * g[1] for n, g in zip(ns, gens))
        if d >= best: continue
        q = add(base, *[mul(n, g[0]) for n, g in zip(ns, gens)])
        if zero(q, MN): best = d
    return best


@lru_cache(maxsize=None)
def harm(MN, s, pH, x, withX=True):
    gens = ((s, 1, 4), (pH, 2, 8)) + (((x, 1, 10),) if withX else ())
    return min_dim(MN, gens, pH, 2, kmin=1)


@lru_cache(maxsize=None)
def dec(MN, s, b, pH, x):
    return min_dim(MN, ((s, 1, 8), (pH, 2, 6), (x, 1, 10)), b, 3)


pairs = [(M, N) for M in range(2, 13) for N in range(M, 13) if gcd(M, N) > 1]
sols = []; ctrl = {"pre": 0, "ge11_noX": 0, "max_noX": 0, "max_X": 0}; per = {}
for MN in pairs:
    M, N = MN; hm = (M // 2 if M % 2 == 0 else M, N // 2 if N % 2 == 0 else N)
    svals = [(a, b) for a in ({0, M // 2} if M % 2 == 0 else {0}) for b in ({0, N // 2} if N % 2 == 0 else {0}) if (a, b) != (0, 0)]
    G = [(a, b) for a in range(M) for b in range(N)]
    cnt = 0
    for s in svals:
        for q16 in G:
            q10 = red(mul(-2, q16), MN)
            if zero(mul(2, q10), MN): continue                                  # 10 10 forbidden
            q10p = red(add(mul(-1, q10), mul(-1, s)), MN)
            if zero(add(q10, q10p), MN): continue                              # 10 10' forbidden
            x = red(mul(-2, q10p), MN)
            for qh in G:
                for qhb in G:
                    pH = red(add(qh, qhb), MN)
                    if not any(zero(mul(n, pH), MN) for n in range(1, 7)): continue
                    if not any(zero(add(mul(2, q16), mul(2, qhb), mul(c, pH), mul(e, x)), MN) for c in range(4) for e in range(3)): continue
                    an = add(mul(6, q16), q10, q10p, mul(8, s), mul(2, qh), mul(2, qhb))
                    if an[0] % hm[0] or an[1] % hm[1]: continue
                    ctrl["pre"] += 1
                    h0 = harm(MN, s, pH, x, False); h1 = harm(MN, s, pH, x, True)
                    ctrl["max_noX"] = max(ctrl["max_noX"], h0); ctrl["max_X"] = max(ctrl["max_X"], h1); ctrl["ge11_noX"] += h0 >= 11
                    if h1 < 11: continue
                    dd = dec(MN, s, red(add(s, q16, qhb), MN), pH, x)
                    mm = aG * (aG / MPl) ** (dd - 3) if dd < 99 else 0.0
                    if not (1.7e-10 <= mm <= 300): continue
                    mus = [(e, c) for e in range(12) for c in range(6) if e + c > 0 and zero(add(mul(2, q10), mul(e, x), mul(c, pH)), MN)]
                    if not mus: continue
                    e_, c_ = min(mus, key=lambda t: t[0] + 2 * t[1]); mu = aG ** (e_ + 2 * c_) / MPl ** (e_ + 2 * c_ - 1)
                    if not (1e3 <= mu <= 1e10): continue
                    cnt += 1
                    sols.append(dict(group=f"Z{M}xZ{N}", s=s, q16=q16, q10=q10, q10p=q10p, x=x, qh=qh, qhb=qhb, harm=h1, decay_dim=dd, mu=mu))
    per[f"Z{M}xZ{N}"] = cnt
print(f"Z_M x Z_N with gcd > 1, M <= N <= 12 ({len(pairs)} groups): assignments passing everything: {len(sols)}")
print(f"control: {ctrl['pre']} assignments pass all non-quality conditions; without X insertions {ctrl['ge11_noX']} reach harmful dim >= 11 "
      f"(max {ctrl['max_noX']}); with X the max is {ctrl['max_X']}")
for o in sols[:5]: print("  ", o)
res = dict(groups=[f"Z{M}xZ{N}" for M, N in pairs], n_solutions=len(sols), per_group=per, control=ctrl, solutions=sols[:100],
           note="Delta(27) with all fields in 1-dim irreps reduces to Z3 x Z3 (included); higher-dimensional representations not covered")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12905_zmzn.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12905_zmzn.json ({time.time() - T0:.0f} s)")
