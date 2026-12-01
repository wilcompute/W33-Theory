r"""Pass 12769.
 (1) SM code as the vertex code of the W33 track's protected Z3 gauge construction (roles of X and Z swapped so that hopping uses the weight-3
     phase-type logical): matter hopping J and magnetic triangle exchange K both at order g^3/Delta^2 -> K/J is a pure number for every choice of
     minimum representative.  Then the leading effective Z3 gauge-Higgs model (unitary gauge) on the octahedron (6 vertices, 12 links, 8 triangles)
     with an added electric field h: ground-state plaquette, link and fidelity-susceptibility scans for K/J(SM code) vs K/J(Golay, g/Delta = 0.1, 0.2).
 (2) E6 portal Clebsch: explicit E6 weights (27 minuscule; 351' = Sym^2 27 minus 27bar); the 78-channel |H|^2|S|^2 coefficient is the inner
     product of the U(1)-projected weights (Y, chi, psi directions) of H (in the 10) and of each (3,2,1/6) weight copy of 351'; the
     singlet channel is universal.  Plus the 1-sigma window of kappa(M_GUT) from a fine scan with the Pass 12768 RG system.
 (3) Twist test across unified embeddings: standard (Georgi-Glashow / Pati-Salam labels: logical = nu^c) and flipped SU(5)xU(1) labels
     (sigma: (w4, w5) -> (-w5, -w4); logical = e^c); for each twist direction k, which gauge-neutral single-logical operators are logical errors.
 (4) Energy-optimal chiplet at UCIe-class targets (BER 1e-12, 1e-15): analytic per-context SER (Gaussian noise + jitter x slope, ISI, crosstalk,
     equal-bit-rate scaling), nibble error/erasure rates, RS(15,15-2t) errors+erasures frame failure, switching + codec + RS energy per bit.
 (5) Reconstruction cost along the 55-leg boundary, perfect vs random stabilizer tiles: P(full reconstruction | interval length), transition
     width, essential legs of each minimal interval, and the locality exponent s = |R| - S(R) at threshold.
usage: py -3 analysis/explore_pass12769_round.py"""
import json, math, os, sys, itertools, io, contextlib, warnings, cmath, re
import numpy as np
from fractions import Fraction
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import rank_mod, QState
res = {}
rng = np.random.default_rng(12769)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, W15, nuc, Gm, sols, field, colour = G["nullspace_mod"], G["W15"], G["nuc"], G["Gm"], G["sols"], G["field"], G["colour"]
W = np.array(W15); c = np.array(sols[0]) % 3

# ---------------------------------------------------------------- (1) SM-code vertex gauge theory
SX = (Gm[:-1] * c) % 3; LX = (Gm[-1] * c) % 3
Kn = nullspace_mod(SX, 3) % 3; SZ = nullspace_mod((Gm * c) % 3, 3) % 3
LZ = next((v * pow(int(LX @ v) % 3, -1, 3)) % 3 for v in Kn if int(LX @ v) % 3)
zs = np.array(list(itertools.product(range(3), repeat=10)), dtype=np.int64) @ SZ % 3
reps = (zs + LZ) % 3; reps = reps[(reps != 0).sum(1) == 3]
def nviol(e):
    return int(((SX @ e) % 3 != 0).sum())
models = []
for r in reps:
    sup = list(np.nonzero(r)[0])
    Csingle = Fraction(0)
    for order in itertools.permutations(sup):
        e = np.zeros(15, dtype=np.int64); den = 1
        for k in range(2):
            e[order[k]] = r[order[k]]; den *= nviol(e)
        Csingle += Fraction(1, den)
    J = Csingle / 4                                   # two blocks: every intermediate penalty doubles
    s_i = [nviol(np.eye(15, dtype=np.int64)[i] * r[i]) for i in sup]
    Kc = sum(Fraction(3, 2 * s * s) for s in s_i)       # 3! orders x 1/(2 s_i)^2 per site
    models.append(dict(support=[int(i) for i in sup], fields=[field(W15[i])["field"] for i in sup], J=str(J), K=str(Kc), K_over_J=float(Kc / J), s=s_i))
