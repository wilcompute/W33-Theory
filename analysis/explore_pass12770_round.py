r"""Pass 12770.
 (1) Finite-size scaling of the leading Z3 gauge-Higgs model (unitary gauge) for SM-code vertices (K/J = 4.083) vs Golay (K/J = 1036):
     triangular ladders with 5, 9, 13 links (open) and the 2x2 triangular torus (12 links); fidelity-susceptibility peak per link vs size, and on
     the torus the twisted-boundary (Z3 flux through a handle) energy as a Higgs/topological stiffness.
 (2) Third E6 portal invariant: index exchange I_x = Phi-bar^i Phi_j Psi-bar^{jk} Psi_{ik} (SU(27)-invariant, carries 650 together with 1 and 78
     pieces) for H in the 10 of the 27 and the (3,2,1/6) states of 351' (not a 27bar weight, so no subtraction): per copy class its |H|^2|S|^2
     coefficient range; the one-sigma region in (lambda_1, lambda_78, lambda_x).
 (3) Flipped-embedding third-order virtual coefficients: O_ledq : O_lequ(1,3) : O_LNLe; pion leptonic decay (eps_P ~ C_lequ1 - C_ledq, chirally
     enhanced) vs beta-decay scalar (eps_S ~ C_lequ1 + C_ledq) reading of the ratio.
 (4) Equaliser-aware chiplet: 1-tap DFE with error propagation as a two-state Markov chain (p0 after a correct decision, p1 after an error),
     nibble errors with interleaving, RS(15,15-2t), tap energy 10 (optimistic) or 83 fJ/bit (Shahramian & Chan Carusone JSSC 2015 low end).
 (5) Wedge cross-section: per-leg essentiality (interior legs separated from endpoints) vs perfectness of the leg's tile, random stabilizer tiles.
usage: py -3 analysis/explore_pass12770_round.py"""
import json, math, os, sys, itertools, io, contextlib, warnings, cmath, re
import numpy as np
from fractions import Fraction
from collections import Counter
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import rank_mod, QState
res = {}
rng = np.random.default_rng(12770)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, W15, nuc, Gm, sols, field, colour = G["nullspace_mod"], G["W15"], G["nuc"], G["Gm"], G["sols"], G["field"], G["colour"]
W = np.array(W15); c = np.array(sols[0]) % 3
R69 = json.load(open(os.path.join(ROOT, "data", "explore_pass12769_round.json")))

# ---------------------------------------------------------------- (1) finite-size scaling
from scipy.sparse.linalg import eigsh, LinearOperator
def ladder(L):
    t = lambda i: i; b = lambda i: L + i; E = []; idx = {}
    def add(u, v):
        idx[(u, v)] = len(E); E.append((u, v))
    for i in range(L):
        add(t(i), b(i))
    for i in range(L - 1):
        add(t(i), t(i + 1)); add(b(i), b(i + 1)); add(t(i), b(i + 1))
    F = []
    for i in range(L - 1):
        F.append([(idx[(t(i), b(i))], 1), (idx[(b(i), b(i + 1))], 1), (idx[(t(i), b(i + 1))], -1)])
        F.append([(idx[(t(i), t(i + 1))], 1), (idx[(t(i + 1), b(i + 1))], 1), (idx[(t(i), b(i + 1))], -1)])
    return len(E), F, []
def torus22():
    V = {(i, j): 2 * i + j for i in range(2) for j in range(2)}; E = []; idx = {}
    for (i, j) in V:
        for d, (di, dj) in (("x", (1, 0)), ("y", (0, 1)), ("d", (1, 1))):
            idx[((i, j), d)] = len(E); E.append(((i, j), d))
    F = []
    for (i, j) in V:
        vx = ((i + 1) % 2, j); vy = (i, (j + 1) % 2)
        F.append([(idx[((i, j), "x")], 1), (idx[(vx, "y")], 1), (idx[((i, j), "d")], -1)])
        F.append([(idx[((i, j), "y")], 1), (idx[(vy, "x")], 1), (idx[((i, j), "d")], -1)])
    seam = [idx[((1, j), d)] for j in range(2) for d in ("x", "d")]          # links crossing the x seam
    return len(E), F, seam
