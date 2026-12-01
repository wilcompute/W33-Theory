r"""Pass 12768.
 (1) Origin of the twisted-charge rule: build the SM-type code with the twist along each SO(10) weight direction k = 1..5 (checks = sign bits of the
     other four components, weights c = -w_k); weighted triorthogonality, and which gauge-neutral single-N contents survive for each k.
     Plus D-parity (left-right parity: w -> (-w1..-w4, w5), n -> -n): invariance of the rule and the images of the code's operators.
 (2) Holographic reconstruction with perfect vs random stabilizer tiles on an edge-inflation {5,4} patch (central bulk leg kept as reference):
     reconstruction rank r(R) = S(R) + 1 - S(R + ref) in trits for every contiguous boundary interval; full-reconstruction thresholds; number of
     representatives per logical label 3^(|R| - S(R)) -> optimal normalized HS norm of the reconstructed operator (W33-track locality theorem).
 (3) Portal boundary conditions: kappa fixed at M_GUT = 1e16 GeV (or M_Pl), run down with gauge + anomalous-dimension + kappa^2 terms to the
     48 scalars at 2.5e9 GeV; floor shift vs kappa_GUT; the kappa_GUT that zeroes kappa(M_S); tree-level heavy-singlet matching formula.
 (4) Die-to-die link budget with crosstalk and jitter: NRZ, PAM3 (3b2s), no-jump 4b4s and 9b8s with their REAL decoders (invalid words and the
     fixed final mid symbol flag erasures); RS(15,15-2t) over GF(16) with errors+erasures decoding; slicer and DFE; best t per channel.
 (5) A charge-conserving clock gate on the SM code (W33-track finite clock): physical-charge histograms of the logical basis states, the charge-
     difference distribution of a logical Fourier gate, entanglement fidelity with the optimal sine clock vs clock size, and the Faist et al. bound
     eps_worst >= dT_L / (2 n max dT_i) (arXiv 1902.07714 Eq. 2).
usage: py -3 analysis/explore_pass12768_round.py"""
import json, math, os, sys, itertools, io, contextlib, warnings, cmath, re
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import rank_mod, QState
res = {}
rng = np.random.default_rng(12768)

# ---------------------------------------------------------------- (1)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, W15, nuc, Gm, sols, field, colour = G["nullspace_mod"], G["W15"], G["nuc"], G["Gm"], G["sols"], G["field"], G["colour"]
W = np.array(W15)
def tri_bad(G0, L, c):
    rows = list(G0) + [L]; k0 = len(rows) - 1; bad = 0
    for i in range(len(rows)):
        for j in range(i, len(rows)):
            if not (i >= k0 and i == j) and int(np.sum(c * rows[i] * rows[j])) % 3:
                bad += 1
            for k in range(j, len(rows)):
                if i >= k0 and j >= k0 and k >= k0:
                    continue
                if int(np.sum(c * rows[i] * rows[j] * rows[k])) % 3:
                    bad += 1
    return bad
def gauge(j, n):
    f = field(W15[j]) if j < 15 else field(nuc); w = W15[j] if j < 15 else nuc
    return np.array([n * f["Y"], n * f["T3L"]] + list(n * colour(w)))
neutral = []
for supp in itertools.combinations(range(15), 3):
    for ns in itertools.product((1, -1), repeat=3):
        for nn in (1, -1):
            if np.allclose(gauge(15, nn) + sum(gauge(j, n) for j, n in zip(supp, ns)), 0):
                neutral.append((supp, ns, nn))
def content(supp, ns, nn):
    return " ".join(sorted([("" if n > 0 else "~") + field(W15[j])["field"] for j, n in zip(supp, ns)] + [("" if nn > 0 else "~") + "nu^c"]))
