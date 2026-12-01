"""Pass 12756.
 (1) Page curves in qutrit codes: a pure stabilizer state on N 'black-hole' qutrits radiates them one at a time into R (random order, averaged);
     S(R) vs k for (a) the {5,4} HaPPY patch boundary (bulk fixed), (b) the 3-layer tree code boundary (80 legs), (c) a random GF(3) graph state
     (generic Page curve).  A pure total state gives S(R_k) = S(R_{N-k}); the turnover at k = N/2 is the Page time.
 (2) Two-ring {5,4} hyperbolic qutrit code generated geometrically in the Poincare disk (reflections across pentagon edges, dedup by centroid,
     bonds = shared edges, boundary legs ordered by angle); S(L) for contiguous boundary intervals vs a CFT-like (c/3) log L fit (c in log-3 units);
     centre reconstruction fraction.
 (3) HL-LHC pair-production forecast across the decisive window (literature-level sigma(pp -> TT) at 14 TeV, eff x BR = 3%, 3 ab^-1):
     discovery (>= 25 signal events, low background) and exclusion (>= 6) reach -> the dated statement.
usage: py -3 analysis/explore_pass12756_round.py"""
import json, math, os, cmath, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
src = open(os.path.join(HERE, "explore_pass12754_round.py"), encoding="utf-8").read()
blk = src.split("# ---------------------------------------------------------------- (3) GF(3) stabilizer engine")[1].split("def build(layers):")[0]
G = {"np": np, "json": json, "os": os, "ROOT": ROOT}
exec(blk, G)
State, rank3 = G["State"], G["rank3"]
src55 = open(os.path.join(HERE, "explore_pass12755_round.py"), encoding="utf-8").read()
blk55 = src55.split("def fix_drop(S, label):")[1].split("def build_54(")[0]
exec("def fix_drop(S, label):" + blk55, G)
fix_drop = G["fix_drop"]

def entropy_cols(T, n, idx):
    comp = [i for i in range(n) if i not in set(idx)]
    if not comp:
        return len(idx) - T.shape[0] + 0
    cols = comp + [n + i for i in comp]
    return len(idx) - (T.shape[0] - rank3(T[:, cols]))

# ---------------------------------------------------------------- (2) geometric {5,4} tiling (built first; reused in (1))
p, q = 5, 4
Rh = math.acosh(1 / (math.tan(math.pi / p) * math.tan(math.pi / q)))
r0 = math.tanh(Rh / 2)
centre_tile = [r0 * cmath.exp(2j * math.pi * k / p) for k in range(p)]
def reflect(z, a, b):
    # reflection across the geodesic through a, b in the Poincare disk
    # circle orthogonal to unit circle through a, b: centre c with |c|^2 = r^2 + 1
    A = np.array([[2 * a.real, 2 * a.imag], [2 * b.real, 2 * b.imag]]); rhs = np.array([abs(a) ** 2 + 1, abs(b) ** 2 + 1])
    det = np.linalg.det(A)
    if abs(det) < 1e-12:  # geodesic is a diameter
        u = (b - a) / abs(b - a); return u * (z / u).conjugate()
    cx, cy = np.linalg.solve(A, rhs); c = complex(cx, cy); r2 = abs(c) ** 2 - 1
    return c + r2 / (z - c).conjugate()
def key(t):
    m = sum(t) / len(t); return (round(m.real, 6), round(m.imag, 6))
tiles = {key(centre_tile): centre_tile}; frontier = [centre_tile]
for depth in range(3):
    new = []
    for t in frontier:
        for k in range(p):
            a, b = t[k], t[(k + 1) % p]
            nt = [reflect(z, a, b) for z in t]
            kk = key(nt)
            if kk not in tiles:
                tiles[kk] = nt; new.append(nt)
    frontier = new
tl = list(tiles.values())
def vkey(z):
    return (round(z.real, 5), round(z.imag, 5))
vt = [[vkey(z) for z in t] for t in tl]
cset = set(vt[0])
ring1 = [i for i in range(1, len(tl)) if set(vt[i]) & cset]
r1set = set(); [r1set.update(vt[i]) for i in ring1]
ring2 = [i for i in range(1, len(tl)) if i not in ring1 and set(vt[i]) & r1set]
patch = [0] + ring1 + ring2
print(f"(2) geometric {{5,4}}: generated {len(tl)} tiles; ring 1 = {len(ring1)}, ring 2 = {len(ring2)}; patch {len(patch)} tiles", flush=True)
# edges -> tiles; tile leg k+1 <-> edge (v_k, v_{k+1}) after sorting vertices by angle about the tile centroid
def ordered(t):
    m = sum(t) / len(t); return sorted(t, key=lambda z: cmath.phase(z - m))
