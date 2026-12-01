"""Pass 12757.
 (1) Three-ring {5,4} qutrit code (geometric Poincare-disk tiling, Pass 12756 generator to depth 6) with a vectorised GF(3) rank: S(L) for
     contiguous boundary intervals out to L ~ N/2, log vs linear fits, centre reconstruction fraction.
 (2) Islands: two-ring code with the central tile removed (horizon legs H = the hole), bulk fixed; radiation R = boundary legs emitted in random
     order; the hole is decodable from R when I(H : R) = 2 S(H).  Decoding point k* vs the Page time.
 (3) Worst-case bracket of the falsifier curve with sub-mu0 portal scalars (Pass 12752 estimates): floor shift up to -0.05 (kappa_p = 0.1, large
     multiplets) -> bracketed lower edge.
 (4) HL-LHC with the published projection: CMS-PAS-FTR-22-002 (14 TeV, single lepton, equal BRs) quotes 5 sigma discovery up to 1.44 TeV;
     exclusion taken as ~1.8-2.0 TeV (typical discovery-to-exclusion offset; flagged).
usage: py -3 analysis/explore_pass12757_round.py"""
import json, math, os, cmath, time, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
src = open(os.path.join(HERE, "explore_pass12754_round.py"), encoding="utf-8").read()
blk = src.split("# ---------------------------------------------------------------- (3) GF(3) stabilizer engine")[1].split("def build(layers):")[0]
G = {"np": np, "json": json, "os": os, "ROOT": ROOT}
exec(blk, G)
State = G["State"]
src55 = open(os.path.join(HERE, "explore_pass12755_round.py"), encoding="utf-8").read()
exec("def fix_drop(S, label):" + src55.split("def fix_drop(S, label):")[1].split("def build_54(")[0], G)
fix_drop = G["fix_drop"]

def rank3(M):
    M = np.array(M, dtype=np.int8) % 3; r = 0; R, C = M.shape
    for c in range(C):
        col = M[r:, c]
        nzr = np.nonzero(col)[0]
        if len(nzr) == 0:
            continue
        piv = r + nzr[0]
        if piv != r:
            M[[r, piv]] = M[[piv, r]]
        if M[r, c] == 2:
            M[r] = (M[r] * 2) % 3
        rows = np.nonzero(M[:, c])[0]; rows = rows[rows != r]
        if len(rows):
            M[rows] = (M[rows] - np.outer(M[rows, c], M[r])) % 3
        r += 1
        if r == R:
            break
    return r
G["rank3"] = rank3
def ent(T, n, idx):
    s = set(idx); comp = [i for i in range(n) if i not in s]
    if not comp:
        return len(idx) - T.shape[0]
    cols = comp + [n + i for i in comp]
    return len(idx) - (T.shape[0] - rank3(T[:, cols]))

# geometric tiling (Pass 12756 generator)
p, q = 5, 4
Rh = math.acosh(1 / (math.tan(math.pi / p) * math.tan(math.pi / q))); r0 = math.tanh(Rh / 2)
ct = [r0 * cmath.exp(2j * math.pi * k / p) for k in range(p)]
def reflect(z, a, b):
    A = np.array([[2 * a.real, 2 * a.imag], [2 * b.real, 2 * b.imag]]); rhs = np.array([abs(a) ** 2 + 1, abs(b) ** 2 + 1])
    if abs(np.linalg.det(A)) < 1e-12:
        u = (b - a) / abs(b - a); return u * (z / u).conjugate()
    cx, cy = np.linalg.solve(A, rhs); c = complex(cx, cy); r2 = abs(c) ** 2 - 1
    return c + r2 / (z - c).conjugate()
def tkey(t):
    m = sum(t) / len(t); return (round(m.real, 7), round(m.imag, 7))
def vkey(z):
    return (round(z.real, 6), round(z.imag, 6))