def model(NL, F, seam, twist=False):
    states = np.array(list(itertools.product(range(3), repeat=NL)), dtype=np.int8)
    plaq = np.zeros(len(states))
    for f in F:
        tot = np.zeros(len(states), dtype=np.int64)
        for n, sg in f:
            tot += sg * states[:, n]
        plaq += np.cos(2 * math.pi * (tot % 3) / 3)
    shift = np.zeros(NL)
    if twist:
        shift[seam] = 1
    link = np.cos(2 * math.pi * (states.astype(float) + shift[None, :]) / 3).sum(1)
    return plaq, link
def ground(plaq, link, NL, K, J, h, v0=None):
    diag = -2 * K * plaq - 2 * J * link; dim = len(diag)
    def mv(x):
        X = x.reshape([3] * NL); acc = np.zeros_like(X)
        for ax in range(NL):
            acc += np.roll(X, 1, axis=ax) + np.roll(X, -1, axis=ax)
        return diag * x - h * acc.reshape(-1)
    w, v = eigsh(LinearOperator((dim, dim), matvec=mv, dtype=float), k=1, which="SA", v0=v0, tol=1e-10, maxiter=6000)
    return w[0], v[:, 0]
geoms = {"ladder L=2 (5 links)": ladder(2), "ladder L=3 (9 links)": ladder(3), "ladder L=4 (13 links)": ladder(4), "torus 2x2 (12 links)": torus22()}
RAT = {"SM code": 4.083333, "Golay g/D=0.1": 1035.72241183}
hs = np.exp(np.linspace(math.log(0.004), math.log(2.0), 22))
fss = {}
for gname, (NL, F, seam) in geoms.items():
    plaq, link = model(NL, F, seam)
    plaqT, linkT = model(NL, F, seam, twist=True) if seam else (None, None)
    for rname, r in RAT.items():
        J = 1.0 / r; rows = []; v0 = None; vT = None; prevv = None
        for h in hs:
            e0, v = ground(plaq, link, NL, 1.0, J, h, v0); v0 = v
            row = dict(h=float(h), E0=float(e0))
            if seam:
                eT, vT = ground(plaqT, linkT, NL, 1.0, J, h, vT); row["twist_gap"] = float(eT - e0)
            if prevv is not None:
                ov = abs(float(np.dot(prevv, v))); rows[-1]["chi_F"] = 2 * (1 - ov) / (h - rows[-1]["h"]) ** 2 / NL
            prevv = v; rows.append(row)
        pk = max(rows[:-1], key=lambda z: z["chi_F"])
        fss[f"{gname} | {rname}"] = dict(links=NL, rows=rows, peak_h=pk["h"], peak_chi=pk["chi_F"])
        tw = f"; twist gap at h=0.08 {rows[0]['twist_gap']:.2e}, at h=2 {rows[-1]['twist_gap']:.2e}" if seam else ""
        print(f"(1) {gname:22s} {rname:14s}: chi_F/link peak {pk['chi_F']:.2f} at h/K = {pk['h']:.2f}{tw}", flush=True)
growth = {}
for rname in RAT:
    pts = [(fss[f"{g} | {rname}"]["links"], fss[f"{g} | {rname}"]["peak_chi"]) for g in geoms if g.startswith("ladder")]
    xs, ys = zip(*pts); sl = np.polyfit(np.log(xs), np.log(ys), 1)[0]; growth[rname] = float(sl)
    print(f"(1) {rname}: ladder chi_F/link peak vs links {pts} -> growth exponent d ln chi / d ln N = {sl:.2f}", flush=True)
res["finite_size"] = dict(rows=fss, growth_exponent=growth,
                          verdict="ladders are quasi-one-dimensional: the Golay peak per link falls ~1/N (total ~ constant), the SM-code peak per link stays ~1 "
                                  "(extensive smooth crossover); the seam twist is a pure gauge transformation on the 2x2 torus (zero gap, no information) -- "
                                  "the topological test is the 9-level degeneracy in explore_pass12770_torus.py")

# ---------------------------------------------------------------- (2) index-exchange E6 invariant
s12 = 1 / math.sqrt(12)
w27 = [np.array(list(np.array(w) / 2) + [s12]) for w in itertools.product((1, -1), repeat=5) if list(w).count(-1) % 2 == 0]
ten = []
for i in range(5):
    for sg in (1, -1):
        v = np.zeros(6); v[i] = sg; v[5] = -2 * s12; ten.append(v)
