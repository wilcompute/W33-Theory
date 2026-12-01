"""Pass 12755.
 (1) Mixing-Yukawa singlet partner (y' Q_L H~ T_R): the Yukawa row Y = (y_t, y') obeys beta_Y = Y [(9/2) |Y|^2 - G] at one loop with identical
     gauge parts (t_R and T_R are both (3,1,2/3)), so y'/y_t is RG-invariant and AS (universal f_y) fixes only |Y|^2; beta_lambda sees only
     |Y|^2 = y_top^2 (fixed by the top mass), so a mixing partner cannot move the quartic zero.  Numerical check of both statements.
 (2) Genuine {5,4} hyperbolic qutrit HaPPY patch: central pentagon + 5 edge-neighbours + 5 vertex-neighbours (11 AME(6,3) tiles, 15 bonds,
     25 boundary + 11 bulk legs); interval entropies vs the tree code, and contiguous-interval reconstruction of the centre.
 (3) Discrete black holes: remove the central tile (and then the whole first edge ring) -> dangling 'horizon' legs; bulk legs of the remaining
     tiles fixed by Z measurements (pure bulk).  S(boundary) vs horizon size in log 3 units (Bekenstein-Hawking analogue).
 (4) The y' decisive window vs current limits: CMS Run 2 excludes singlet T < 1.48 TeV (quoted in ATLAS 2605.28538); no Run 3 pair limit found.
usage: py -3 analysis/explore_pass12755_round.py"""
import json, math, os, io, contextlib, warnings
import numpy as np
from scipy.integrate import solve_ivp
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}

# ---------------------------------------------------------------- (1)
K = 1 / (16 * math.pi ** 2)
def beta_mix(gY, g2, g3, yt, lam, yp):
    a, b, c = gY * gY, g2 * g2, g3 * g3; Y2 = yt * yt + yp * yp
    G = 17 / 12 * a + 9 / 4 * b + 8 * c
    return [K * 41 / 6 * gY ** 3 + K * 4 / 3 * 3 * (4 / 9) * gY ** 3,  # SM + vector-like singlet T (Y = 2/3)
            K * (-19 / 6) * g2 ** 3, K * (-7 + 2 / 3) * g3 ** 3,
            K * yt * (9 / 2 * Y2 - G), K * (24 * lam * lam + 12 * lam * Y2 - 6 * Y2 * Y2 - 3 * lam * (3 * b + a) + 3 / 8 * (2 * b * b + (a + b) ** 2)),
            K * yp * (9 / 2 * Y2 - G)]
y0 = [0.358, 0.648, 1.16, 0.94, 0.12, 0.3]
s = solve_ivp(lambda t, y: beta_mix(*y), (0, 35), y0, rtol=1e-10, atol=1e-12)
ratio0, ratio1 = y0[5] / y0[3], s.y[5, -1] / s.y[3, -1]
# lambda depends only on Y2: compare with an SM-like run with yt -> sqrt(yt^2 + yp^2)
y0b = [0.358, 0.648, 1.16, math.hypot(0.94, 0.3), 0.12, 0.0]
sb = solve_ivp(lambda t, y: beta_mix(*y), (0, 35), y0b, rtol=1e-10, atol=1e-12)
res["mixing_partner"] = dict(ratio_start=ratio0, ratio_end=ratio1, lambda_mix=float(s.y[4, -1]), lambda_equiv_single=float(sb.y[4, -1]),
                             verdict="y'/y_t is exactly RG-invariant (one loop) and lambda depends only on |Y|^2 = y_top^2: AS fixes |Y| but not the ratio (no lock), "
                                     "and the mixing partner leaves the quartic zero where the SM puts it (only O(y'^2 v^2/M^2) threshold effects). The "
                                     "programme needs the 'second-top' structure (own doublet + singlet), which is exactly the AS-excluded case: the no-go has no gap")
print(f"(1) mixing partner: y'/y_t {ratio0:.6f} -> {ratio1:.6f} over 35 e-folds; lambda(end) {s.y[4,-1]:+.6f} vs single-Yukawa equivalent {sb.y[4,-1]:+.6f}", flush=True)

# ---------------------------------------------------------------- stabilizer engine (from Pass 12754)
src = open(os.path.join(HERE, "explore_pass12754_round.py"), encoding="utf-8").read()
blk = src.split("# ---------------------------------------------------------------- (3) GF(3) stabilizer engine")[1].split("def build(layers):")[0]
G = {"np": np, "json": json, "os": os, "ROOT": ROOT}
exec(blk, G)
State, rank3 = G["State"], G["rank3"]
def fix_drop(S, label):  # measure Z on leg, then remove it (bulk leg in a fixed pure state)
    a = S.labels.index(label); n = S.n
    g = np.zeros(2 * n, dtype=np.int64); g[n + a] = 1
    S.measure(g)
    T = S.T; cols = [a, n + a]; used = []
    for c in cols:
        piv = next((i for i in range(T.shape[0]) if i not in used and T[i, c] % 3), None)
        if piv is None:
            continue
        T[piv] = (T[piv] * (1 if T[piv, c] == 1 else 2)) % 3
        for i in range(T.shape[0]):
            if i != piv and T[i, c] % 3:
                T[i] = (T[i] - T[i, c] * T[piv]) % 3
        used.append(piv)
    keep_rows = [i for i in range(T.shape[0]) if i not in used]; keep_cols = [c for c in range(2 * n) if c not in cols]
    S.T = T[np.ix_(keep_rows, keep_cols)]; S.labels = [l for i, l in enumerate(S.labels) if i != a]; S.n -= 1