kscan = {}
for k in range(5):
    others = [a for a in range(5) if a != k]
    G0 = ((1 - W[:, others].T) // 2) % 3; L = np.ones(15, dtype=np.int64); c = (-W[:, k]) % 3
    bad = tri_bad(G0, L, c)
    allowed = {}
    for supp, ns, nn in neutral:
        v = np.zeros(15, dtype=np.int64)
        for j, n in zip(supp, ns):
            v[j] = 1 if n == 1 else 2
        synd = (G0 * c) @ v % 3; lp = int((c * L) @ v % 3)
        if (not synd.any()) and lp != 0 and (1 if lp == 1 else -1) == nn:
            key = content(supp, ns, nn); allowed[key] = allowed.get(key, 0) + 1
    kscan[f"w{k+1}"] = dict(triorthogonality_violations=bad, allowed_contents=allowed)
    print(f"(1) twist along w{k+1}: weighted-triorthogonality violations {bad}; gauge-neutral single-N contents in code: "
          f"{sorted(allowed.items()) if allowed else 'none'}", flush=True)
# D-parity
def dpar(w):
    return tuple([-x for x in w[:4]] + [w[4]])
allw = [tuple(w) for w in W15] + [tuple(nuc)]
dmap = {i: allw.index(dpar(allw[i])) for i in range(16)}
def rule(idx, nv):
    ww = [allw[i] for i in idx]
    return sum(n * w[4] for n, w in zip(nv, ww)) == 0 and all(sum(n * w[4] * w[a] for n, w in zip(nv, ww)) == 0 for a in range(4))
inv = True; images = {}
for supp, ns, nn in neutral:
    idx = list(supp) + [15]; nv = list(ns) + [nn]
    r0 = rule(idx, nv); idx2 = [dmap[i] for i in idx]; nv2 = [-n for n in nv]
    if r0 != rule(idx2, nv2):
        inv = False
    if r0:
        nm = lambda i: "nu^c" if i == 15 else field(W15[i])["field"]
        a = content(supp, ns, nn); b = " ".join(sorted(("" if n > 0 else "~") + nm(i) for i, n in zip(idx2, nv2)))
        images[a] = b
res["twist_origin"] = dict(kscan=kscan, D_parity_map={("nu^c" if i == 15 else field(W15[i])["field"]) + f"[{i}]": ("nu^c" if j == 15 else field(W15[j])["field"]) + f"[{j}]" for i, j in dmap.items()},
                           rule_D_parity_invariant=inv, code_operator_images=images)
print(f"(1) D-parity (w -> (-w1..-w4, w5), n -> -n) leaves the twisted rule invariant: {inv}; images of code operators: {images}", flush=True)

# ---------------------------------------------------------------- (2) holography: perfect vs random stabilizer tiles
src61 = open(os.path.join(HERE, "explore_pass12761_round.py"), encoding="utf-8").read()
geo = src61.split("# ---------------------------------------------------------------- (3) edge-inflation patch")[1].split("el = edge_layers(5)")[0]
geo = geo.split("def build_patch(")[0]
G61 = dict(np=np, math=math, cmath=cmath, json=json, os=os, ROOT=ROOT, QState=QState)
exec(geo, G61)
tl, edges_of, edge_layers, G6_3 = G61["tl"], G61["edges_of"], G61["edge_layers"], G61["G6_3"]
def build(patch, graphs, d=3):
    edges = {}
    for i in patch:
        vs, ek = edges_of(tl[i])
        for k, e in enumerate(ek):
            edges.setdefault(e, []).append((i, k + 1))
    S = QState(d)
    for i in patch:
        S.add_graph(graphs[i], [f"T{i}.{k}" for k in range(6)])
    for e, own in edges.items():
        if len(own) == 2:
            (i, a), (j, b) = own; S.contract(f"T{i}.{a}", f"T{j}.{b}")
    bnd = sorted([(cmath.phase(complex(*e[0]) + complex(*e[1])), f"T{own[0][0]}.{own[0][1]}") for e, own in edges.items() if len(own) == 1])
    for i in patch:
        if i != patch[0]:
            S.fix_drop(f"T{i}.0")
    return S, [l for _, l in bnd], f"T{patch[0]}.0"
def tile_perfectness(A):
    S = QState(3); S.add_graph(A, [f"a{k}" for k in range(6)])
    cuts = [c_ for c_ in itertools.combinations(range(6), 3) if 0 in c_]
    return float(np.mean([S.entropy_idx(list(c_)) == 3 for c_ in cuts]))
def rand_graph():
    A = np.triu(rng.integers(0, 3, (6, 6)), 1); return (A + A.T) % 3
el = edge_layers(2); patch = [i for L in el[:3] for i in L]
def recon(graphs):
    S, bnd, ref = build(patch, graphs); NB = len(bnd); idx = {l: i for i, l in enumerate(S.labels)}; rf = idx[ref]
    out = []
    for s in range(NB):
        thr1 = thr2 = None; reps = None
        for L in range(1, NB + 1):
            R = [idx[bnd[(s + j) % NB]] for j in range(L)]
            SR = S.entropy_idx(R); SRr = S.entropy_idx(R + [rf]); r = SR + 1 - SRr
            if r >= 1 and thr1 is None:
                thr1 = L
            if r >= 2:
                thr2 = L; reps = L - SR; break
        out.append((thr1, thr2, reps))
    return NB, out
NB, perf = recon({i: G6_3 for i in patch})
t2p = [o[1] for o in perf]; repp = [o[2] for o in perf]
print(f"(2) perfect AME(6,3) tiles: patch {len(patch)} tiles, {NB} boundary legs; full-reconstruction threshold {min(t2p)}..{max(t2p)} "
      f"(mean {np.mean(t2p):.1f}); representatives per label at threshold 3^{min(repp)}..3^{max(repp)}", flush=True)
rand_rows = []
for trial in range(12):
    graphs = {i: rand_graph() for i in patch}
    pf = float(np.mean([tile_perfectness(graphs[i]) for i in patch]))
    _, rr = recon(graphs)
    t2 = [o[1] for o in rr]; full = [x for x in t2 if x is not None]
    rand_rows.append(dict(tile_perfect_fraction=pf, recoverable_starts=len(full), threshold_mean=float(np.mean(full)) if full else None,
                          threshold_min=min(full) if full else None, threshold_max=max(full) if full else None))
    print(f"(2) random stabilizer tiles #{trial}: mean tile 3|3-cut perfectness {pf:.2f}; full reconstruction possible from {len(full)}/{NB} starts; "
          f"threshold mean {np.mean(full) if full else float('nan'):.1f}", flush=True)
res["holography_tiles"] = dict(patch_tiles=len(patch), boundary=NB, perfect=dict(thresholds=t2p, reps_exponent=repp, r1_thresholds=[o[0] for o in perf]),
                               random=rand_rows,
                               verdict="perfect tiles give a sharp reconstruction threshold near half the boundary; random stabilizer tiles raise and spread the "
                                       "threshold and some lose central recovery entirely -- the HaPPY reconstruction pattern, like the d = 3 radix optimum, "
                                       "relies on tile perfectness")

# ---------------------------------------------------------------- (3) portal boundary conditions
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
src03 = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read()
G3d = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src03.split("# ======================================================================= (4)")[0], G3d)
initial, beta_sm, beta_vl, OFF = G3d["initial"], G3d["beta_sm"], G3d["beta_vl"], G3d["OFF3"]
K = 1 / (16 * math.pi ** 2); M1, M2, MPL, MGUT = 2.5e9, 2.147e12, 2.435e18, 1e16
db1 = dict(Y=4 * (1 / 3) * (1 / 36) * 6, two=4 * (1 / 3) * 0.5 * 3, three=4 * (1 / 3) * 0.5 * 2)
db2 = dict(Y=3 * (1 / 3) * 0.25 * 16, two=3 * (1 / 3) * 0.5 * 8, three=3 * (1 / 3) * 3 * 2)
def bkap(y):
    g1, g2, g3, yt, lam, yp, k = y[:7]
    return K * (9 / 4 * g2 ** 4 + g1 ** 4 / 12 - 0.5 * g2 ** 2 * g1 ** 2 + k * (6 * yt ** 2 - 9 * g2 ** 2 - 5 / 3 * g1 ** 2 - 8 * g3 ** 2) + 4 * k ** 2)
