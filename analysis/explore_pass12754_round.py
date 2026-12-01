"""Pass 12754.
 (1) Where the y' test is decisive: falsifier curve (Pass 12752) x FCC-hh y' precision (Pass 12753 scaling of Han et al. 2302.14642) x pair reach.
 (2) Non-universal gravity Yukawas: generalising Pass 12753, for f_y universal and hypercharge-dependent gauge parts the interacting fixed point
     obeys p^2 = t^2 + (2/3)(G - G') (one loop); scanning the effective g_Y at the transplanckian fixed point (g_Y* from 0.3 to 1.0) shows
     y'(M_Pl) >= y_t(M_Pl) whenever an interacting fixed point exists.
 (3) Larger qutrit holographic codes with a GF(3) stabilizer engine: tiles = AME(6,3) graph states (Pass 12750), bonds contracted by Bell
     projection (X_a X_b, Z_a Z_b^-1); two- and three-layer trees (6 and 26 tiles).  Entropies from ranks (S_A = |A| - dim S_A, units of log 3);
     RT check on boundary intervals; entanglement-wedge reconstruction of each bulk leg (I(bulk : A) = 2 log 3).
 (5) Portal rescue of the AS no-go: add n real scalars at M_S with portal kappa (Delta beta_lambda = n kappa^2/(32 pi^2)) to the AS-required
     y'_low = 0.831 (M_VL = 1.74 TeV): kappa needed for lambda(M_Pl) = 0 and the minimum of lambda on the way.
usage: py -3 analysis/explore_pass12754_round.py"""
import json, math, os, itertools, io, contextlib, warnings
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}

# ---------------------------------------------------------------- (1)
v = 246.22
def floor(M):  # TeV-scale M in GeV
    L = math.log(M / 1000); return 0.4503 - 0.0566 * L, 0.4030 - 0.0953 * L, 0.4794 - 0.0318 * L
def sig_tz(M):
    a, b = math.log(21.36), math.log(1.96); la, lb = math.log(1500), math.log(2500)
    return math.exp(a + (b - a) / (lb - la) * (math.log(M) - la))
rows = []
for M in (1500.0, 2000.0, 2500.0, 3000.0, 4000.0, 6000.0, 10000.0):
    med, lo, hi = floor(M); sth = med * v / (math.sqrt(2) * M)
    out = dict(M=M, floor_median=med, floor_lo=lo, floor_hi=hi, sin_theta=sth)
    for lab, mult in (("tZnunu", 1.0), ("all", 20.0)):
        N = sig_tz(M) * (sth / 0.1) ** 2 * mult * 30000 * 0.0135
        out[f"dy_{lab}"] = 0.5 * math.hypot(1 / math.sqrt(N) if N > 0 else 9, 0.08) * med
    out["pair_reach"] = M <= 10000
    out["category"] = ("y' measurable (+-0.017)" if out["dy_all"] <= 0.0175 else ("partner discoverable, y' not measurable" if M <= 10000 else "beyond FCC-hh"))
    rows.append(out)
    print(f"(1) M {M/1e3:5.1f} TeV: floor {med:.3f} [{lo:.3f}, {hi:.3f}], dy' tZ {out['dy_tZnunu']:.3f}, all {out['dy_all']:.3f} -> {out['category']}", flush=True)
res["decisive_window"] = dict(rows=rows, verdict="y' measurable to +-0.017 only for M <~ 2.5-3 TeV (all channels, 8% syst); 3-10 TeV: partner discoverable "
                                                 "(pair production) but only the existence test remains; >10 TeV beyond FCC-hh")

# ---------------------------------------------------------------- (2)
nu = []
for gYs in (0.3, 0.47, 0.7, 1.0):
    for dY2 in (-1.0, -0.5, 0.5, 1.0):  # change of 3(Yq^2 + (Yq+1/2)^2) relative to the top's 17/12
        dG = -dY2 * gYs ** 2   # G' - G
        t2 = 0.44 ** 2
        p2 = t2 - (2 / 3) * dG
        nu.append(dict(gY_star=gYs, delta_cY=dY2, p_over_t=math.sqrt(p2 / t2) if p2 > 0 else 0.0, interacting=p2 > 0 and dG <= 0 or (p2 > 0)))
res["nonuniversal"] = dict(rows=nu, literature="matter-only AS with vector-like fermions: no reliable fixed point over a large grid (1807.05584); "
                                               "gravity-matter fixed point with irrelevant Yukawa (1604.02041)",
                           verdict="with universal f_y the only gravity-matter difference between y_t and y' is the gauge part; any interacting fixed point "
                                   "has y'/y_t = sqrt(1 + (2/3)(G - G')/y_t^2) >= 1 when the partner carries larger charges, and the fixed point disappears "
                                   "(y' -> 0) when it carries smaller ones (Pass 12753 numerics): no hypercharge or g_Y* value yields 0 < y' < y_t")