kj = sorted(set(round(m["K_over_J"], 6) for m in models))
print(f"(1) SM-code vertex code: {len(models)} weight-3 representatives; J = {models[0]['J']} g^3/D^2, K = {models[0]['K']} g^3/D^2 for the first; "
      f"K/J values over all representatives: {kj}", flush=True)
r_golay = {0.1: 10.3572241183 / 0.01, 0.2: 10.3572241183 / 0.04}
# octahedron, unitary gauge: link qutrits, U diagonal (omega^u), electric field = shift
Vt = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
E = [(i, j) for i in range(6) for j in range(i + 1, 6) if not all(Vt[i][k] == -Vt[j][k] for k in range(3))]
F = [(i, j, k) for i, j, k in itertools.combinations(range(6), 3) if all(((min(a, b), max(a, b)) in E) for a, b in ((i, j), (j, k), (i, k)))]
assert len(E) == 12 and len(F) == 8
eidx = {e: n for n, e in enumerate(E)}
NL = 12; dim = 3 ** NL
states = np.array(list(itertools.product(range(3), repeat=NL)), dtype=np.int8)
w3 = np.exp(2j * math.pi / 3)
def oriented(a, b):
    return (eidx[(a, b)], 1) if a < b else (eidx[(b, a)], -1)
plaq_phase = np.zeros(dim)
for (i, j, k) in F:
    tot = np.zeros(dim, dtype=np.int64)
    for a, b in ((i, j), (j, k), (k, i)):
        n, sg = oriented(a, b); tot += sg * states[:, n]
    plaq_phase += np.cos(2 * math.pi * (tot % 3) / 3)           # Re(P) -> P + P^dag = 2 Re P
link_phase = np.cos(2 * math.pi * states.astype(float) / 3).sum(1)
from scipy.sparse.linalg import eigsh, LinearOperator
def ground(K, J, h, v0=None):
    diag = -2 * K * plaq_phase - 2 * J * link_phase
    def mv(x):
        x = x.reshape(-1); out = diag * x
        X = x.reshape([3] * NL)
        acc = np.zeros_like(X)
        for ax in range(NL):
            acc += np.roll(X, 1, axis=ax) + np.roll(X, -1, axis=ax)
        return out - h * acc.reshape(-1)
    op = LinearOperator((dim, dim), matvec=mv, dtype=float)
    w, v = eigsh(op, k=1, which="SA", v0=v0, tol=1e-10, maxiter=5000)
    return w[0], v[:, 0]
scan = {}
ratios = {"SM code": float(np.median([m["K_over_J"] for m in models])), "Golay g/D=0.2": r_golay[0.2], "Golay g/D=0.1": r_golay[0.1]}
hs = np.exp(np.linspace(math.log(0.05), math.log(3.0), 22))
for name, rKJ in ratios.items():
    K0 = 1.0; J0 = K0 / rKJ; rows = []; prev = None; v0 = None
    for h in hs:
        e0, v = ground(K0, J0, h, v0); v0 = v
        p = float(np.dot(v * v, plaq_phase) / len(F)); l = float(np.dot(v * v, link_phase) / NL)
        rows.append(dict(h=float(h), E0=float(e0), plaquette=p, link=l, vec=v))
    for a in range(len(rows) - 1):
        ov = abs(float(np.dot(rows[a]["vec"], rows[a + 1]["vec"])))
        rows[a]["chi_F"] = 2 * (1 - ov) / (rows[a + 1]["h"] - rows[a]["h"]) ** 2 / NL
    for rr in rows:
        rr.pop("vec")
    peak = max(rows[:-1], key=lambda z: z["chi_F"])
    scan[name] = dict(K_over_J=rKJ, rows=rows, chi_F_peak_h=peak["h"], chi_F_peak=peak["chi_F"])
    print(f"(1) octahedron Z3 gauge-Higgs, K/J = {rKJ:.3g} ({name}): plaquette <Re P> at h=0.05 {rows[0]['plaquette']:.3f} -> h=3 {rows[-1]['plaquette']:.3f}; "
          f"link <Re U> {rows[0]['link']:.3f} -> {rows[-1]['link']:.3f}; fidelity-susceptibility peak at h/K = {peak['h']:.2f} (chi_F/link {peak['chi_F']:.2f})", flush=True)