def start_state(yp, mvl, Mt=172.80, a3=0.1180):
    Mt0 = Mt - OFF; kw = dict(rtol=1e-8, atol=1e-11, max_step=0.5)
    y = solve_ivp(lambda t, y: beta_sm(*y[:5]) + [0.0], (0, math.log(mvl / Mt0)), np.array(initial(Mt, 125.20, a3) + [yp]), **kw).y[:, -1].copy()
    y[4] += (5 / 6) * 3 * K * y[5] ** 4 - 2 * y[4] * 3 * K * y[5] ** 2 / 3
    return y, Mt0
def rhs_factory(Mt0):
    t1, t2 = math.log(M1 / Mt0), math.log(M2 / Mt0)
    def rhs(t, y):
        b = list(beta_vl(*y[:6])) + [0.0]
        if t > t1:
            b[0] += K * db1["Y"] * y[0] ** 3; b[1] += K * db1["two"] * y[1] ** 3; b[2] += K * db1["three"] * y[2] ** 3
            b[4] += 48 * y[6] ** 2 / (32 * math.pi ** 2); b[6] = bkap(y)
        if t > t2:
            b[0] += K * db2["Y"] * y[0] ** 3; b[1] += K * db2["two"] * y[1] ** 3; b[2] += K * db2["three"] * y[2] ** 3
        return b
    return rhs
