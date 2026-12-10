r"""Pass 12840 -- three follow-ups.
(1) Type-I seesaw with N in 3bar of Delta(27): Dirac mass L.N.H is the singlet in 3 x 3bar (M_D ~ 1), M_R needs the
    flavon (3bar x 3bar has no singlet): M_R = A diag(phi) + B E(phi).  Light m_nu ~ M_R^{-1}: same CP-conserving
    3-parameter texture, but inverted.  Fit as in pass 12838; does it escape quasi-degeneracy / reach sum < 0.071 eV?
(2) Parallel panel model (7562eaf3e/62c398ffa): ground states = 2-factors of the W(3,3) incidence graph (160 flags);
    first off-diagonal move = flip of an alternating apartment octagon.  Is octagon-flip dynamics ergodic?
    CP-SAT search for a frozen 2-factor (no alternating apartment); random 2-factors; flippability of tilings;
    Knuth estimate of the number of apartment tilings.
(3) Wilson line on the family torus: fixed points get different gauge shifts -> residual subgroup of Delta(54) in the
    fixed-point representation; allowed cubic couplings; mass patterns with fixed-point / bulk Higgs.
"""
import json, os, itertools, time, random
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}

# ---------------- (1) seesaw: m_nu = inverse texture
def Mtex(phi, b):
    E = np.zeros((3, 3))
    for i, j in itertools.permutations(range(3), 2): E[i, j] = phi[3 - i - j]
    return np.diag(phi) + b * E
def observables(x, perm, ordering):
    phi = np.array([1.0, x[0], x[1]]); MR = Mtex(phi, x[2])
    if abs(np.linalg.det(MR)) < 1e-12: return None
    m = np.linalg.inv(MR)
    ev, O = np.linalg.eigh(m)
    idx = np.argsort(np.abs(ev)); ev, O = ev[idx], O[:, idx]
    if ordering == "inverted":
        idx = [1, 2, 0]; ev, O = ev[idx], O[:, idx]
    U = O[list(perm), :]
    s13 = U[0, 2] ** 2; c13 = 1 - s13
    s12 = U[0, 1] ** 2 / c13; s23 = U[1, 2] ** 2 / c13
    m2 = ev ** 2; dm21 = m2[1] - m2[0]; dm31 = m2[2] - m2[0]
    r = dm21 / abs(dm31) if abs(dm31) > 0 else 1e9
    return s12, s13, s23, r, ev, U, dm31
seesaw = {}
rng = np.random.default_rng(12840)
for dname, s23d in {"SK": (0.470, 0.015), "noSK": (0.561, 0.0135)}.items():
    for ordering in ("normal", "inverted"):
        best = None
        for perm in itertools.permutations(range(3)):
            def chi(x):
                o = observables(x, perm, ordering)
                if o is None: return 1e6
                s12, s13, s23, r, ev, U, dm31 = o
                if (ordering == "normal") != (dm31 > 0): return 1e6
                return ((s12 - 0.3084) / 0.0069) ** 2 + ((s13 - 0.02195) / 0.0006) ** 2 + \
                       ((s23 - s23d[0]) / s23d[1]) ** 2 + ((r - 0.0298) / 0.0010) ** 2
            for _ in range(60):
                r0 = minimize(chi, rng.normal(scale=2, size=3), method="Nelder-Mead",
                              options=dict(maxiter=4000, xatol=1e-10, fatol=1e-11))
                if best is None or r0.fun < best[0]: best = (r0.fun, r0.x, perm)
        chi2, x, perm = best
        s12, s13, s23, r, ev, U, dm31 = observables(x, perm, ordering)
        scale = np.sqrt(2.513e-3 / abs(dm31)); masses = np.abs(ev) * scale
        mbb = abs(np.sum(U[0, :] ** 2 * ev * scale))
        seesaw[f"{dname}_{ordering}"] = dict(chi2=float(chi2), params=[float(v) for v in x], perm=list(perm),
            s12=float(s12), s13=float(s13), s23=float(s23), r=float(r), masses_eV=[float(v) for v in masses],
            sum_m_eV=float(masses.sum()), m_bb_eV=float(mbb), lightest_over_heaviest=float(masses.min() / masses.max()))
        print("seesaw", dname, ordering, round(chi2, 2), [round(v, 4) for v in masses], "sum", round(masses.sum(), 4), "mbb", round(mbb, 4), flush=True)
