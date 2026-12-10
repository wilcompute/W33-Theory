r"""Pass 12817b -- [VALIDATION FAILS for W != 0: non-integer theta^3 multiplicities and a nonzero SU(5) cubic anomaly; the simplified local-shift projection is incomplete -- a full space-group centralizer treatment (as in the Orbifolder, arXiv:1110.5229) is required. Do not use the W != 0 output.] Z6-II (G2 x SU3 x SO4) with order-2 Wilson lines W, W' in the SO(4) plane.
Fixed points of odd sectors in the SO(4) plane carry labels (n5, n6) in Z2^2 and local shifts V_f = kV + n5 W + n6 W'.
Projection by h = theta^l: V_h = lV + [l odd](n5 W + n6 W'); phase Delta_h = P.V_h - l r_sh.v - (1/2)(V_f.V_h - k l v^2).
Planes 1, 2 are handled by the trace chi_12(k, l) as in pass 12816.  In sectors where the SO(4) plane is fixed (k even, and
the untwisted sector) the translations e5, e6 act: require P.W, P.W' in Z.
Validation: (i) reduces to the 12816 benchmarks at W = 0; (ii) every non-abelian cubic anomaly of the resulting chiral
spectrum must vanish -- a non-trivial check of the projection phases.
"""
import itertools, json, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12816_zn_engine as e
from explore_pass12813_z3orbifold import ROOTS16, components, isint, E8, N2
v3 = np.array([1 / 6, 1 / 3, -1 / 2]); v = np.hstack([[0.0], v3]); N = 6
def frac(x): return x - math.floor(x + 1e-9)
def dc(k): return 0.5 * sum(t * (1 - t) for t in (frac(k * x) for x in v3))
def fix12(i, g):
    if i == 0: return {1: 1, 2: 3, 3: 4, 4: 3, 5: 1}[g]
    return 3
def chi12(k, l):
    if k % N == 0: return 1
    g = math.gcd(math.gcd(k, l % N), N); out = 1
    for i in (0, 1):
        if abs(frac(k * v3[i])) > 1e-9 and abs(frac(k * v3[i]) - 1) > 1e-9: out *= fix12(i, g)
    return out
def spectrum(V, W, W2):
    st = []
    for k in range(N):
        d = dc(k)
        rs = e.SP + k * v
        rs = rs[(np.abs(np.einsum("ij,ij->i", rs, rs) - (1 - 2 * d)) < 1e-6) & (np.abs(e.SP[:, 0] - 0.5) < 1e-6)]
        labels = [(a, b) for a in (0, 1) for b in (0, 1)] if k % 2 == 1 else [(0, 0)]
        for (n5, n6) in labels:
            Vf = k * V + n5 * W + n6 * W2
            Ps = e.left_solutions(Vf, 2 * (1 - d))
            for P in Ps:
                if k % 2 == 0 and not (isint(P @ W) and isint(P @ W2)): continue
                for r in rs:
                    tot = 0
                    for l in range(N):
                        Vh = l * V + ((n5 * W + n6 * W2) if l % 2 == 1 else 0)
                        ph = P @ Vh - l * (r @ v) - 0.5 * (Vf @ Vh - k * l * (v @ v))
                        tot += chi12(k, l) * np.exp(2j * np.pi * ph)
                    D = tot / N
                    Dm = int(round(D.real))
                    if abs(D - Dm) > 1e-6: raise ValueError(f"non-integer {D} k={k}")
                    if Dm: st.append((P, Dm, k, (n5, n6)))
    return st
def gauge(V, W, W2):
    msk = isint(ROOTS16 @ V) & isint(ROOTS16 @ W) & isint(ROOTS16 @ W2)
    return ROOTS16[msk]
def anomalies(st, g):
    comps = components(g); out = []
    rng = np.random.default_rng(1)
    for c in comps:
        rank = np.linalg.matrix_rank(c)
        if len(c) <= 2: continue
        Q = np.linalg.svd(c, full_matrices=False)[2][:rank]
        u = rng.normal(size=rank) @ Q
        A = sum(D * (u @ P) ** 3 for P, D, k, f in st)
        scale = sum(abs(D) * abs(u @ P) ** 3 for P, D, k, f in st) + 1e-12
        out.append(dict(roots=len(c), rank=int(rank), cubic_anomaly_rel=float(A / scale)))
    return out
def modular_ok(V, W, W2):
    vv = v @ v
    ok = isint(3 * (V @ V - vv))           # 6(V^2 - v^2)/2
    for X in (W, W2):
        ok &= isint(2 * (V @ X)) and isint(X @ X)          # order-2: 2 V.W in Z, 2 W^2 in 2Z
    ok &= isint(2 * (W @ W2))
    return bool(ok)
res = {}
V = np.zeros(16); V[:3] = [1 / 3, 1 / 2, 1 / 2]; V[8] = 1 / 3
z = np.zeros(16)
st0 = spectrum(V, z, z); g0 = gauge(V, z, z)
res["SO10_shift_noWL"] = dict(states=len(st0), anomalies=anomalies(st0, g0))
print("no WL anomalies:", res["SO10_shift_noWL"]["anomalies"])
# scan order-2 Wilson lines W = lambda/2 (one at a time) satisfying modular invariance; check anomalies and record gauge groups
cands = E8[(N2 > 0) & (N2 <= 4)] / 2.0
rng = np.random.default_rng(7)
picked = []
for t in range(4000):
    a = cands[rng.integers(len(cands))]; b = cands[rng.integers(len(cands))]
    W = np.hstack([a, b])
    if not modular_ok(V, W, z): continue
    g = gauge(V, W, z); comps = sorted(len(c) for c in components(g))
    if any(np.array_equal(comps, p["components"]) for p in picked): continue
    st = spectrum(V, W, z)
    an = anomalies(st, g)
    picked.append(dict(W=W.tolist(), components=comps, max_rel_anomaly=max((abs(x["cubic_anomaly_rel"]) for x in an), default=0.0)))
    print(picked[-1]["components"], "max |anomaly|", round(picked[-1]["max_rel_anomaly"], 6), flush=True)
    if len(picked) >= 8: break
res["order2_WL_scan"] = picked
res["all_anomaly_free"] = all(p["max_rel_anomaly"] < 1e-6 for p in picked)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12817_z6_wilson.json"), "w"), indent=1, default=float)
print("all anomaly free:", res["all_anomaly_free"])