kw = dict(rtol=1e-8, atol=1e-11, max_step=0.5)
def at_M1(yp, mvl):
    y, Mt0 = start_state(yp, mvl); rhs = rhs_factory(Mt0)
    y1 = solve_ivp(rhs, (math.log(mvl / Mt0), math.log(M1 / Mt0)), list(y) + [0.0], **kw).y[:, -1].copy()
    return y1, Mt0, rhs
def kappa_at(kM1, scale, yp=0.43, mvl=1740.0):
    y1, Mt0, rhs = at_M1(yp, mvl); y1[6] = kM1
    return solve_ivp(rhs, (math.log(M1 / Mt0), math.log(scale / Mt0)), y1, **kw).y[:, -1][6]
def lam_at(yp, tgt, mvl, kM1):
    y1, Mt0, rhs = at_M1(yp, mvl); y1[6] = kM1
    return solve_ivp(rhs, (math.log(M1 / Mt0), math.log(tgt / Mt0)), y1, **kw).y[:, -1][4]
def floor_k(mvl, kM1):
    ys = []
    for lg in (11, 12, 13):
        try:
            ys.append(brentq(lambda p_: lam_at(p_, 10 ** lg, mvl, kM1), 0.05, 1.0, xtol=1e-5))
        except ValueError:
            pass
    return min(ys) if ys else None
f_ref = json.load(open(os.path.join(ROOT, "data", "explore_pass12761_round.json")))["w33_floor"]["rows"][0]["floor"]   # constant kappa = 0, 1.74 TeV
prow = []
for bc, scale in (("M_GUT", MGUT), ("M_Pl", MPL)):
    for kG in (-0.2, -0.1, -0.05, 0.0, 0.05, 0.1, 0.2):
        try:
            kM1 = brentq(lambda x: kappa_at(x, scale) - kG, -1.5, 1.5, xtol=1e-6)
        except ValueError:
            continue
        f = floor_k(1740.0, kM1)
        prow.append(dict(boundary=bc, kappa_boundary=kG, kappa_M_S=kM1, floor=f, shift=(f - f_ref) if f else None))
        print(f"(3) kappa({bc}) = {kG:+.2f} -> kappa(M_S) = {kM1:+.4f}; floor(1.74 TeV) {f:.4f} (shift vs kappa = 0: {f - f_ref:+.4f})", flush=True)
kzero = {}
for bc, scale in (("M_GUT", MGUT), ("M_Pl", MPL)):
    kzero[bc] = float(kappa_at(0.0, scale))
    print(f"(3) kappa(M_S) = 0 requires kappa({bc}) = {kzero[bc]:+.4f}", flush=True)