# profile: minimal chi2 with sum m_nu < 0.071 eV (penalty), normal ordering, SK
def chi_sum(x, perm, s23d, cap):
    o = observables(x, perm, "normal")
    if o is None: return 1e6
    s12, s13, s23, r, ev, U, dm31 = o
    if dm31 <= 0: return 1e6
    c = ((s12 - 0.3084) / 0.0069) ** 2 + ((s13 - 0.02195) / 0.0006) ** 2 + ((s23 - s23d[0]) / s23d[1]) ** 2 + ((r - 0.0298) / 0.0010) ** 2
    S = (np.abs(ev) * np.sqrt(2.513e-3 / abs(dm31))).sum()
    return c + (max(0, S - cap) / 0.002) ** 2
prof = {}
for cap in (0.071, 0.064):
    b = 1e9
    for perm in itertools.permutations(range(3)):
        for _ in range(40):
            r0 = minimize(chi_sum, rng.normal(scale=2, size=3), args=(perm, (0.470, 0.015), cap), method="Nelder-Mead",
                          options=dict(maxiter=4000))
            b = min(b, r0.fun)
    prof[str(cap)] = float(b)
seesaw["min_chi2_with_sum_cap_SK_normal"] = prof
print("cap profile", prof, flush=True)
res["seesaw_inverse_texture"] = seesaw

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
def flippable(F):  # F: set of flag ids
    n = 0
    for cyc in octs:
        s = [e in F for e in cyc]
        if all(s[k] == (k % 2 == 0) for k in range(8)) or all(s[k] == (k % 2 == 1) for k in range(8)): n += 1
    return n
inc_p = [[fid[(p, l)] for l in range(40) if p in lines[l]] for p in range(40)]
inc_l = [[fid[(p, l)] for p in sorted(lines[l])] for l in range(40)]
from ortools.sat.python import cp_model
def solve_2factor(forbid_alt=True, objective=None, extra=None, seed=0, tmax=120):
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(160)]
    for grp in inc_p + inc_l: m.Add(sum(x[e] for e in grp) == 2)
    if forbid_alt:
        for cyc in octs:
            ev, od = cyc[0::2], cyc[1::2]
            m.AddBoolOr([x[e].Not() for e in ev] + [x[e] for e in od])
            m.AddBoolOr([x[e].Not() for e in od] + [x[e] for e in ev])
    if extra: extra(m, x)
    if objective is not None: m.Minimize(sum(int(objective[i]) * x[i] for i in range(160)))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tmax; s.parameters.random_seed = seed; s.parameters.num_workers = 8
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): return {i for i in range(160) if s.Value(x[i])}, s.StatusName(st)
    return None, s.StatusName(st)
def cycle_lengths(F):
    adj = {}
    for e in F:
        p, l = flags[e]; adj.setdefault(("p", p), []).append(("l", l)); adj.setdefault(("l", l), []).append(("p", p))
    seen, out = set(), []
    for v in adj:
        if v in seen: continue
        n, prev, cur = 0, None, v
        while True:
            seen.add(cur); n += 1
            nxt = [w for w in adj[cur] if w != prev]
            nxt = nxt[0] if prev is not None or len(nxt) else nxt[0]
            prev, cur = cur, nxt
            if cur == v: break
        out.append(n)
    return sorted(out)
