r"""Pass 12841 -- three follow-ups.
(1) Two-flavon CP-conserving seesaw: L, N in 3 of Delta(27); M_D = diag(phi) + b E(phi), M_R = diag(chi) + B E(chi)
    (independent flavons), m_nu = M_D M_R^{-1} M_D^T (real).  6 parameters, 4 observables.  Best fit and profile
    under sum m_nu < 0.071 eV (thawing DE bound).  Also: single-flavon direct texture already had phi free (pass 12838).
(2) Instanton areas: families on fixed points of TWO Z3 tori (T6/Z3xZ3-like), Higgs at (0,0).  Per torus: coupling
    allowed iff the three fixed points are all equal (weight 1) or all distinct (weight eps_t = e^{-A_t}).
    Enumerate all placements of 3 L and 3 R (multisets of the 9 fixed-point pairs); classify the generic mass pattern
    (exponents of eps2, eps3 in m1, m2, m3) -- can geometry give three levels?  Fit to up-quark/charged-lepton ratios.
(3) Panel-model ergodicity: annealed octagon-flip walks between random 2-factors; exact count of apartment tilings
    by memoised exact cover.
"""
import json, os, itertools, time, random
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
def Mtex(phi, b):
    E = np.zeros((3, 3))
    for i, j in itertools.permutations(range(3), 2): E[i, j] = phi[3 - i - j]
    return np.diag(phi) + b * E
def obs(x, perm):
    MD = Mtex(np.array([1.0, x[0], x[1]]), x[2]); MR = Mtex(np.array([1.0, x[3], x[4]]), x[5])
    if abs(np.linalg.det(MR)) < 1e-10: return None
    m = MD @ np.linalg.inv(MR) @ MD.T; m = (m + m.T) / 2
    ev, O = np.linalg.eigh(m); idx = np.argsort(np.abs(ev)); ev, O = ev[idx], O[:, idx]
    U = O[list(perm), :]
    s13 = U[0, 2] ** 2; c13 = 1 - s13; s12 = U[0, 1] ** 2 / c13; s23 = U[1, 2] ** 2 / c13
    m2 = ev ** 2; dm21 = m2[1] - m2[0]; dm31 = m2[2] - m2[0]
    if dm31 <= 0: return None
    scale = np.sqrt(2.513e-3 / dm31); masses = np.abs(ev) * scale
    return s12, s13, s23, dm21 / dm31, masses, abs(np.sum(U[0, :] ** 2 * ev * scale))
def chi(x, perm, cap):
    o = obs(x, perm)
    if o is None: return 1e6
    s12, s13, s23, r, masses, mbb = o
    c = ((s12 - 0.3084) / 0.0069) ** 2 + ((s13 - 0.02195) / 0.0006) ** 2 + ((s23 - 0.470) / 0.015) ** 2 + ((r - 0.0298) / 0.0010) ** 2
    if cap: c += (max(0, masses.sum() - cap) / 0.002) ** 2
    return c
rng = np.random.default_rng(12841)
two = {}
for cap in (None, 0.071, 0.064):
    best = None
    for perm in itertools.permutations(range(3)):
        for _ in range(50):
            r0 = minimize(chi, rng.normal(scale=2, size=6), args=(perm, cap), method="Nelder-Mead",
                          options=dict(maxiter=20000, maxfev=20000, xatol=1e-10, fatol=1e-12))
            if best is None or r0.fun < best[0]: best = (r0.fun, r0.x, perm)
    s12, s13, s23, r, masses, mbb = obs(best[1], best[2])
    two[str(cap)] = dict(chi2=float(best[0]), masses_eV=[float(v) for v in masses], sum_m_eV=float(masses.sum()), m_bb_eV=float(mbb),
                         s12=float(s12), s13=float(s13), s23=float(s23), r=float(r), params=[float(v) for v in best[1]])
    print("twoflavon cap", cap, round(best[0], 3), [round(v, 4) for v in masses], round(masses.sum(), 4), "mbb", round(mbb, 4), flush=True)
res["two_flavon_seesaw"] = two

# ---------- (2) instanton areas on two tori
fp = [(a, b) for a in range(3) for b in range(3)]
def w(t, x, u):  # torus coupling of L at x, R at u, H at 0 -> exponent of eps_t (0/1) or None
    if x == u == 0: return 0
    if {x, u} == {1, 2}: return 1
    return None
def emat(L, R):
    E = np.full((3, 3, 2), -1, dtype=int)
    for i in range(3):
        for j in range(3):
            a = w(0, L[i][0], R[j][0]); b = w(1, L[i][1], R[j][1])
            if a is not None and b is not None: E[i, j] = (a, b)
    return E