w27 += ten; w27.append(np.array([0, 0, 0, 0, 0, 4 * s12]))
A = np.array([list(w) for w in W15] + [list(nuc)], float); yv = np.array([field(tuple(w))["Y"] for w in W15] + [0.0])
ycoef, *_ = np.linalg.lstsq(A, yv, rcond=None)
Yof = lambda lam: float(2 * ycoef @ lam[:5]); T3 = lambda lam: float((lam[3] - lam[4]) / 2)
key = lambda v: tuple(np.round(v, 6))
pairs = {}
for i in range(27):
    for j in range(i, 27):
        pairs.setdefault(key(w27[i] + w27[j]), []).append((i, j))
bar27 = set(key(-w) for w in w27)
B = np.array([[1, -1, 0, 0, 0, 0], [0, 1, -1, 0, 0, 0], [0, 0, 0, 1, -1, 0]], float)
Pnon = np.eye(6) - B.T @ np.linalg.pinv(B @ B.T) @ B
Hidx = [i for i in range(27) if any(np.allclose(w27[i], t) for t in ten) and abs(Yof(w27[i]) - 0.5) < 1e-9]
classes = {}
for k_, prs in pairs.items():
    mu = np.array(k_)
    if not (abs(Yof(mu) - 1 / 6) < 1e-9 and abs(abs(T3(mu)) - 0.5) < 1e-9):
        continue
    assert k_ not in bar27
    o78 = round(float((Pnon @ w27[Hidx[0]]) @ (Pnon @ mu)), 4)
    # I_x eigenvalues on this weight space, averaged over the two H components (pair basis is an eigenbasis)
    vals = []
    for (a, b) in prs:
        vals.append(float(np.mean([(1.0 if a == b == h else (0.5 if h in (a, b) else 0.0)) for h in Hidx])))
    classes.setdefault(o78, []).extend(vals)
ix = {str(k): dict(states=len(v), Ix_values=sorted(set(round(x, 4) for x in v)), Ix_mean=float(np.mean(v))) for k, v in classes.items()}
print(f"(2) H components (Hu doublet in the 10): {len(Hidx)}; per 78-overlap class, I_x |H|^2|S|^2 coefficients: {ix}", flush=True)
win = R69["e6_portal"]["window"]["one_sigma_kappa_GUT"]
res["e6_index_exchange"] = dict(classes=ix, window=win,
                                region="for every class c and every I_x eigenvalue x in it: lambda_1 + lambda_78 * O78_c + lambda_x * x in " + str(win),
                                verdict="the index-exchange invariant distinguishes the copies: I_x = 0 on the -5/6 class and 1/4 on the +7/6 class, so the one-sigma region is lambda_1 - 5/6 lambda_78 in W and lambda_1 + 7/6 lambda_78 + lambda_x/4 in W: |2 lambda_78 + lambda_x/4| <= 0.04, a correlated band instead of the Pass 12769 bound |lambda_78| <= 0.02 (which holds only if lambda_x = 0)")

# ---------------------------------------------------------------- (3) flipped virtual coefficients
SX = (Gm[:-1] * c) % 3; LX = (Gm[-1] * c) % 3
Kn = nullspace_mod(SX, 3) % 3; SZ = nullspace_mod((Gm * c) % 3, 3) % 3
LZ = next((v * pow(int(LX @ v) % 3, -1, 3)) % 3 for v in Kn if int(LX @ v) % 3)
zs = np.array(list(itertools.product(range(3), repeat=10)), dtype=np.int64) @ SZ % 3
def nviol(e):
    return int(((SX @ e) % 3 != 0).sum())
sig = lambda w: (w[0], w[1], w[2], -w[4], -w[3])
def coeffs(labeler, logical_label):
    out = Counter(); tot = Fraction(0)
    for b in (1, 2):
        Vz = (zs + b * LZ) % 3
        for v in Vz[(Vz != 0).sum(1) == 3]:
            sup = list(np.nonzero(v)[0]); cf = Fraction(0)
            for order in itertools.permutations(sup):
                e = np.zeros(15, dtype=np.int64); den = 1
                for k in range(2):
                    e[order[k]] = v[order[k]]; den *= nviol(e)
                cf += Fraction(1, den)
            items = [("" if v[j] == 1 else "~") + field(labeler(W15[j]))["field"] for j in sup] + [("" if b == 1 else "~") + logical_label]
            out[" ".join(sorted(items))] += cf; tot += cf
    return out, tot