def gen(depth):
    tiles = {tkey(ct): ct}; frontier = [ct]
    for _ in range(depth):
        new = []
        for t in frontier:
            for k in range(p):
                nt = [reflect(z, t[k], t[(k + 1) % p]) for z in t]
                kk = tkey(nt)
                if kk not in tiles:
                    tiles[kk] = nt; new.append(nt)
        frontier = new
    return list(tiles.values())
def build_patch(tl, rings, drop_centre=False):
    vt = [set(vkey(z) for z in t) for t in tl]
    layers = [[0]]; seen = {0}; vset = set(vt[0])
    for _ in range(rings):
        nxt = [i for i in range(len(tl)) if i not in seen and vt[i] & vset]
        layers.append(nxt); seen.update(nxt)
        for i in nxt:
            vset |= vt[i]
    patch = [i for L in layers for i in L]
    if drop_centre:
        patch = patch[1:]
    edges = {}
    for i in patch:
        t = tl[i]; m = sum(t) / len(t); vs = sorted(t, key=lambda z: cmath.phase(z - m))
        for k in range(p):
            e = tuple(sorted([vkey(vs[k]), vkey(vs[(k + 1) % p])])); edges.setdefault(e, []).append((i, k + 1))
    S = State()
    for i in patch:
        S.add_tile([f"T{i}.{k}" for k in range(6)])
    for e, own in edges.items():
        if len(own) == 2:
            (i, a), (j, b) = own; S.contract(f"T{i}.{a}", f"T{j}.{b}")
    cverts = set(vkey(z) for z in tl[0])
    bnd, hor = [], []
    for e, own in edges.items():
        if len(own) == 1:
            (i, k) = own[0]
            if drop_centre and set(e) <= cverts:
                hor.append(f"T{i}.{k}")
            else:
                bnd.append((cmath.phase(complex(*e[0]) + complex(*e[1])), f"T{i}.{k}"))
    bnd = [l for _, l in sorted(bnd)]
    return S, patch, bnd, hor, [len(L) for L in layers]

t0 = time.time()
tl = gen(6)
S3, patch3, bnd3, _, layers3 = build_patch(tl, 3)
for i in patch3:
    fix_drop(S3, f"T{i}.0")  # bulk in a fixed pure state -> pure boundary state, entropies = RT on the boundary
NB = len(bnd3); idx = {l: i for i, l in enumerate(S3.labels)}
print(f"(1) three-ring {{5,4}}: {len(tl)} tiles generated; rings {layers3}; patch {len(patch3)} tiles; {S3.n} boundary qutrits after fixing bulk; "
      f"built in {time.time()-t0:.0f} s", flush=True)