t0 = time.time()
frozen, st = solve_2factor(True, seed=1)
pm = {"frozen_search_status": st, "frozen_search_seconds": round(time.time() - t0, 1)}
if frozen:
    assert all(sum(e in frozen for e in g) == 2 for g in inc_p + inc_l) and flippable(frozen) == 0
    pm["frozen_example_cycle_lengths"] = cycle_lengths(frozen)
    # several distinct frozen states and their cycle structures
    fz = [frozen]; structs = {}
    for sd in range(2, 14):
        w = np.random.default_rng(sd).integers(0, 1000, 160)
        F, _ = solve_2factor(True, objective=w, seed=sd, tmax=30)
        if F: fz.append(F)
    for F in fz: structs[str(cycle_lengths(F))] = structs.get(str(cycle_lengths(F)), 0) + 1
    pm["frozen_samples_cycle_structures"] = structs
    # frozen made only of octagons?  i.e. a frozen apartment tiling
    def only_oct(m, x):
        pass
print("frozen", pm, flush=True)
# random (unconstrained) 2-factors: number of flippable octagons, cycle structure
stats = []
for sd in range(40):
    w = np.random.default_rng(100 + sd).integers(0, 1000, 160)
    F, _ = solve_2factor(False, objective=w, seed=sd, tmax=20)
    stats.append((flippable(F), max(cycle_lengths(F)), len(cycle_lengths(F))))
stats = np.array(stats)
pm["random_2factors"] = dict(n=len(stats), flippable_min=int(stats[:, 0].min()), flippable_median=float(np.median(stats[:, 0])),
                             flippable_max=int(stats[:, 0].max()), longest_cycle_median=float(np.median(stats[:, 1])))
# tilings: flippability of an apartment tiling
til = json.load(open(os.path.join(ROOT, "data", "explore_pass12839_mutau_texture_z3fn_tiling.json")))["example_tiling"]
Ft = set()
for a in til:
    P, Ls = set(a["points"]), a["lines"]
    for l in Ls:
        for p in lines[l]:
            if p in P: Ft.add(fid[(p, l)])
assert len(Ft) == 80 and cycle_lengths(Ft) == [8] * 10
pm["tiling_flippable_octagons"] = flippable(Ft)
# is a tiling state itself frozen-reachable?  search a frozen state made only of octagons (all cycles length 8)
print("random/tiling", pm, flush=True)
# Knuth estimate of number of apartment tilings (random probing of the exact-cover tree, min-column heuristic)
ap_pts = []
for cyc in octs:
    P = frozenset(flags[e][0] for e in cyc); Ls = frozenset(flags[e][1] for e in cyc); ap_pts.append((P, Ls))
def probe(rnd):
    usedP, usedL, w = set(), set(), 1.0
    for _ in range(10):
        # column with fewest candidates
        best = None
        for kind, rng_ in (("p", range(40)), ("l", range(40))):
            for i in rng_:
                if (i in usedP) if kind == "p" else (i in usedL): continue
                cand = [k for k, (P, Ls) in enumerate(ap_pts) if (i in P if kind == "p" else i in Ls)
                        and not (P & usedP) and not (Ls & usedL)]
                if best is None or len(cand) < len(best): best = cand
                if not best: return 0.0
        k = rnd.choice(best); w *= len(best)
        usedP |= ap_pts[k][0]; usedL |= ap_pts[k][1]
    return w
rnd = random.Random(5); t0 = time.time(); samples = []
while time.time() - t0 < 240: samples.append(probe(rnd))
samples = np.array(samples)
pm["knuth_tiling_estimate"] = dict(probes=len(samples), mean=float(samples.mean()), stderr=float(samples.std() / np.sqrt(len(samples))),
                                    success_fraction=float((samples > 0).mean()))
print("knuth", pm["knuth_tiling_estimate"], flush=True)
res["panel_model_ergodicity"] = pm