fl, ftot = coeffs(sig, field(sig(tuple(nuc)))["field"])
NAMES = {"Q d^c ~L ~e^c": "O_ledq", "L e^c ~Q ~d^c": "O_ledq h.c.", "~L ~Q ~e^c ~u^c": "O_lequ", "L Q e^c u^c": "O_lequ h.c.",
         "L L e^c nu^c": "O_LNLe", "~L ~L ~e^c ~nu^c": "O_LNLe h.c."}
named = {NAMES[k]: str(v) for k, v in fl.items() if k in NAMES}
c_ledq = fl.get("Q d^c ~L ~e^c", 0) + fl.get("L e^c ~Q ~d^c", 0); c_lequ = fl.get("~L ~Q ~e^c ~u^c", 0) + fl.get("L Q e^c u^c", 0)
c_lnle = fl.get("L L e^c nu^c", 0) + fl.get("~L ~L ~e^c ~nu^c", 0)
epsP = c_lequ - c_ledq; epsS = c_lequ + c_ledq
res["flipped_virtual"] = dict(named=named, total=str(ftot), neutral_share=float(sum(v for k, v in fl.items() if k in NAMES) / ftot),
                              ratio_ledq_lequ_LNLe=[str(c_ledq / c_lnle), str(c_lequ / c_lnle), "1"], epsP_combination=str(epsP), epsS_combination=str(epsS),
                              verdict="pion leptonic decay constrains eps_P ~ C_lequ1 - C_ledq (chirally enhanced, |eps_P| < 2.8e-4); beta decay constrains "
                                      "eps_S ~ C_lequ1 + C_ledq; equal toy coefficients would cancel eps_P exactly")
print(f"(3) flipped code, third order: {named}; total {ftot}; C_ledq : C_lequ : C_LNLe = {c_ledq} : {c_lequ} : {c_lnle} -> eps_P ~ {epsP}, eps_S ~ {epsS}", flush=True)

# ---------------------------------------------------------------- (4) DFE Markov chiplet
from scipy.stats import norm
src68 = open(os.path.join(HERE, "explore_pass12768_round.py"), encoding="utf-8").read()
part = src68.split("# ---------------------------------------------------------------- (4) link budget with crosstalk and jitter")[1].split("CH = {")[0]
GL = dict(np=np, math=math, os=os, re=re, itertools=itertools, HERE=HERE, rng=np.random.default_rng(127704))
exec(part, GL)
tx, SCHEMES, lev = GL["tx"], GL["SCHEMES"], GL["lev"]
CH = {"clean D2D": dict(alpha=0.1, sigma=0.03, jitter=0.03, xt=0.05), "moderate": dict(alpha=0.25, sigma=0.04, jitter=0.06, xt=0.10),
      "harsh": dict(alpha=0.35, sigma=0.05, jitter=0.10, xt=0.15)}
def pe_slice(sc, cur, mean, sd):
    if sc == "NRZ":
        return np.where(cur > 0.5, norm.cdf((0.5 - mean) / sd), norm.sf((0.5 - mean) / sd))
    lo = norm.cdf((0.25 - mean) / sd); hi = norm.sf((0.75 - mean) / sd)
    return np.where(cur < 0.25, 1 - lo, np.where(cur > 0.75, 1 - hi, lo + hi))