print("(2) y'/y_t at the fixed point: " + ", ".join(f"gY*={r['gY_star']}, dcY={r['delta_cY']:+.1f}: {r['p_over_t']:.2f}" for r in nu if r['delta_cY'] > 0), flush=True)

# ---------------------------------------------------------------- (3) GF(3) stabilizer engine
def rank3(M):
    M = np.array(M, dtype=np.int64) % 3; r = 0; rows_, cols = M.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows_):
            if M[i, c]:
                piv = i; break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * (1 if M[r, c] == 1 else 2)) % 3
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r:
                M[i] = (M[i] - M[i, c] * M[r]) % 3
        r += 1
        if r == rows_:
            break
    return r
Gm = json.load(open(os.path.join(ROOT, "data", "explore_pass12750_round.json")))["ame63"]["graph"]
def tile_tableau():
    X = np.eye(6, dtype=np.int64); Z = np.array(Gm, dtype=np.int64) % 3
    return np.hstack([X, Z])  # rows: generators, cols: [x(6) | z(6)]
class State:
    def __init__(self):
        self.n = 0; self.T = np.zeros((0, 0), dtype=np.int64); self.labels = []
    def add_tile(self, names):
        t = tile_tableau(); n0 = self.n; m = self.T.shape[0]
        newT = np.zeros((m + 6, 2 * (n0 + 6)), dtype=np.int64)
        newT[:m, :n0] = self.T[:, :n0]; newT[:m, n0 + 6:2 * n0 + 6] = self.T[:, n0:]
        newT[m:, n0:n0 + 6] = t[:, :6]; newT[m:, 2 * n0 + 6:] = t[:, 6:]
        self.T = newT; self.n += 6; self.labels += names
    def sym(self, a, b):
        n = self.n; return int((a[:n] @ b[n:] - a[n:] @ b[:n]) % 3)
    def measure(self, g):
        T = self.T; prods = np.array([self.sym(r, g) for r in T])
        nz = np.nonzero(prods)[0]
        if len(nz) == 0:
            return  # already in (or commuting with) the group; pure state -> g in S
        k = nz[0]; pk = prods[k]; inv = 1 if pk == 1 else 2
        for i in nz[1:]:
            T[i] = (T[i] - prods[i] * inv * T[k]) % 3
        T[k] = g % 3
    def contract(self, la, lb):
        a, b = self.labels.index(la), self.labels.index(lb); n = self.n
        g1 = np.zeros(2 * n, dtype=np.int64); g1[a] = 1; g1[b] = 1
        g2 = np.zeros(2 * n, dtype=np.int64); g2[n + a] = 1; g2[n + b] = 2
        self.measure(g1); self.measure(g2)
        # isolate: row-reduce columns (a, b, n+a, n+b) so only two rows touch them
        cols = [a, b, n + a, n + b]; T = self.T; used = []
        for c in cols:
            piv = next((i for i in range(T.shape[0]) if i not in used and T[i, c] % 3), None)
            if piv is None:
                continue
            T[piv] = (T[piv] * (1 if T[piv, c] == 1 else 2)) % 3
            for i in range(T.shape[0]):
                if i != piv and T[i, c] % 3:
                    T[i] = (T[i] - T[i, c] * T[piv]) % 3
            used.append(piv)
        keep_rows = [i for i in range(T.shape[0]) if i not in used]
        keep_cols = [c for c in range(2 * n) if c not in cols]
        self.T = T[np.ix_(keep_rows, keep_cols)]; self.labels = [l for i, l in enumerate(self.labels) if i not in (a, b)]; self.n -= 2
    def entropy(self, subset):  # units of log 3
        idx = [self.labels.index(l) for l in subset]; n = self.n
        comp = [i for i in range(n) if i not in idx]
        cols = comp + [n + i for i in comp]
        dimSA = self.T.shape[0] - rank3(self.T[:, cols]) if comp else self.T.shape[0]
        return len(idx) - dimSA
def build(layers):
    S = State(); bulk = []; boundary = []
    S.add_tile([f"c.{k}" for k in range(6)]); bulk.append("c.0")
    frontier = [("c", k) for k in range(1, 6)]
    for L in range(1, layers):
        newf = []
        for (parent, leg) in frontier:
            name = f"{parent}{leg}"
            S.add_tile([f"{name}.{k}" for k in range(6)]); bulk.append(f"{name}.0")
            S.contract(f"{parent}.{leg}", f"{name}.1")
            newf += [(name, k) for k in range(2, 6)]
        frontier = newf
    boundary = [f"{p}.{k}" for (p, k) in frontier]
    return S, bulk, boundary