res["sm_vertex_gauge"] = dict(models=models, K_over_J_values=kj, golay_K_over_J=r_golay, octahedron=scan,
                              verdict="with the SM code at the vertices, hopping and plaquette exchange arise at the same order, so K/J is a fixed O(1) number set by "
                                      "the code (no (Delta/g)^2 enhancement): the leading effective theory sits at strong Higgs coupling, where the Z3 gauge-Higgs "
                                      "model has no deconfined phase; Golay vertices (K/J ~ 10^2-10^3) sit near the pure-gauge axis where a deconfined Z3 phase exists")

# ---------------------------------------------------------------- (2) E6 portal Clebsch
s12 = 1 / math.sqrt(12)
w27 = [np.array(list(np.array(w) / 2) + [s12]) for w in itertools.product((1, -1), repeat=5) if list(w).count(-1) % 2 == 0]
ten = []
for i in range(5):
    for sg in (1, -1):
        v = np.zeros(6); v[i] = sg; v[5] = -2 * s12; ten.append(v)
w27 += ten; w27.append(np.array([0, 0, 0, 0, 0, 4 * s12]))
assert len(w27) == 27 and len(set(round(float(v @ v), 9) for v in w27)) == 1           # minuscule: one orbit, equal length
# hypercharge and colour/isospin as linear functions, fixed on the 16 (spinor part) via the field table: Y(lambda) = 2 y . lambda_SO10 + yq * lambda_6
A = np.array([list(w) for w in W15] + [list(nuc)], float); yv = np.array([field(tuple(w))["Y"] for w in W15] + [0.0])
ycoef, *_ = np.linalg.lstsq(A, yv, rcond=None)                                           # Y = ycoef . w  (w in +-1 units)
def Yof(lam):
    return float(2 * ycoef @ lam[:5])                                                  # SO(10) part only (Y in SO(10) subgroup)
def T3(lam):
    return float((lam[3] - lam[4]) / 2)
# 351' = Sym^2 27 - 27bar
from collections import Counter
def key(v):
    return tuple(np.round(v, 6))
sym = Counter(key(w27[i] + w27[j]) for i in range(27) for j in range(i, 27))
for w in w27:
    sym[key(-w)] -= 1
assert sum(sym.values()) == 351 and min(sym.values()) >= 0
# U(1) subspace orthogonal to SU(3) and SU(2)_L Cartans
B = np.array([[1, -1, 0, 0, 0, 0], [0, 1, -1, 0, 0, 0], [0, 0, 0, 1, -1, 0]], float)
Pnon = np.eye(6) - B.T @ np.linalg.pinv(B @ B.T) @ B
# H: the SM doublet in the 10 (Y = +1/2 component family)
Hw = [v for v in ten if abs(abs(Yof(v)) - 0.5) < 1e-9]
Hu = [v for v in Hw if Yof(v) > 0]
# S: (3,2,1/6) weights in 351' (Y = 1/6, |T3| = 1/2, colour triplet: SO(10) colour block one-hot-like)
Sw = [(np.array(k), m) for k, m in sym.items() if m > 0 and abs(Yof(np.array(k)) - 1 / 6) < 1e-9 and abs(abs(T3(np.array(k))) - 0.5) < 1e-9]
over = Counter()
for (sw, m) in Sw:
    ov = round(float((Pnon @ Hu[0]) @ (Pnon @ sw)), 6); over[ov] += m
res["e6_portal"] = dict(H_component_count=len(Hw), S_weight_states=sum(m for _, m in Sw),
                        overlap_78_channel={str(k): v for k, v in sorted(over.items())},
                        formula="kappa(M_GUT) = lambda_1 + lambda_78 * <P w_H, P w_S> + (650 channel); P = projector onto the (Y, chi, psi) U(1) subspace of the E6 Cartan")