multis = list(itertools.combinations_with_replacement(range(9), 3))
patterns = {}
e2, e3 = 0.05, 0.002   # generic small values with incommensurate logs
rng2 = np.random.default_rng(3)
C = rng2.normal(size=(3, 3)) + 1j * rng2.normal(size=(3, 3))
for Lm in multis:
    for Rm in multis:
        L = [fp[k] for k in Lm]; R = [fp[k] for k in Rm]
        E = emat(L, R)
        M = np.where(E[:, :, 0] >= 0, C * e2 ** np.maximum(E[:, :, 0], 0) * e3 ** np.maximum(E[:, :, 1], 0), 0)
        sv = np.sort(np.linalg.svd(M, compute_uv=False))[::-1]
        if sv[2] < 1e-14: continue
        # identify exponents (p2, p3) for each singular value: log sv = p2 log e2 + p3 log e3 (+O(1))
        ex = []
        for s in sv:
            bestp = min(((p2, p3) for p2 in range(4) for p3 in range(4)),
                        key=lambda p: abs(np.log(s) - p[0] * np.log(e2) - p[1] * np.log(e3)))
            ex.append(bestp)
        key = str(ex)
        if key not in patterns: patterns[key] = dict(count=0, example=dict(L=L, R=R))
        patterns[key]["count"] += 1
three_level = {k: v for k, v in patterns.items() if len(set(eval(k))) == 3}
res["two_torus_instantons"] = dict(n_placements_full_rank=sum(v["count"] for v in patterns.values()),
                                   patterns={k: v["count"] for k, v in patterns.items()},
                                   three_level_patterns={k: dict(count=v["count"], example=v["example"]) for k, v in three_level.items()})
print("two-torus patterns", {k: v["count"] for k, v in patterns.items()}, flush=True)
# fit three-level patterns to observed ratios (at ~M_GUT, approx): up (m_u/m_t, m_c/m_t) = (5e-6, 2.5e-3),
# down (1e-3, 1.8e-2), leptons (2.8e-4, 5.9e-2).  For pattern exponents, solve log ratios for (A2, A3) least squares.
obsr = dict(up=(5e-6, 2.5e-3), down=(1.1e-3, 1.8e-2), lepton=(2.8e-4, 5.9e-2))
fits = {}
for k in three_level:
    ex = eval(k); top = ex[0]
    rows = [(ex[2][0] - top[0], ex[2][1] - top[1]), (ex[1][0] - top[0], ex[1][1] - top[1])]
    A = np.array(rows, dtype=float)
    for name, (r1, r2) in obsr.items():
        y = -np.log([r1, r2])
        sol, *_ = np.linalg.lstsq(A, y, rcond=None)
        pred = np.exp(-A @ sol)
        fits.setdefault(k, {})[name] = dict(A2=float(sol[0]), A3=float(sol[1]), pred=[float(v) for v in pred])
res["two_torus_instantons"]["area_fits"] = fits
print("fits", json.dumps(fits)[:1500], flush=True)
# ---------------- (2) W(3,3) incidence graph, apartments, 2-factors
pts = []
for v in itertools.product(range(3), repeat=4):
    if any(v):
        f = next(x for x in v if x); inv = 1 if f == 1 else 2
        w = tuple((x * inv) % 3 for x in v)
        if w not in pts: pts.append(w)