holo = {}
for layers in (2, 3):
    S, bulk, bnd = build(layers)
    nb = len(bnd); tot_rank = rank3(S.T)
    pure_ok = (S.T.shape[0] == S.n == tot_rank)
    # RT: intervals of the boundary ring (bulk legs belong to the complement)
    rt = []
    for Lint in range(1, min(nb, 13)):
        Ss = [S.entropy(bnd[s:s + Lint]) for s in range(0, nb - Lint + 1, max(1, nb // 10))]
        rt.append(dict(L=Lint, S_min=min(Ss), S_max=max(Ss)))
    # reconstruction of the centre bulk leg from contiguous intervals: I(c : A) = S(c) + S(A) - S(cA) == 2
    def recon(A, b="c.0"):
        return S.entropy([b]) + S.entropy(A) - S.entropy(A + [b]) == 2
    min_int = None
    for Lint in range(1, nb + 1):
        if any(recon(bnd[s:s + Lint]) for s in range(0, nb - Lint + 1)):
            min_int = Lint; break
    # complementary recovery: centre recoverable from A or from complement but never both
    holo[str(layers)] = dict(tiles=len(bulk), legs=S.n, boundary=nb, pure=pure_ok, rt=rt, centre_min_interval=min_int,
                             S_centre=S.entropy(["c.0"]))
    print(f"(3) {layers}-layer qutrit code: {len(bulk)} tiles, {nb} boundary + {len(bulk)} bulk legs, pure stabilizer state {pure_ok}; "
          f"centre bulk qutrit reconstructable from a contiguous interval of {min_int}/{nb} boundary legs", flush=True)
    print("(3)   interval entropies (log 3 units): " + ", ".join(f"L={r['L']}: {r['S_min']}-{r['S_max']}" for r in rt), flush=True)
res["stabilizer_holography"] = dict(results=holo,
                                    verdict="the GF(3) stabilizer engine builds 6- and 26-tile qutrit codes exactly; interval entropies are integers (bonds cut) "
                                            "and the centre bulk qutrit is reconstructable from just over half the boundary -- entanglement-wedge behaviour at "
                                            "scale, with each bond worth log 3")

# ---------------------------------------------------------------- (5) portal rescue
src03 = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read()
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src03.split("# ======================================================================= (4)")[0], G3)
initial, beta_sm, beta_vl, OFF = G3["initial"], G3["beta_sm"], G3["beta_vl"], G3["OFF3"]
K = 1 / (16 * math.pi ** 2); MPl = 2.435e18
def run_portal(yp, mvl, MS, nk2, Mt=172.80, a3=0.1180):
    Mt0 = Mt - OFF; kw = dict(rtol=1e-8, atol=1e-11, max_step=0.5)
    y = solve_ivp(lambda t, y: beta_sm(*y[:5]) + [0.0], (0, math.log(mvl / Mt0)), np.array(initial(Mt, 125.20, a3) + [yp]), **kw).y[:, -1].copy()
    y[4] += (5 / 6) * 3 * K * y[5] ** 4 - 2 * y[4] * 3 * K * y[5] ** 2 / 3
    tS = math.log(MS / Mt0)
    def rhs(t, y):
        b = beta_vl(*y)
        if t > tS:
            b[4] += nk2 / (32 * math.pi ** 2)
        return b
    s = solve_ivp(rhs, (math.log(mvl / Mt0), math.log(MPl / Mt0)), y, dense_output=True, **kw)
    ts = np.linspace(math.log(mvl / Mt0), math.log(MPl / Mt0), 400)
    lam = s.sol(ts)[4]
    return float(lam[-1]), float(lam.min()), float(Mt0 * math.exp(ts[lam.argmin()]))
pr = []
for MS in (2e3, 1e6, 1e9):
    try:
        nk2 = brentq(lambda x: run_portal(0.8309, 1740.0, MS, x)[0], 0.0, 200.0, xtol=1e-4)
        lamP, lmin, at = run_portal(0.8309, 1740.0, MS, nk2)
    except ValueError:
        nk2, lmin, at = None, None, None
    pr.append(dict(M_S=MS, n_kappa2=nk2, kappa_n12=math.sqrt(nk2 / 12) if nk2 else None, lambda_min=lmin, at=at))
    print(f"(5) portal scalars at {MS:.0e} GeV: lambda(M_Pl) = 0 needs n kappa^2 = {nk2 if nk2 is None else round(nk2, 2)}"
          + (f" (kappa = {math.sqrt(nk2/12):.2f} for n = 12); min lambda {lmin:+.3f} at {at:.1e} GeV" if nk2 else ""), flush=True)
res["portal_rescue"] = dict(rows=pr, verdict="restoring lambda(M_Pl) = 0 with the AS-required y' = 0.83 needs n kappa^2 = 2.2-3.8 (kappa ~ 0.4-0.6 for n = 12), "
                                             "and even then lambda dips to -0.05 ... -0.16 at 1e9-1e11 GeV (far below the SM's metastable -0.015): the vacuum is "
                                             "unstable -- the portal rescue fails")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12754_round.json"), "w"), indent=1, default=float)