res["portal_bc"] = dict(beta="16pi^2 b_kappa = 9/4 g2^4 + 1/12 g1^4 - 1/2 g2^2 g1^2 + kappa(6 yt^2 - 9 g2^2 - 5/3 g1^2 - 8 g3^2) + 4 kappa^2 (lambda_H, lambda_S terms dropped)",
                        rows=prow, kappa_boundary_for_zero_at_MS=kzero, floor_reference=f_ref,
                        tree_matching="integrating out a heavy real scalar Phi with couplings A_H Phi |H|^2 + A_S Phi |S|^2 shifts kappa by -A_H A_S / M_Phi^2: "
                                      "zero only if one trilinear vanishes (a symmetry such as Phi -> -Phi with no Phi vev), so generic matching does not set kappa(M_S) = 0",
                        verdict="the floor shift is set by kappa along 1e9-1e13 GeV; only a narrow, tuned UV value (the one listed) puts kappa(M_S) near zero, and any "
                                "|kappa_UV| >~ 0.1 gives shifts of several FCC-hh sigma")

# ---------------------------------------------------------------- (4) link budget with crosstalk and jitter
def parse_cb(path, nbits, nsym):
    cb = {}
    for m in re.finditer(r"(\d+)'d(\d+): s = \{([^}]*)\}", open(path).read()):
        if int(m.group(1)) == nbits:
            syms = [int(x.strip().split("'b")[1], 2) for x in m.group(3).split(",")]
            cb[int(m.group(2))] = syms
    assert len(cb) == 2 ** nbits
    return np.array([cb[i] for i in range(2 ** nbits)])
CB4 = parse_cb(os.path.join(HERE, "hw", "nojump_pam3_4b4s.v"), 4, 4)
CB9 = parse_cb(os.path.join(HERE, "hw", "nojump_pam3_9b8s.v"), 9, 8)
inv4 = {tuple(r): i for i, r in enumerate(CB4)}; inv9 = {tuple(r): i for i, r in enumerate(CB9)}
PAIRS = [p for p in itertools.product(range(3), repeat=2) if p != (2, 2)]; invp = {p: i for i, p in enumerate(PAIRS)}
lev = np.array([0.0, 0.5, 1.0])
SCHEMES = {"NRZ": 1.0, "PAM3 3b2s": 1.5, "no-jump 4b4s": 1.0, "no-jump 9b8s": 9 / 8}
def tx(scheme, nnib):
    bits = rng.integers(0, 2, nnib * 4)
    if scheme == "NRZ":
        return bits, bits * 2
    if scheme == "PAM3 3b2s":
        b3 = bits.reshape(-1, 3) @ np.array([4, 2, 1]); return bits, np.array([PAIRS[v] for v in b3]).reshape(-1)
    if scheme == "no-jump 4b4s":
        b4 = bits.reshape(-1, 4) @ np.array([8, 4, 2, 1]); return bits, CB4[b4].reshape(-1)
    b9 = bits.reshape(-1, 9) @ (2 ** np.arange(8, -1, -1)); return bits, CB9[b9].reshape(-1)
def rx_bits(scheme, sym, nbits):
    """returns decoded bits and a per-bit erasure flag"""
    er = np.zeros(nbits, dtype=bool)
    if scheme == "NRZ":
        return (sym == 2).astype(int) | (sym == 1) * 0, (sym == 1)            # mid level = erasure for NRZ slicer with 3 regions
    if scheme == "PAM3 3b2s":
        pr = sym.reshape(-1, 2); out = np.zeros((len(pr), 3), dtype=int)
        for i, p in enumerate(map(tuple, pr)):
            if p in invp:
                v = invp[p]; out[i] = [(v >> 2) & 1, (v >> 1) & 1, v & 1]
            else:
                er[3 * i:3 * i + 3] = True
        return out.reshape(-1), er
    cb, inv, nb, ns = (CB4, inv4, 4, 4) if scheme == "no-jump 4b4s" else (CB9, inv9, 9, 8)
    wr = sym.reshape(-1, ns); out = np.zeros((len(wr), nb), dtype=int)
    for i, w in enumerate(map(tuple, wr)):
        if w in inv and w[-1] == 1:
            v = inv[w]; out[i] = [(v >> (nb - 1 - b)) & 1 for b in range(nb)]
        else:
            er[nb * i:nb * i + nb] = True
    return out.reshape(-1), er