print(f"(2) E6 weights: 27 minuscule OK; 351' weights with (3,2,1/6)-type charges: {sum(m for _, m in Sw)} states; 78-channel U(1) overlaps <P w_H, P w_S> "
      f"and multiplicities: {dict(sorted(over.items()))}", flush=True)
# window of kappa(M_GUT): reuse Pass 12768 RG machinery
src68 = open(os.path.join(HERE, "explore_pass12768_round.py"), encoding="utf-8").read()
rgpart = src68.split("# ---------------------------------------------------------------- (3) portal boundary conditions")[1].split("f_ref = json.load")[0]
GR = dict(np=np, math=math, json=json, os=os, io=io, contextlib=contextlib, HERE=HERE, ROOT=ROOT)
exec(rgpart, GR)
f_ref = json.load(open(os.path.join(ROOT, "data", "explore_pass12761_round.json")))["w33_floor"]["rows"][0]["floor"]
win = []
for kG in np.round(np.arange(-0.04, 0.0901, 0.01), 3):
    kM1 = GR["brentq"](lambda x: GR["kappa_at"](x, GR["MGUT"]) - kG, -1.5, 1.5, xtol=1e-6)
    f = GR["floor_k"](1740.0, kM1); win.append(dict(kappa_GUT=float(kG), kappa_MS=float(kM1), shift=float(f - f_ref)))
    print(f"(2) kappa(M_GUT) {kG:+.2f} -> kappa(M_S) {kM1:+.4f}, floor shift {f - f_ref:+.4f}", flush=True)
inside = [w["kappa_GUT"] for w in win if w["shift"] < 0.017]
res["e6_portal"]["window"] = dict(rows=win, one_sigma_kappa_GUT=[min(inside), max(inside)] if inside else None,
                                  verdict="the portal combination lambda_1 + lambda_78 <Pw_H,Pw_S> + ... at 1e16 GeV must lie in this window for the floor to stay within "
                                          "one FCC-hh sigma; different (3,2,1/6) copies carry different 78-channel overlaps, so a universal window constrains the "
                                          "E6 quartics copy by copy")
print(f"(2) one-sigma window: kappa(M_GUT) in {res['e6_portal']['window']['one_sigma_kappa_GUT']}", flush=True)

# ---------------------------------------------------------------- (3) twist test across embeddings
def sigma_flip(w):
    return (w[0], w[1], w[2], -w[4], -w[3])