om = lambda x, y: (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % 3
coll = [[i != j and om(pts[i], pts[j]) == 0 for j in range(40)] for i in range(40)]
lines = set()
for a in range(40):
    for b_ in range(a + 1, 40):
        if coll[a][b_]:
            lines.add(frozenset([a, b_] + [c for c in range(40) if c not in (a, b_) and coll[a][c] and coll[b_][c]]))
lines = sorted(lines, key=sorted); assert len(lines) == 40
lid = {L: i for i, L in enumerate(lines)}
def line_of(a, b_): return lid[next(L for L in lines if a in L and b_ in L)]
flags = [(p, l) for l, L in enumerate(lines) for p in sorted(L)]; assert len(flags) == 160
fid = {f: i for i, f in enumerate(flags)}
octs = {}
for a in range(40):
    for b_ in range(40):
        if not coll[a][b_]: continue
        for c in range(40):
            if c == a or not coll[b_][c] or coll[a][c]: continue
            for d in range(40):
                if d in (a, b_) or not coll[c][d] or not coll[d][a] or coll[b_][d]: continue
                Lab, Lbc, Lcd, Lda = line_of(a, b_), line_of(b_, c), line_of(c, d), line_of(d, a)
                cyc = [fid[(a, Lab)], fid[(b_, Lab)], fid[(b_, Lbc)], fid[(c, Lbc)], fid[(c, Lcd)], fid[(d, Lcd)], fid[(d, Lda)], fid[(a, Lda)]]
                key = frozenset(cyc)
                if key not in octs: octs[key] = cyc
octs = list(octs.values()); assert len(octs) == 1620
inc = [[fid[(p, l)] for l in range(40) if p in lines[l]] for p in range(40)] + [[fid[(p, l)] for p in sorted(lines[l])] for l in range(40)]
oct_of_edge = [[] for _ in range(160)]
for k, cyc in enumerate(octs):
    for e in cyc: oct_of_edge[e].append(k)
from ortools.sat.python import cp_model
def random_2factor(seed):
    m = cp_model.CpModel(); x = [m.NewBoolVar("") for _ in range(160)]
    for g in inc: m.Add(sum(x[e] for e in g) == 2)
    wv = np.random.default_rng(seed).integers(0, 1000, 160)
    m.Minimize(sum(int(wv[i]) * x[i] for i in range(160)))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 10; s.parameters.random_seed = seed
    s.Solve(m); return np.array([s.Value(v) for v in x], dtype=bool)
def alt(F, cyc):
    s = F[cyc]
    return (s[0::2].all() and not s[1::2].any()) or (s[1::2].all() and not s[0::2].any())
def connect(F, G, rnd, maxsteps=200000):
    F = F.copy(); d = int((F != G).sum()); T = 2.0
    for step in range(maxsteps):
        if d == 0: return step
        cand = [k for k in range(len(octs)) if alt(F, octs[k])] if step % 1 == 0 else None
        k = rnd.choice(cand); cyc = octs[k]
        dd = int(sum((not F[e]) == G[e] for e in cyc) - sum(F[e] == G[e] for e in cyc))  # change in distance after flip... recomputed below
        newF = F.copy(); newF[cyc] = ~newF[cyc]; nd = int((newF != G).sum())
        if nd <= d or rnd.random() < np.exp(-(nd - d) / T):
            F, d = newF, nd
        T = max(0.3, T * 0.9995)
    return None
rnd = random.Random(1); conn = []
t0 = time.time()
for pair in range(12):
    F = random_2factor(1000 + 2 * pair); G = random_2factor(1001 + 2 * pair)
    d0 = int((F != G).sum())
    st = connect(F, G, rnd, maxsteps=60000)
    conn.append(dict(initial_distance=d0, steps=st))
    print("connect", pair, d0, st, round(time.time() - t0, 1), flush=True)
res["octagon_connectivity"] = dict(pairs=conn, connected=sum(c["steps"] is not None for c in conn), total=len(conn))
# exact tiling count: memoised exact cover, choose lowest uncovered point
apP = [sum(1 << flags[e][0] for e in cyc[0::2]) for cyc in octs]  # cyc[0::2] flags have points a,b,c,d each once? use set
apP = []; apL = []
for cyc in octs:
    P = {flags[e][0] for e in cyc}; Ls = {flags[e][1] for e in cyc}
    apP.append(sum(1 << p for p in P)); apL.append(sum(1 << l for l in Ls))
by_pt = [[k for k in range(len(octs)) if apP[k] >> p & 1] for p in range(40)]
import sys; sys.setrecursionlimit(10000)
from functools import lru_cache
FULL = (1 << 40) - 1
@lru_cache(maxsize=None)
def count(Pm, Lm):
    if Pm == FULL: return 1 if Lm == FULL else 0
    p = (~Pm & -~Pm).bit_length() - 1
    tot = 0
    for k in by_pt[p]:
        if apP[k] & Pm or apL[k] & Lm: continue
        tot += count(Pm | apP[k], Lm | apL[k])
    return tot
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12841_twoflavon_instanton_connectivity.json"), "w"), indent=1, default=float)
if os.environ.get("SKIP_TILING"): print("done"); raise SystemExit
t0 = time.time(); ntil = count(0, 0)
res["apartment_tilings_exact"] = dict(count=ntil, seconds=round(time.time() - t0, 1), memo_states=count.cache_info().currsize,
                                      count_over_Sp43_order=ntil / 51840)
print("tilings", res["apartment_tilings_exact"], flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12841_twoflavon_instanton_connectivity.json"), "w"), indent=1, default=float)
print("done")
