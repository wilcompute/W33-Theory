r"""Pass 12839 -- (3) mu-tau option + flavon texture: does it also force quasi-degenerate masses?
(2) fixed-point (space-group) Z3 Froggatt-Nielsen texture: Y_ij ~ c_ij eps^((-i-j-h) mod 3) -- any hierarchy?
(spark from parallel 7562eaf3e) can W(3,3)'s 40 points + 40 lines be partitioned into 10 disjoint apartments
(an apartment 2-factor = simultaneous flat continuations tiling the whole geometry)?  Exact cover, Algorithm X.
"""
import json, os, itertools, time
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
# ---------- (3) mu-tau texture: phi = (1, z, z*), a = 1, b real; m = diag(phi) + b E(phi); P m* P = m automatically
def M(phi, b):
    E = np.zeros((3, 3), dtype=complex)
    for i, j in itertools.permutations(range(3), 2): E[i, j] = phi[3 - i - j]
    return np.diag(phi) + b * E
def takagi(m):
    ev, U = np.linalg.eigh(m.conj().T @ m)
    D = U.T @ m @ U
    return U @ np.diag(np.exp(-0.5j * np.angle(np.diag(D)))), np.sqrt(np.abs(ev))
def obs(x, ordering):
    z = x[0] + 1j * x[1]; m = M(np.array([1, z, np.conj(z)]), x[2])
    U, mass = takagi(m)
    idx = np.argsort(mass); U, mass = U[:, idx], mass[idx]
    if ordering == "inverted": idx = [1, 2, 0]; U, mass = U[:, idx], mass[idx]
    s13 = abs(U[0, 2]) ** 2; c13 = 1 - s13
    s12 = abs(U[0, 1]) ** 2 / c13; s23 = abs(U[1, 2]) ** 2 / c13
    m2 = mass ** 2; dm21 = m2[1] - m2[0]; dm31 = m2[2] - m2[0]
    return s12, s13, s23, dm21 / abs(dm31) if dm31 != 0 else 9, mass, U, dm31
rng = np.random.default_rng(2)
mt = {}
for ordering in ("normal", "inverted"):
    best = None
    def chi(x):
        s12, s13, s23, r, mass, U, dm31 = obs(x, ordering)
        if (ordering == "normal") != (dm31 > 0): return 1e6
        return ((s12 - 0.3084) / 0.0069) ** 2 + ((s13 - 0.02195) / 0.0006) ** 2 + ((r - 0.0298) / 0.001) ** 2
    for _ in range(300):
        r0 = minimize(chi, rng.normal(scale=2, size=3), method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-10, fatol=1e-12))
        if best is None or r0.fun < best.fun: best = r0
    s12, s13, s23, r, mass, U, dm31 = obs(best.x, ordering)
    sc = np.sqrt(2.513e-3 / abs(dm31)); masses = mass * sc
    mbb = abs(np.sum(U[0, :] ** 2 * masses))
    mt[ordering] = dict(chi2_angles_ratio=float(best.fun), s23=float(s23), masses_eV=masses.tolist(), sum_m=float(masses.sum()), m_bb=float(mbb))
res["mu_tau_texture"] = mt
# ---------- (2) Z3 FN texture
fn = {}
for eps in (0.2, 0.05, 0.01):
    ratios = []
    for _ in range(3000):
        c = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        Y = np.array([[c[i, j] * eps ** ((-i - j) % 3) for j in range(3)] for i in range(3)])
        sv = np.sort(np.linalg.svd(Y, compute_uv=False))
        ratios.append((sv[0] / sv[2], sv[1] / sv[2]))
    ratios = np.array(ratios)
    fn[str(eps)] = dict(median_m1_m3=float(np.median(ratios[:, 0])), median_m2_m3=float(np.median(ratios[:, 1])))
res["z3_fixed_point_FN"] = fn
# ---------- apartment tiling (exact cover)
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
    for b in range(a + 1, 40):
        if coll[a][b]:
            L = frozenset([a, b] + [c for c in range(40) if c not in (a, b) and coll[a][c] and coll[b][c]])
            lines.add(L)
lines = sorted(lines, key=sorted); assert len(lines) == 40
lid = {L: i for i, L in enumerate(lines)}
def line_of(a, b): return lid[next(L for L in lines if a in L and b in L)]
aps = set()
for a in range(40):
    for b in range(40):
        if not coll[a][b]: continue
        for c in range(40):
            if c == a or not coll[b][c] or coll[a][c]: continue
            for d in range(40):
                if d in (a, b) or not coll[c][d] or not coll[d][a] or coll[b][d]: continue
                P = frozenset([a, b, c, d]); Ls = frozenset([line_of(a, b), line_of(b, c), line_of(c, d), line_of(d, a)])
                aps.add((P, Ls))
aps = list(aps); res["apartments"] = len(aps)
# Algorithm X
X = {("p", i): set() for i in range(40)}; X.update({("l", i): set() for i in range(40)})
Yrows = {}
for k, (P, Ls) in enumerate(aps):
    Yrows[k] = [("p", i) for i in P] + [("l", i) for i in Ls]
    for col in Yrows[k]: X[col].add(k)
def solve(X, Y, sol, out, limit, t0, tmax):
    if len(out) >= limit or time.time() - t0 > tmax: return
    if not X: out.append(list(sol)); return
    col = min(X, key=lambda c: len(X[c]))
    for r in list(X[col]):
        sol.append(r)
        cols = []
        for j in Y[r]:
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].remove(i)
            cols.append(X.pop(j))
        solve(X, Y, sol, out, limit, t0, tmax)
        for j in reversed(Y[r]):
            X[j] = cols.pop()
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].add(i)
        sol.pop()
        if len(out) >= limit or time.time() - t0 > tmax: return
out = []
t0 = time.time()
solve(X, Yrows, [], out, limit=2000, t0=t0, tmax=240)
res["apartment_tilings_found"] = len(out)
res["tiling_search_seconds"] = round(time.time() - t0, 1)
if out: res["example_tiling"] = [dict(points=sorted(aps[k][0]), lines=sorted(aps[k][1])) for k in out[0]]
print(json.dumps({k: v for k, v in res.items() if k != "example_tiling"}, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12839_mutau_texture_z3fn_tiling.json"), "w"), indent=1, default=float)