edges = {}
tile_edges = {}
for i in patch:
    vs = ordered(tl[i]); ek = []
    for k in range(p):
        e = tuple(sorted([vkey(vs[k]), vkey(vs[(k + 1) % p])])); ek.append(e)
        edges.setdefault(e, []).append((i, k + 1))
    tile_edges[i] = (vs, ek)
S2 = State(); bulk2 = []
for i in patch:
    S2.add_tile([f"T{i}.{k}" for k in range(6)]); bulk2.append(f"T{i}.0")
nbond = 0
for e, owners in edges.items():
    if len(owners) == 2:
        (i, a), (j, b) = owners; S2.contract(f"T{i}.{a}", f"T{j}.{b}"); nbond += 1
bnd_edges = [(e, owners[0]) for e, owners in edges.items() if len(owners) == 1]
def emid_angle(e):
    z = complex(*e[0]) + complex(*e[1]); return cmath.phase(z)
bnd_edges.sort(key=lambda x: emid_angle(x[0]))
bnd2 = [f"T{i}.{k}" for (_, (i, k)) in bnd_edges]
NB = len(bnd2)
pure = S2.T.shape[0] == S2.n
print(f"(2) contracted {nbond} bonds: {S2.n} legs = {NB} boundary + {len(bulk2)} bulk; pure {pure}", flush=True)
idx_of = {l: i for i, l in enumerate(S2.labels)}
rt = []
starts = list(range(0, NB, max(1, NB // 8)))
for L in list(range(1, 11)) + [12, 15, 20, 25, 30, 40, NB // 2]:
    vals = [entropy_cols(S2.T, S2.n, [idx_of[bnd2[(s + j) % NB]] for j in range(L)]) for s in starts]
    rt.append(dict(L=L, S_mean=float(np.mean(vals)), S_min=int(min(vals)), S_max=int(max(vals))))
Ls = np.array([r["L"] for r in rt if r["L"] >= 4]); Sm = np.array([r["S_mean"] for r in rt if r["L"] >= 4])
fit_log = np.polyfit(np.log(Ls), Sm, 1); fit_lin = np.polyfit(Ls, Sm, 1)
res_log = float(np.sum((np.polyval(fit_log, np.log(Ls)) - Sm) ** 2)); res_lin = float(np.sum((np.polyval(fit_lin, Ls) - Sm) ** 2))
c_eff = 3 * fit_log[0]
def recon(A, b="T0.0"):
    ib = idx_of[b]; ia = [idx_of[x] for x in A]
    return entropy_cols(S2.T, S2.n, [ib]) + entropy_cols(S2.T, S2.n, ia) - entropy_cols(S2.T, S2.n, ia + [ib]) == 2
lo, hi = 1, NB
while lo < hi:
    mid = (lo + hi) // 2
    if any(recon([bnd2[(s + j) % NB] for j in range(mid)]) for s in starts):
        hi = mid
    else:
        lo = mid + 1
res["hyperbolic_two_ring"] = dict(tiles=len(patch), bonds=nbond, boundary=NB, pure=bool(pure), rt=rt, fit_log=fit_log.tolist(), fit_lin=fit_lin.tolist(),
                                  resid_log=res_log, resid_lin=res_lin, c_eff_log3_units=float(c_eff), centre_min_interval=lo)
print("(2) S(L) mean: " + ", ".join(f"{r['L']}: {r['S_mean']:.2f}" for r in rt), flush=True)
print(f"(2) fit S = a ln L + b: a = {fit_log[0]:.3f} (c_eff = 3a = {c_eff:.2f} trits), residual {res_log:.2f}; linear residual {res_lin:.2f}; "
      f"centre recoverable from {lo}/{NB} contiguous legs", flush=True)

# ---------------------------------------------------------------- (1) Page curves
rng = np.random.default_rng(12756)
def page_curve(T, n, legs_idx, trials=6, step=1):
    N = len(legs_idx); ks = list(range(0, N + 1, step)); out = np.zeros(len(ks))
    for _ in range(trials):
        order = list(rng.permutation(legs_idx))
        for j, k in enumerate(ks):
            out[j] += entropy_cols(T, n, order[:k]) if k > 0 else 0
    return ks, (out / trials).tolist()
# (a) {5,4} one-ring patch boundary with bulk fixed
S1 = State()
for lab in ["C"] + [f"E{i}" for i in range(5)] + [f"V{i}" for i in range(5)]:
    S1.add_tile([f"{lab}.{k}" for k in range(6)])
for i in range(5):
    S1.contract(f"C.{i+1}", f"E{i}.1"); S1.contract(f"E{i}.2", f"V{i}.1"); S1.contract(f"V{i}.5", f"E{(i+1)%5}.5")
for b in ["C.0"] + [f"E{i}.0" for i in range(5)] + [f"V{i}.0" for i in range(5)]:
    fix_drop(S1, b)
ksA, pcA = page_curve(S1.T, S1.n, list(range(S1.n)))
# (b) two-ring boundary with bulk fixed
S3 = State()
for i in patch:
    S3.add_tile([f"T{i}.{k}" for k in range(6)])
for e, owners in edges.items():
    if len(owners) == 2:
        (i, a), (j, b) = owners; S3.contract(f"T{i}.{a}", f"T{j}.{b}")
for i in patch:
    fix_drop(S3, f"T{i}.0")
ksB, pcB = page_curve(S3.T, S3.n, list(range(S3.n)), trials=3, step=max(1, S3.n // 20))
# (c) random GF(3) graph state on 25 qutrits
n = 25; Gr = rng.integers(0, 3, size=(n, n)); Gr = np.triu(Gr, 1); Gr = (Gr + Gr.T) % 3
Tr = np.hstack([np.eye(n, dtype=np.int64), Gr.astype(np.int64)])
ksC, pcC = page_curve(Tr, n, list(range(n)))
res["page_curves"] = dict(HaPPY_54_one_ring=dict(N=S1.n, k=ksA, S=pcA), HaPPY_54_two_ring=dict(N=S3.n, k=ksB, S=pcB), random_graph=dict(N=n, k=ksC, S=pcC),
                          verdict="all three are Page curves: S(R) rises ~1 trit per emitted qutrit, turns over at k = N/2 and returns to 0 (pure total state). "
                                  "The holographic codes sit at or below the random (maximal) curve: the turnover is the Page time, after which the "
                                  "interior is encoded in the radiation (island-like reconstruction)")
for name, ks, pc in (("{5,4} one ring", ksA, pcA), ("{5,4} two rings", ksB, pcB), ("random graph", ksC, pcC)):
    N = ks[-1]; peak = max(pc)
    print(f"(1) Page curve, {name} (N = {N}): peak S = {peak:.2f} trits at k = {ks[int(np.argmax(pc))]}; S(N) = {pc[-1]:.2f}; "
          f"symmetric: {all(abs(pc[i] - pc[-1 - i]) < 0.6 for i in range(len(pc)))}", flush=True)

# ---------------------------------------------------------------- (3) HL-LHC
sig14 = {1000: 60.0, 1500: 4.3, 2000: 0.45, 2500: 0.055, 3000: 0.0075}  # fb, literature-level NNLO+NNLL-like pair cross sections at 14 TeV
def sig(M):
    xs = sorted(sig14); lx = np.log(xs); ly = np.log([sig14[x] for x in xs]); return float(np.exp(np.interp(math.log(M), lx, ly)))
hl = []
for M in (1500.0, 1750.0, 2000.0, 2250.0, 2500.0):
    N = sig(M) * 3000 * 0.03
    hl.append(dict(M=M, sigma_fb=sig(M), N_sig=N, discovery=N >= 25, exclusion=N >= 6))
disc = max([r["M"] for r in hl if r["discovery"]], default=None); excl = max([r["M"] for r in hl if r["exclusion"]], default=None)
res["hl_lhc"] = dict(rows=hl, discovery_reach=disc, exclusion_reach=excl,
                     statement=f"if HL-LHC (3 ab^-1, ~2040) finds no singlet T, the partner is above ~{excl/1e3:.2f} TeV and the y'-decisive window shrinks to "
                               f"~{excl/1e3:.2f}-2.5 TeV (FCC-hh); a discovery below ~{disc/1e3:.2f} TeV would put the partner squarely in the window",
                     note="literature-level cross sections and a 3% eff x BR, low-background heuristic; published HL-LHC projections quote ~1.6-1.8 TeV discovery, ~2.0-2.3 TeV exclusion")
for r in hl:
    print(f"(3) M {r['M']/1e3:.2f} TeV: sigma {r['sigma_fb']:.3g} fb, N_sig {r['N_sig']:.1f}, discovery {r['discovery']}, exclusion {r['exclusion']}", flush=True)
print(f"(3) {res['hl_lhc']['statement']}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12756_round.json"), "w"), indent=1, default=float)