def p0p1(sc, ch, n=240000):
    nn_ = 9 * (n // 36 + 1)
    _, a_idx = tx(sc, nn_); _, b_idx = tx(sc, nn_); m = min(len(a_idx), len(b_idx)) - 2
    a = lev[a_idx[:m + 2]]; b = lev[b_idx[:m + 2]]
    prev, cur, nxt = a[:-2], a[1:-1], a[2:]; bp, bc = b[:-2], b[1:-1]
    sd = np.sqrt(ch["sigma"] ** 2 + (ch["jitter"] * (nxt - prev) / 2) ** 2) / (1 - ch["alpha"])
    base = cur + ch["xt"] * (bc - bp) / (1 - ch["alpha"])
    p0 = float(np.mean(pe_slice(sc, cur, base, sd)))
    step = 1.0 if sc == "NRZ" else 0.5
    p1s = []
    for sgn in (1, -1):
        wrong = prev + sgn * step
        ok = (wrong >= -1e-9) & (wrong <= 1 + 1e-9)
        shift = ch["alpha"] * (prev - wrong) / (1 - ch["alpha"])
        p1s.append(np.where(ok, pe_slice(sc, cur, base + shift, sd), np.nan))
    p1 = float(np.nanmean(np.vstack(p1s)))
    return p0, p1
def p_nibble(sc, p0, p1):
    pi0 = 1 - p0 / (1 - p1 + p0)
    allok = lambda ns: pi0 * (1 - p0) ** (ns - 1)
    if sc in ("NRZ", "no-jump 4b4s"):
        return 1 - allok(4)
    if sc == "PAM3 3b2s":
        return 2 * (1 - allok(2))
    return (4 / 9) * 3 * (1 - allok(8))
def frame_fail(pn, t):
    return sum(math.comb(15, e) * pn ** e * (1 - pn) ** (15 - e) for e in range(t + 1, 16))
codec_cells = {"NRZ": (0, 1), "PAM3 3b2s": (30, 3), "no-jump 4b4s": (128, 4), "no-jump 9b8s": (1456, 9)}
EQ = json.load(open(os.path.join(ROOT, "data", "explore_pass12768_eqrate.json")))["switching_energy_per_bit"]
CV2 = 16.0
def rs_energy(t):
    return 0.0 if t == 0 else (187 * t + 596 * t * t) * 0.5 * 0.25 / (4 * (15 - 2 * t))
dfe_rows = []; best = {}
for chn, ch0 in CH.items():
    for sc, rate in SCHEMES.items():
        bd = 1.0 / rate
        ch = dict(alpha=min(0.6, ch0["alpha"] * bd), sigma=ch0["sigma"] * math.sqrt(bd), jitter=ch0["jitter"] * bd, xt=ch0["xt"] * bd)
        p0, p1 = p0p1(sc, ch); pn = min(1.0, p_nibble(sc, p0, p1))
        for t in (0, 1, 2, 3):
            ff = frame_fail(pn, t); ber = ff * (t + 1) / (2 * (15 - 2 * t)) if t else ff / 30
            cells, nb = codec_cells[sc]
            for tap in (10.0, 83.0):
                e = (CV2 * EQ[sc] + cells * 0.5 * 0.25 / nb + rs_energy(t) + tap) / ((15 - 2 * t) / 15 if t else 1.0)
                dfe_rows.append(dict(channel=chn, scheme=sc, t=t, tap_fJ=tap, p0=p0, p1=p1, burst_mean=1 / (1 - p1) if p1 < 1 else None, nibble_p=pn,
                                     post_fec_ber=ber, fJ_per_bit=e))
    for tgt in (1e-12, 1e-15):
        for tap in (10.0, 83.0):
            ok = [r for r in dfe_rows if r["channel"] == chn and r["tap_fJ"] == tap and r["post_fec_ber"] <= tgt]
            k = f"{chn} @ {tgt:.0e}, tap {tap:.0f} fJ"
            best[k] = (lambda b: dict(scheme=b["scheme"], t=b["t"], fJ_per_bit=b["fJ_per_bit"], p0=b["p0"], p1=b["p1"]))(min(ok, key=lambda r: r["fJ_per_bit"])) if ok else None
            print(f"(4) {k}: " + (f"{best[k]['scheme']} + DFE + RS t={best[k]['t']} at {best[k]['fJ_per_bit']:.1f} fJ/bit (p0 {best[k]['p0']:.1e}, p1 {best[k]['p1']:.1e})" if best[k] else "none"), flush=True)
for chn in CH:
    print(f"    {chn}: DFE p0/p1 " + ", ".join(f"{r['scheme']} {r['p0']:.1e}/{r['p1']:.1e}" for r in dfe_rows if r["channel"] == chn and r["t"] == 0 and r["tap_fJ"] == 10.0), flush=True)
res["dfe_chiplet"] = dict(rows=dfe_rows, best=best, assumptions="1-tap DFE, errors propagate to the next decision only (two-state Markov chain); interleaving deep enough that "
                                                                  "nibble errors are independent across a codeword; equal bit rate; CV^2 = 16 fJ")

# ---------------------------------------------------------------- (5) wedge cross-section
src61 = open(os.path.join(HERE, "explore_pass12761_round.py"), encoding="utf-8").read()
geo = src61.split("# ---------------------------------------------------------------- (3) edge-inflation patch")[1].split("el = edge_layers(5)")[0].split("def build_patch(")[0]
G61 = dict(np=np, math=math, cmath=cmath, json=json, os=os, ROOT=ROOT, QState=QState)
exec(geo, G61)
tl, edges_of, edge_layers, G6_3 = G61["tl"], G61["edges_of"], G61["edge_layers"], G61["G6_3"]
def build(patch, graphs):
    edges = {}
    for i in patch:
        vs, ek = edges_of(tl[i])
        for k, e in enumerate(ek):
            edges.setdefault(e, []).append((i, k + 1))
    S = QState(3)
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
el = edge_layers(2); patch = [i for L in el[:3] for i in L]; layer_of = {i: n for n, L in enumerate(el[:3]) for i in L}
def perfectness(A):
    S = QState(3); S.add_graph(A, [f"a{k}" for k in range(6)])
    return float(np.mean([S.entropy_idx(list(c_)) == 3 for c_ in itertools.combinations(range(6), 3) if 0 in c_]))
def rand_graph():
    A = np.triu(rng.integers(0, 3, (6, 6)), 1); return (A + A.T) % 3
from scipy.stats import spearmanr
wedge = []
for trial in range(8):
    graphs = {i: rand_graph() for i in patch}; pf = {i: perfectness(graphs[i]) for i in patch}
    S, bnd, ref = build(patch, graphs); NB = len(bnd); idx = {l: i for i, l in enumerate(S.labels)}; rf = idx[ref]
    r_of = lambda R: S.entropy_idx(R) + 1 - S.entropy_idx(R + [rf])
    ess_all = np.zeros(NB); ess_int = np.zeros(NB); endp = np.zeros(NB)
    for s in range(NB):
        L = next(L for L in range(1, NB + 1) if r_of([idx[bnd[(s + j) % NB]] for j in range(L)]) >= 2)
        R = [idx[bnd[(s + j) % NB]] for j in range(L)]
        endp[s % NB] += 1; endp[(s + L - 1) % NB] += 1
        for q in range(L):
            if r_of(R[:q] + R[q + 1:]) < 2:
                ess_all[(s + q) % NB] += 1
                if 0 < q < L - 1:
                    ess_int[(s + q) % NB] += 1
    tile = [int(l.split(".")[0][1:]) for l in bnd]
    leg_pf = np.array([pf[t] for t in tile]); leg_layer = np.array([layer_of[t] for t in tile])
    rho_all = spearmanr(ess_all, leg_pf).correlation; rho_int = spearmanr(ess_int, leg_pf).correlation if ess_int.sum() else float("nan")
    wedge.append(dict(interior_essential_total=int(ess_int.sum()), essential_total=int(ess_all.sum()), endpoint_share=float((ess_all.sum() - ess_int.sum()) / ess_all.sum()),
                      spearman_essential_vs_tile_perfectness=float(rho_all), spearman_interior_vs_perfectness=float(rho_int),
                      mean_pf_of_interior_essential_legs=float(np.average(leg_pf, weights=ess_int)) if ess_int.sum() else None, mean_pf_all_legs=float(leg_pf.mean())))
    w = wedge[-1]
    print(f"(5) random network #{trial}: essential legs {w['essential_total']} ({100*w['endpoint_share']:.0f}% endpoints, {w['interior_essential_total']} interior); "
          f"Spearman(essential, tile perfectness) {w['spearman_essential_vs_tile_perfectness']:+.2f}, interior {w['spearman_interior_vs_perfectness']:+.2f}; "
          f"perfectness of interior-essential legs' tiles {w['mean_pf_of_interior_essential_legs']} vs all {w['mean_pf_all_legs']:.2f}", flush=True)
res["wedge_cross_section"] = dict(rows=wedge, verdict="interior essential legs (true bottlenecks) vs endpoint artefacts, and whether they sit on less perfect tiles")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12770_round.json"), "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