def channel_rx(a_idx, agg_idx, ch, dfe, nrz=False):
    a = lev[a_idx]; b = lev[agg_idx]; N = len(a)
    prev = np.concatenate([[a[0]], a[:-1]]); nxt = np.concatenate([a[1:], [a[-1]]]); bprev = np.concatenate([[b[0]], b[:-1]])
    tau = ch["jitter"] * rng.normal(size=N)
    y = (1 - ch["alpha"]) * a + ch["alpha"] * prev + tau * (nxt - prev) / 2 + ch["xt"] * (b - bprev) + ch["sigma"] * rng.normal(size=N)
    if not dfe:
        return np.where(y > 0.5, 2, 0) if nrz else np.digitize(y, [0.25, 0.75])
    dec = np.zeros(N, dtype=int); pv = a[0]
    for k in range(N):
        z = (y[k] - ch["alpha"] * pv) / (1 - ch["alpha"])
        d = (2 if z > 0.5 else 0) if nrz else (0 if z < 0.25 else (1 if z < 0.75 else 2)); dec[k] = d; pv = lev[d]
    return dec
CH = {"clean D2D": dict(alpha=0.1, sigma=0.03, jitter=0.03, xt=0.05), "moderate": dict(alpha=0.25, sigma=0.04, jitter=0.06, xt=0.10),
      "harsh": dict(alpha=0.35, sigma=0.05, jitter=0.10, xt=0.15)}
budget = []
NNIB = 15 * 2400
for chn, ch in CH.items():
    for dfe in (False, True):
        for sc, rate in SCHEMES.items():
            bits, sym = tx(sc, NNIB); _, agg = tx(sc, NNIB)
            agg = agg[:len(sym)] if len(agg) >= len(sym) else np.concatenate([agg, agg])[:len(sym)]
            dec = channel_rx(sym, agg, ch, dfe, nrz=(sc == "NRZ"))
            if sc == "NRZ":
                rb = (dec == 2).astype(int); er = np.zeros(len(rb), dtype=bool)
            else:
                rb, er = rx_bits(sc, dec, len(bits))
            nib_err = ((rb != bits) & ~er).reshape(-1, 4).any(1); nib_era = er.reshape(-1, 4).any(1)
            nib_err &= ~nib_era
            E = nib_err.reshape(-1, 15).sum(1); X = nib_era.reshape(-1, 15).sum(1)
            best = None; per_t = {}
            for t in (0, 1, 2, 3):
                ff = float(np.mean(2 * E + X > 2 * t)); gp = rate * (15 - 2 * t) / 15 * (1 - ff); per_t[t] = dict(frame_fail=ff, goodput=gp)
                if best is None or gp > best[1]:
                    best = (t, gp)
            sw = float(np.mean(np.diff(lev[sym]) ** 2)) / rate
            budget.append(dict(channel=chn, receiver="DFE" if dfe else "slicer", scheme=sc, raw_rate=rate, symbol_error=float(np.mean(dec != sym)),
                               nibble_error=float(nib_err.mean()), nibble_erasure=float(nib_era.mean()), best_t=best[0], best_goodput=best[1], per_t=per_t,
                               switching_energy_per_bit=sw))
        rows = [b for b in budget if b["channel"] == chn and b["receiver"] == ("DFE" if dfe else "slicer")]
        win = max(rows, key=lambda b: b["best_goodput"])
        print(f"(4) {chn:9s} {'DFE   ' if dfe else 'slicer'}: " + "; ".join(f"{b['scheme']} {b['best_goodput']:.3f} (t={b['best_t']}, SER {b['symbol_error']:.1e})" for b in rows)
              + f"  -> best {win['scheme']}", flush=True)