def run_embedding(labeler, name):
    allw = [tuple(w) for w in W15] + [tuple(nuc)]
    lab = [labeler(w) for w in allw]
    def g(j, n):
        f = field(lab[j]); return np.array([n * f["Y"], n * f["T3L"]] + list(n * colour(allw[j])))
    neutral = []
    for supp in itertools.combinations(range(15), 3):
        for ns in itertools.product((1, -1), repeat=3):
            for nn in (1, -1):
                if np.allclose(g(15, nn) + sum(g(j, n) for j, n in zip(supp, ns)), 0):
                    neutral.append((supp, ns, nn))
    out = {}
    for k in range(5):
        others = [a for a in range(5) if a != k]
        G0 = ((1 - W[:, others].T) // 2) % 3; L = np.ones(15, dtype=np.int64); cc = (-W[:, k]) % 3
        allowed = {}
        for supp, ns, nn in neutral:
            v = np.zeros(15, dtype=np.int64)
            for j, n in zip(supp, ns):
                v[j] = 1 if n == 1 else 2
            if (not ((G0 * cc) @ v % 3).any()):
                lp = int((cc * L) @ v % 3)
                if lp and (1 if lp == 1 else -1) == nn:
                    kk = " ".join(sorted([("" if n > 0 else "~") + field(lab[j])["field"] for j, n in zip(supp, ns)] + [("" if nn > 0 else "~") + field(lab[15])["field"]]))
                    allowed[kk] = allowed.get(kk, 0) + 1
        out[f"w{k+1}"] = allowed
    return dict(logical_label=field(lab[15])["field"], neutral_patterns=len(neutral), kscan=out)
NAMES = {"L L e^c nu^c": "O_LNLe", "L Q d^c nu^c": "O_LNQd/O_LdQN", "L nu^c ~Q ~u^c": "O_QuNL", "d^c nu^c ~e^c ~u^c": "O_duNe", "d^c d^c nu^c u^c": "O_uddN (B)",
         "Q d^c ~L ~e^c": "O_ledq", "L e^c ~Q ~d^c": "O_ledq (h.c.)", "~L ~Q ~e^c ~u^c": "O_lequ(1,3)", "L Q e^c u^c": "O_lequ(1,3) (h.c.)",
         "d^c e^c u^c u^c": "O_duu (B)", "Q Q e^c u^c": "O_qqu (B)"}
emb = {"standard (GG / Pati-Salam labels)": run_embedding(lambda w: w, "standard"), "flipped SU(5) x U(1)": run_embedding(sigma_flip, "flipped")}
for en, d in emb.items():
    for k, al in d["kscan"].items():
        print(f"(3) {en}: logical = {d['logical_label']}, twist {k}: " + ", ".join(f"{NAMES.get(x, x)} x{al[x]}" for x in sorted(al)), flush=True)
res["embeddings"] = dict(results=emb, names=NAMES)

# ---------------------------------------------------------------- (4) energy-optimal chiplet
from scipy.stats import norm
src_l = src68.split("# ---------------------------------------------------------------- (4) link budget with crosstalk and jitter")[1].split("CH = {")[0]
GL = dict(np=np, math=math, os=os, re=re, itertools=itertools, HERE=HERE, rng=np.random.default_rng(127693))
exec(src_l, GL)
tx, rx_bits, channel_rx, SCHEMES, lev = GL["tx"], GL["rx_bits"], GL["channel_rx"], GL["SCHEMES"], GL["lev"]
CH = {"clean D2D": dict(alpha=0.1, sigma=0.03, jitter=0.03, xt=0.05), "moderate": dict(alpha=0.25, sigma=0.04, jitter=0.06, xt=0.10),
      "harsh": dict(alpha=0.35, sigma=0.05, jitter=0.10, xt=0.15)}
def analytic_ser(sc, ch, n=300000):
    nn_ = 9 * (n // 36 + 1)
    _, a_idx = tx(sc, nn_); _, b_idx = tx(sc, nn_)
    m = min(len(a_idx), len(b_idx)) - 2
    a = lev[a_idx[:m + 2]]; b = lev[b_idx[:m + 2]]
    prev, cur, nxt = a[:-2], a[1:-1], a[2:]; bp, bc = b[:-2], b[1:-1]
    mean = (1 - ch["alpha"]) * cur + ch["alpha"] * prev + ch["xt"] * (bc - bp)
    sd = np.sqrt(ch["sigma"] ** 2 + (ch["jitter"] * (nxt - prev) / 2) ** 2)
    if sc == "NRZ":
        pe = np.where(cur > 0.5, norm.cdf((0.5 - mean) / sd), norm.sf((0.5 - mean) / sd))
    else:
        lo = norm.cdf((0.25 - mean) / sd); hi = norm.sf((0.75 - mean) / sd); mid = 1 - lo - hi
        pe = np.where(cur < 0.25, 1 - lo, np.where(cur > 0.75, 1 - hi, 1 - mid))
    return float(np.mean(pe))
erasure_frac = {"NRZ": 0.0, "PAM3 3b2s": 0.15, "no-jump 4b4s": 0.0, "no-jump 9b8s": 0.0}
# measured erasure fraction from the Pass 12768 simulation (moderate slicer)
B68 = json.load(open(os.path.join(ROOT, "data", "explore_pass12768_round.json")))["link_budget"]["rows"]
for b in B68:
    if b["channel"] == "moderate" and b["receiver"] == "slicer":
        tot = b["nibble_error"] + b["nibble_erasure"]
        if tot > 0:
            erasure_frac[b["scheme"]] = b["nibble_erasure"] / tot
from scipy.stats import binom
def frame_fail(pn, fe, t):
    pe, px = pn * (1 - fe), pn * fe; ff = 0.0
    for e in range(16):
        for x in range(16 - e):
            if 2 * e + x > 2 * t:
                ff += math.comb(15, e) * math.comb(15 - e, x) * pe ** e * px ** x * max(0.0, 1 - pe - px) ** (15 - e - x)
    return ff
CV2 = 16.0                      # fJ: 100 fF x (0.4 V)^2, assumed D2D pad+wire
codec_cells = {"NRZ": (0, 1), "PAM3 3b2s": (30, 3), "no-jump 4b4s": (128, 4), "no-jump 9b8s": (1456, 9)}     # (cells, bits per codec cycle); 9b8s decoder assumed = encoder size
EQ = json.load(open(os.path.join(ROOT, "data", "explore_pass12768_eqrate.json")))["switching_energy_per_bit"]
def rs_energy(t):
    if t == 0:
        return 0.0
    cells = 187 * t + 596 * t * t
    return cells * 0.5 * 0.25 / (4 * (15 - 2 * t))
chip = []
for chn, ch0 in CH.items():
    for sc, rate in SCHEMES.items():
        bd = 1.0 / rate
        ch = dict(alpha=min(0.6, ch0["alpha"] * bd), sigma=ch0["sigma"] * math.sqrt(bd), jitter=ch0["jitter"] * bd, xt=ch0["xt"] * bd)
        ser = analytic_ser(sc, ch)
        pn = min(1.0, ser * (4.0 if sc != "no-jump 9b8s" else (4 / 9) * 8 * 3))      # 9b8s: words/nibble x P(word err) x nibbles/word
        for t in (0, 1, 2, 3):
            ff = frame_fail(pn, erasure_frac[sc], t)
            ber = ff * (t + 1) / (2 * (15 - 2 * t)) if t else ff / 15 * 0.5
            e_sw = CV2 * EQ[sc]; cells, nb = codec_cells[sc]; e_codec = cells * 0.5 * 0.25 / nb; e_rs = rs_energy(t)
            chip.append(dict(channel=chn, scheme=sc, t=t, ser=ser, nibble_p=pn, post_fec_ber=ber, e_switch=e_sw, e_codec=e_codec, e_rs=e_rs,
                             e_total=e_sw + e_codec + e_rs, rate_overhead=(15 - 2 * t) / 15 if t else 1.0))
best = {}
for chn in CH:
    for tgt in (1e-12, 1e-15):
        ok = [r for r in chip if r["channel"] == chn and r["post_fec_ber"] <= tgt]
        if ok:
            b = min(ok, key=lambda r: r["e_total"] / r["rate_overhead"])
            best[f"{chn} @ {tgt:.0e}"] = dict(scheme=b["scheme"], t=b["t"], fJ_per_delivered_bit=b["e_total"] / b["rate_overhead"], ser=b["ser"], post_fec_ber=b["post_fec_ber"])
        else:
            best[f"{chn} @ {tgt:.0e}"] = None
        print(f"(4) {chn:9s} target {tgt:.0e}: " + (f"cheapest {best[f'{chn} @ {tgt:.0e}']['scheme']} with t={best[f'{chn} @ {tgt:.0e}']['t']} "
              f"({best[f'{chn} @ {tgt:.0e}']['fJ_per_delivered_bit']:.1f} fJ/bit, raw SER {best[f'{chn} @ {tgt:.0e}']['ser']:.1e})" if best[f'{chn} @ {tgt:.0e}'] else "no scheme meets it"), flush=True)
for chn in CH:
    print(f"    {chn}: raw SER " + ", ".join(f"{r['scheme']} {r['ser']:.1e}" for r in chip if r["channel"] == chn and r["t"] == 0), flush=True)
# crossover: wire energy CV^2 above which a no-jump code becomes the cheapest scheme meeting 1e-12 on the clean channel
cross = None
for cv2 in [8, 16, 32, 64, 128, 192, 256, 384, 512, 768, 1024, 2048]:
    ok = [r for r in chip if r["channel"] == "clean D2D" and r["post_fec_ber"] <= 1e-12]
    b = min(ok, key=lambda r: (r["e_switch"] / CV2 * cv2 + r["e_codec"] + r["e_rs"]) / r["rate_overhead"])
    print(f"(4) clean D2D, CV^2 = {cv2} fJ: cheapest {b['scheme']} t={b['t']} at {(b['e_switch'] / CV2 * cv2 + b['e_codec'] + b['e_rs']) / b['rate_overhead']:.1f} fJ/bit", flush=True)
    if cross is None and b["scheme"].startswith("no-jump"):
        cross = cv2
best["no_jump_crossover_CV2_fJ"] = cross
res["chiplet_optimum"] = dict(rows=chip, best=best, assumptions="CV^2 = 16 fJ (100 fF, 0.4 V); 0.5 fJ per cell toggle, activity 0.25; RS cells ~ 187 t + 596 t^2 (t>1 extrapolated); "
                                                                "9b8s decoder = encoder size; independent nibble errors; post-FEC BER ~ FER (t+1)/(2(15-2t))")

# ---------------------------------------------------------------- (5) reconstruction cost along the boundary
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
el = edge_layers(2); patch = [i for L in el[:3] for i in L]
def rand_graph():
    A = np.triu(rng.integers(0, 3, (6, 6)), 1); return (A + A.T) % 3
def cost_map(graphs):
    S, bnd, ref = build(patch, graphs); NB = len(bnd); idx = {l: i for i, l in enumerate(S.labels)}; rf = idx[ref]
    def r_of(R):
        return S.entropy_idx(R) + 1 - S.entropy_idx(R + [rf])
    full_by_L = np.zeros(NB + 1); thr = []; ess = []; sexp = []; leg_hits = np.zeros(NB)
    for s in range(NB):
        got = None
        for L in range(1, NB + 1):
            R = [idx[bnd[(s + j) % NB]] for j in range(L)]
            if r_of(R) >= 2:
                got = L; break
        thr.append(got)
        for L in range(got, NB + 1):
            full_by_L[L] += 1
        R = [idx[bnd[(s + j) % NB]] for j in range(got)]
        sexp.append(got - S.entropy_idx(R))
        e_ = 0
        for q in range(got):
            if r_of(R[:q] + R[q + 1:]) < 2:
                e_ += 1; leg_hits[(s + q) % NB] += 1
        ess.append(e_)
    P = full_by_L / NB
    L10 = int(np.argmax(P >= 0.1)); L90 = int(np.argmax(P >= 0.9))
    gini = float(np.abs(leg_hits[:, None] - leg_hits[None, :]).mean() / (2 * leg_hits.mean())) if leg_hits.mean() > 0 else 0.0
    return dict(NB=NB, thresholds=thr, P_full_by_L=P.tolist(), L10=L10, L90=L90, width=L90 - L10, essential_mean=float(np.mean(ess)),
                essential_fraction=float(np.mean(np.array(ess) / np.array(thr))), s_exponent=sexp, leg_essential_counts=leg_hits.tolist(), gini_essential=gini)
cm = {"perfect": cost_map({i: G6_3 for i in patch})}
print(f"(5) perfect tiles: P(full) 10%->90% at L = {cm['perfect']['L10']}->{cm['perfect']['L90']} (width {cm['perfect']['width']}); essential legs per minimal "
      f"interval {cm['perfect']['essential_mean']:.1f} ({100*cm['perfect']['essential_fraction']:.0f}%); Gini of per-leg essentiality {cm['perfect']['gini_essential']:.2f}; "
      f"locality exponent s at threshold {min(cm['perfect']['s_exponent'])}..{max(cm['perfect']['s_exponent'])}", flush=True)
for t in range(6):
    cm[f"random{t}"] = cost_map({i: rand_graph() for i in patch})
    d = cm[f"random{t}"]
    print(f"(5) random tiles #{t}: width {d['width']} (L {d['L10']}->{d['L90']}); essential {d['essential_mean']:.1f} ({100*d['essential_fraction']:.0f}%); "
          f"Gini {d['gini_essential']:.2f}; s {min(d['s_exponent'])}..{max(d['s_exponent'])}", flush=True)
res["reconstruction_cost"] = cm
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12769_round.json"), "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