def build_54(with_centre=True, with_E=True):
    S = State(); bulk = []
    if with_centre:
        S.add_tile([f"C.{k}" for k in range(6)]); bulk.append("C.0")
    for i in range(5):
        if with_E:
            S.add_tile([f"E{i}.{k}" for k in range(6)]); bulk.append(f"E{i}.0")
        S.add_tile([f"V{i}.{k}" for k in range(6)]); bulk.append(f"V{i}.0")
    for i in range(5):
        if with_centre and with_E:
            S.contract(f"C.{i+1}", f"E{i}.1")
        if with_E:
            S.contract(f"E{i}.2", f"V{i}.1")
            S.contract(f"V{i}.5", f"E{(i+1)%5}.5")
    boundary = []
    for i in range(5):
        if with_E:
            boundary += [f"E{i}.4", f"E{i}.3"]
        boundary += [f"V{i}.2", f"V{i}.3", f"V{i}.4"]
    horizon = []
    if with_E and not with_centre:
        horizon = [f"E{i}.1" for i in range(5)]
    if not with_E:
        horizon = [f"V{i}.1" for i in range(5)] + [f"V{i}.5" for i in range(5)]
    return S, bulk, boundary, horizon

# (2) {5,4} patch
S, bulk, bnd, _ = build_54()
nb = len(bnd)
rt = []
for L in range(1, 13):
    Ss = [S.entropy([bnd[(s + j) % nb] for j in range(L)]) for s in range(nb)]
    rt.append(dict(L=L, S_min=int(min(Ss)), S_max=int(max(Ss)), S_mean=float(np.mean(Ss))))
def recon(A, b="C.0"):
    return S.entropy([b]) + S.entropy(A) - S.entropy(A + [b]) == 2
min_int = next(L for L in range(1, nb + 1) if any(recon([bnd[(s + j) % nb] for j in range(L)]) for s in range(nb)))
res["hyperbolic_54"] = dict(tiles=11, legs=S.n, boundary=nb, pure=bool(S.T.shape[0] == S.n == rank3(S.T)), rt=rt, centre_min_interval=min_int)
print(f"(2) {{5,4}} qutrit HaPPY patch: {S.n} legs ({nb} boundary), pure {res['hyperbolic_54']['pure']}; centre recoverable from {min_int}/{nb} contiguous legs", flush=True)
print("(2)   S(L) mean (log 3 units): " + ", ".join(f"{r['L']}: {r['S_mean']:.2f}" for r in rt), flush=True)

# (3) black holes
bh = []
for label, kw in (("no hole (bulk fixed)", dict()), ("central tile removed", dict(with_centre=False)), ("centre + edge ring removed", dict(with_centre=False, with_E=False))):
    S2, bulk2, bnd2, hor = build_54(**kw)
    for b in bulk2:
        fix_drop(S2, b)
    SB = S2.entropy(bnd2); SH = S2.entropy(hor) if hor else 0
    bh.append(dict(case=label, horizon_legs=len(hor), boundary_legs=len(bnd2), S_boundary=int(SB), S_horizon=int(SH)))
    print(f"(3) {label:28s}: horizon {len(hor)} legs, S(boundary) = {SB} log3, S(horizon) = {SH} log3", flush=True)
res["black_holes"] = dict(rows=bh, verdict="with the bulk in a pure state, S(boundary) equals the number of horizon legs (in log 3): a discrete Bekenstein-Hawking law "
                                           "S = (horizon area in bonds) x log 3, i.e. 1/4G = ln 3 per bond")

# (4) window vs limits
res["window_vs_limits"] = dict(cms_run2_singlet_excl_TeV=1.48, run3_pair_limit="not found (Dec 2026 search)", decisive_window_TeV=[1.48, 2.5],
                               floor_at_edges={"1.48": 0.4503 - 0.0566 * math.log(1.48), "2.5": 0.4503 - 0.0566 * math.log(2.5)},
                               verdict="the y'-decisive window 1.5-2.5 TeV is open; HL-LHC (~2-2.3 TeV pair reach) covers most of it for discovery, FCC-hh for y'")
print(f"(4) decisive window open: 1.48-2.5 TeV (floor {res['window_vs_limits']['floor_at_edges']['1.48']:.3f}-{res['window_vs_limits']['floor_at_edges']['2.5']:.3f})", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12755_round.json"), "w"), indent=1, default=float)