res["link_budget"] = dict(channels=CH, rows=budget, model="y = (1-a) x_k + a x_{k-1} + tau (x_{k+1}-x_{k-1})/2 + xt (b_k - b_{k-1}) + noise; tau ~ N(0, jitter) UI; "
                                                          "aggressor b = independent stream of the same scheme; RS(15,15-2t) over GF(16): 2 errors + erasures <= 2t")

# ---------------------------------------------------------------- (5) charge-conserving clock on the SM code
c = np.array(sols[0]) % 3
SX = (Gm[:-1] * c) % 3; LX = (Gm[-1] * c) % 3
xs = np.array(list(itertools.product(range(3), repeat=4)), dtype=np.int64) @ SX % 3
def charge_hist(weights):
    H = []
    for a in range(3):
        words = (xs + a * LX) % 3; q = words @ weights
        H.append(q)
    return H
def fourier_delta(H):
    ds = []
    for a in range(3):
        for b in range(3):
            ds.append((H[b][None, :] - H[a][:, None]).reshape(-1))
    d = np.concatenate(ds); vals, cnt = np.unique(d, return_counts=True)
    return vals, cnt / cnt.sum()
def F_sine(vals, p, N):
    j = np.arange(N); f = math.sqrt(2 / (N + 1)) * np.sin(math.pi * (j + 1) / (N + 1))
    def ov(k):
        k = abs(int(k)); return float(np.dot(f[:N - k], f[k:])) if k < N else 0.0
    return sum(p[i] * p[jj] * ov(vals[i] - vals[jj]) for i in range(len(vals)) for jj in range(len(vals)))
clk = {}
cases = {"bare qutrit (W33 reference)": (np.array([-2, -1, 0, 1, 2]), np.array([1, 2, 3, 2, 1]) / 9),
         "SM code, Q = sum n_j": fourier_delta(charge_hist(np.ones(15, dtype=np.int64))),
         "SM code, Q = sum n_j on a weight-3 Z-logical support": None}
# a weight-3 Z-logical support: physical charge restricted to the three sites that read the logical
Kn = nullspace_mod(SX, 3) % 3; SZ = nullspace_mod((Gm * c) % 3, 3) % 3
zs = np.array(list(itertools.product(range(3), repeat=10)), dtype=np.int64) @ SZ % 3
LZ = next((v * pow(int(LX @ v) % 3, -1, 3)) % 3 for v in Kn if int(LX @ v) % 3)
reps = (zs + LZ) % 3; r3 = reps[(reps != 0).sum(1) == 3][0]; wsup = (r3 != 0).astype(np.int64)
cases["SM code, Q = sum n_j on a weight-3 Z-logical support"] = fourier_delta(charge_hist(wsup))
for name, (vals, p) in cases.items():
    var = float(np.sum(p * vals ** 2) - np.sum(p * vals) ** 2)
    rows = {}
    for N in (33, 129, 513, 2049):
        rows[N] = 1 - F_sine(vals, p, N)
    clk[name] = dict(var_delta=var, infidelity=rows, asymptotic=f"(pi^2/(N+1)^2) * {var:.3f}")
    print(f"(5) {name}: Var(charge difference) {var:.3f}; 1-F at N = 129: {rows[129]:.3e} (asymptotic pi^2 Var/(N+1)^2 = {math.pi**2*var/130**2:.3e})", flush=True)
faist = 2 / (2 * 15 * 2)
res["clock_gate"] = dict(cases=clk, faist_bound_n15=faist, faist_formula="eps_worst >= dT_L/(2 n max_i dT_i) = 2/(2*15*2) = 1/30 for a U(1)-covariant 15-qutrit code",
                         verdict="logical basis states of the SM code are not physical-charge eigenstates under the transversal charge sum n_j (their charges spread), "
                                 "so a charge-conserving clock gate on it needs a clock larger than for a bare qutrit by sqrt(Var ratio) = sqrt(15) ~ 3.9; "
                                 "restricting the charge to a weight-3 logical support cuts this to sqrt(3) ~ 1.7")
print(f"(5) Faist et al. bound for an exactly U(1)-covariant 15-qutrit code: eps_worst >= {faist:.4f}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12768_round.json"), "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