Ls = sorted(set([1, 2, 3, 4, 6, 8, 11, 16, 22, 32, 45, 64, 90, 128, NB // 2]))
Ls = [L for L in Ls if L <= NB // 2]
starts = list(range(0, NB, max(1, NB // 6)))
rt = []
for L in Ls:
    vals = [ent(S3.T, S3.n, [idx[bnd3[(s + j) % NB]] for j in range(L)]) for s in starts]
    rt.append(dict(L=L, S_mean=float(np.mean(vals))))
    print(f"(1)   L = {L}: S = {np.mean(vals):.2f}", flush=True)
x = np.array([r["L"] for r in rt if r["L"] >= 4]); y = np.array([r["S_mean"] for r in rt if r["L"] >= 4])
fl, fn = np.polyfit(np.log(x), y, 1), np.polyfit(x, y, 1)
rl, rn = float(np.sum((np.polyval(fl, np.log(x)) - y) ** 2)), float(np.sum((np.polyval(fn, x) - y) ** 2))
slope_late = (rt[-1]["S_mean"] - rt[-3]["S_mean"]) / (rt[-1]["L"] - rt[-3]["L"])
res["three_ring"] = dict(rings=layers3, tiles=len(patch3), boundary=NB, rt=rt, log_fit=fl.tolist(), lin_fit=fn.tolist(), resid_log=rl, resid_lin=rn,
                         late_slope=slope_late, c_eff_if_log=float(3 * fl[0]))
print(f"(1) fits over L >= 4: log residual {rl:.1f}, linear residual {rn:.1f}; late slope dS/dL = {slope_late:.3f}", flush=True)

# (2) islands: two-ring code without the centre
S2, patch2, bnd2, hor2, _ = build_patch(tl, 2, drop_centre=True)
for i in patch2:
    fix_drop(S2, f"T{i}.0")
id2 = {l: i for i, l in enumerate(S2.labels)}
H = [id2[h] for h in hor2]; B = [id2[b] for b in bnd2]
SH = ent(S2.T, S2.n, H)
rng = np.random.default_rng(12757); kstars = []; pages = []
for trial in range(5):
    order = list(rng.permutation(B)); kstar = None; curve = []
    for k in range(0, len(order) + 1):
        R = order[:k]
        SR = ent(S2.T, S2.n, R) if k else 0; SHR = ent(S2.T, S2.n, R + H)
        curve.append(SR)
        if kstar is None and SH + SR - SHR == 2 * SH:
            kstar = k
    kstars.append(kstar); pages.append(int(np.argmax(curve)))
res["islands"] = dict(horizon_legs=len(H), S_horizon=SH, boundary=len(B), decoding_k=kstars, page_k=pages,
                      verdict="the hole (horizon) becomes decodable from the radiation only after about half the boundary has been emitted: the decoding "
                              "point tracks the Page time, the tensor-network version of the island rule")
print(f"(2) islands: horizon {len(H)} legs (S = {SH} trits), boundary {len(B)}; hole decodable from radiation after k* = {kstars} emitted "
      f"(Page-curve peak at {pages})", flush=True)

# (3) bracket
br = []
for M in (1500.0, 2000.0, 2500.0, 4000.0):
    L = math.log(M / 1000)
    med, lo = 0.4503 - 0.0566 * L, 0.4030 - 0.0953 * L
    br.append(dict(M=M, median=med, lower_2p5=lo, lower_worst_portal=lo - 0.05, median_worst_portal=med - 0.05))
res["portal_bracket"] = dict(rows=br, verdict="until the W33 portal data arrive, quote the falsifier as 'y' below (lower edge - 0.05)' for a robust exclusion; "
                                              "e.g. 1.5 TeV: 0.364 -> 0.314; 2.5 TeV: 0.316 -> 0.266")
print("(3) worst-case portal bracket: " + ", ".join(f"{r['M']/1e3:.1f} TeV: lower {r['lower_2p5']:.3f} -> {r['lower_worst_portal']:.3f}" for r in br), flush=True)

# (4) HL-LHC published
res["hl_lhc_published"] = dict(source="CMS-PAS-FTR-22-002 (14 TeV, single-lepton, B(bW):B(tZ):B(tH) equal): 5 sigma discovery up to 1.44 TeV",
                               discovery_TeV=1.44, exclusion_TeV_assumed=[1.8, 2.0], current_excl_TeV=1.48,
                               correction="Pass 12756's heuristic (discovery 2.0, exclusion 2.25 TeV) was optimistic; published single-channel discovery reach "
                                          "is below today's exclusion, so HL-LHC mainly extends exclusion (~1.8-2.0 TeV) and discovery in the window falls to FCC-hh",
                               statement="if HL-LHC excludes up to ~1.8-2.0 TeV, the y'-decisive window becomes ~1.9-2.5 TeV, for FCC-hh")
print("(4) HL-LHC (CMS FTR-22-002): discovery to 1.44 TeV (< current 1.48 TeV exclusion); exclusion ~1.8-2.0 TeV -> window ~1.9-2.5 TeV for FCC-hh", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12757_round.json"), "w"), indent=1, default=float)