# ---------------- (3) Wilson line: residual of Delta(54) in the fixed-point rep
w3 = np.exp(2j * np.pi / 3)
S = np.roll(np.eye(3), 1, axis=0); T = np.diag([1, w3, w3 ** 2]); R = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
def close(gens):
    G = [np.eye(3, dtype=complex)]
    keys = {tuple(np.round(G[0], 6).flatten())}
    frontier = list(G)
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                k = h @ g; kk = tuple(np.round(k, 6).flatten())
                if kk not in keys: keys.add(kk); G.append(k); new.append(k)
        frontier = new
    return G
D54 = close([S, T, R]); assert len(D54) == 54
# a Wilson line A on the family torus shifts the gauge embedding of fixed point n by n*A: elements permuting fixed points are broken
resid = [g for g in D54 if np.allclose(np.abs(g), np.eye(3))]
def invariants(G):
    cnt = 0; mons = []
    for ijk in itertools.product(range(3), repeat=3):  # L_i R_j H_k, all at fixed points
        ok = all(abs(g[ijk[0], ijk[0]] * g[ijk[1], ijk[1]] * g[ijk[2], ijk[2]] - 1) < 1e-9 for g in G)
        if ok: mons.append(ijk)
    return mons
mons = invariants(resid)
# orbits under full Delta(54) acting by permutation on labels (S: i->i+1, R: i->-i): number of independent couplings
def orbits(mons, perms):
    seen, orb = set(), 0
    for m_ in mons:
        if m_ in seen: continue
        orb += 1; stack = [m_]
        while stack:
            u = stack.pop()
            if u in seen: continue
            seen.add(u)
            for p in perms: stack.append(tuple(p(i) for i in u))
    return orb
n_d54 = orbits(mons, [lambda i: (i + 1) % 3, lambda i: (-i) % 3])
wl = dict(residual_order=len(resid), residual_abelian=True, allowed_LRH_monomials=len(mons),
          independent_couplings_Delta54=n_d54, independent_couplings_with_WL=len(mons))
# mass patterns: Higgs at fixed point 0 -> M_ij nonzero for i+j = 0 mod 3: (0,0) unsuppressed, (1,2),(2,1) instanton
rng = np.random.default_rng(7)
pat = {}
for eps in (0.1, 0.01):
    r_ = []
    for _ in range(4000):
        a = rng.normal() + 1j * rng.normal(); b1, b2 = [(rng.normal() + 1j * rng.normal()) * eps for _ in range(2)]
        M_ = np.array([[a, 0, 0], [0, 0, b1], [0, b2, 0]])
        sv = np.sort(np.linalg.svd(M_, compute_uv=False)); r_.append((sv[0] / sv[2], sv[1] / sv[2], sv[0] / sv[1]))
    r_ = np.array(r_)
    pat[str(eps)] = dict(median_m1_m3=float(np.median(r_[:, 0])), median_m2_m3=float(np.median(r_[:, 1])), median_m1_m2=float(np.median(r_[:, 2])))
wl["fixed_point_higgs_pattern"] = pat
# triplet Higgs vev symmetric with independent a_i (WL) and instanton b: M = diag(a_i) + eps * B (6 independent b_sigma)
r_ = []
for _ in range(4000):
    a = rng.normal(size=3) + 1j * rng.normal(size=3)
    B = np.zeros((3, 3), dtype=complex)
    for i, j in itertools.permutations(range(3), 2): B[i, j] = rng.normal() + 1j * rng.normal()
    sv = np.sort(np.linalg.svd(np.diag(a) + 0.05 * B, compute_uv=False)); r_.append((sv[0] / sv[2], sv[1] / sv[2]))
r_ = np.array(r_)
wl["symmetric_vev_WL_split"] = dict(median_m1_m3=float(np.median(r_[:, 0])), median_m2_m3=float(np.median(r_[:, 1])),
                                    frac_m1_m3_below_0p01=float((r_[:, 0] < 1e-2).mean()))
print("wilson", wl, flush=True)
res["wilson_line_residual"] = wl
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12840_seesaw_ergodicity_wilson.json"), "w"), indent=1, default=float)
print("done")
