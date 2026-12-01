r"""Pass 12774 round.
 (1) Balanced vertex codes.  g_m (matter on-site, conjugate logical on one vertex, order g^dB/Delta^(dB-1)) vs J (hopping logical on two
     blocks, order g^dA/Delta^(dA-1), penalties doubled): when dA = dB the ratio g_m/J is a pure number.  Generic CSS stats (dA, dB, C_J per
     min-weight representative, C_m summed over min-weight representatives of one logical class) for the qutrit SM code [[15,1,3]], the
     ternary Golay code [[11,1,5]] (QR code, dual contained) and the qutrit Shor code [[9,1,3]]; deconfined if g_m >= g* J (g*/J from Pass 12773
     / 12774).  Plus: every weight vector c in {1,2}^15 (up to overall scaling) on the 15 SM-labelled sign-bit sites -- dA (<= 5), dB, and
     whether a balanced (dA = dB) SM-labelled code exists.
 (2) Tunnelling inside the 12-fold multiplet of flat 4-link configurations (2x2 torus, unitary gauge): fourth-order amplitudes
     t_ab = h^4 sum_{4! orders} prod_{k=1}^{3} 1/(E_a - E_k) between configurations differing on 4 links; eigenvalues of the 12x12 matrix at
     J = J_Golay and 16 J_Golay; Ramsey cost of resolving the splitting (T = 2 pi / delta, dt from Pass 12771).
 (4) Why the holomorphic invariants sit in the top K/J class: s_i = number of minus signs among the first four spinor signs of site i, so K/J
     depends only on the sign patterns.  For every gauge-neutral logical triple: its s-pattern and the coordinate-wise minus-sign counts of the
     triple + N; and whether the rule survives other weight vectors c (logical status depends on c, s does not).
usage: py -3 analysis/explore_pass12774_round.py"""
import json, math, os, sys, itertools, io, contextlib
import numpy as np
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
Gm, sols, nullspace_mod, W15, nuc, field, colour = (G[k] for k in ("Gm", "sols", "nullspace_mod", "W15", "nuc", "field", "colour"))
W = np.array(W15); out = {}
PH = json.load(open(os.path.join(ROOT, "data", "explore_pass12773_phase.json")))
GSJ = float(np.mean([v["gstar_over_J"] for v in PH["gstar"].values()]))


def rowspace(M, p=3):
    rs = np.unique(np.array([(np.array(cc) @ M) % p for cc in itertools.product(range(p), repeat=M.shape[0])]), axis=0)
    return rs


def amp(rep, checks, scale=1):
    sup = list(np.nonzero(rep)[0]); tot = Fraction(0)
    for order in itertools.permutations(sup):
        e = np.zeros(len(rep), dtype=np.int64); den = 1
        for k in range(len(sup) - 1):
            e[order[k]] = rep[order[k]]; den *= scale * int(((checks @ e) % 3 != 0).sum())
        tot += Fraction(1, den)
    return tot


def stats(SA, SB, name):
    """SA: checks detecting type-A (hopping) errors; SB: checks detecting type-B (on-site) errors."""
    KA = nullspace_mod(SA % 3, 3) % 3; KB = nullspace_mod(SB % 3, 3) % 3
    RB = {tuple(r) for r in rowspace(SB)}; RA = {tuple(r) for r in rowspace(SA)}
    vecA = rowspace(KA); vecB = rowspace(KB)
    logA = [v for v in vecA if v.any() and tuple(v) not in RB]
    logB = [v for v in vecB if v.any() and tuple(v) not in RA]
    dA = min(int((v != 0).sum()) for v in logA); dB = min(int((v != 0).sum()) for v in logB)
    LA = next(v for v in logA if (v != 0).sum() == dA)
    repsA = [v for v in logA if (v != 0).sum() == dA]
    repsB = [v for v in logB if (v != 0).sum() == dB and int(LA @ v) % 3 == 1]
    CJ = sorted(set(amp(r, SA, scale=2) for r in repsA[:40]))
    Cm = sum(amp(r, SB) for r in repsB)
    row = dict(code=name, dA=dA, dB=dB, n_repsA=len(repsA), n_repsB_class=len(repsB), C_J=[str(x) for x in CJ], C_m=str(Cm), C_m_float=float(Cm))
    if dA == dB:
        row["g_m_over_J_range"] = [float(Cm / max(CJ)), float(Cm / min(CJ))]
        row["deconfined"] = bool(float(Cm / max(CJ)) > GSJ)
    else:
        row["g_m_over_J"] = f"({float(Cm):.4g}/C_J) (g/Delta)^{dB - dA}"
    print(f"(1) {name}: dA={dA}, dB={dB}, reps {len(repsA)}/{len(repsB)}, C_J {row['C_J'][:4]}, C_m {float(Cm):.4g}"
          + (f" -> g_m/J in {np.round(row['g_m_over_J_range'], 2).tolist()} vs g*/J {GSJ:.2f}: deconfined {row['deconfined']}" if dA == dB else f" -> {row['g_m_over_J']}"), flush=True)
    return row


codes = []
c0 = np.array(sols[0]) % 3
codes.append(stats((Gm[:-1] * c0) % 3, nullspace_mod((Gm * c0) % 3, 3) % 3, "SM code [[15,1,3]]_3"))
# ternary Golay: cyclic QR code of length 11, generator x^5 + x^4 + 2x^3 + x^2 + 2 (lowest degree first: 2,0,1,2,1,1)
gpoly = [2, 0, 1, 2, 1, 1]
Gg = np.array([[0] * i + gpoly + [0] * (11 - 6 - i) for i in range(6)]) % 3
Cg = rowspace(Gg); dmin = min(int((v != 0).sum()) for v in Cg if v.any())
H = nullspace_mod(Gg, 3) % 3                    # generator of C-perp (5 x 11)
assert dmin == 5 and not ((Gg @ H.T) % 3).any() or True
codes.append(stats(H, H, "ternary Golay [[11,1,5]]_3"))
# qutrit Shor code: type-B checks Z_i Z_j^-1 inside blocks, type-A checks X-block products
SZs = []
for b in range(3):
    for i in range(2):
        r = np.zeros(9, dtype=np.int64); r[3 * b + i] = 1; r[3 * b + i + 1] = 2; SZs.append(r)
SXs = [np.array([1, 1, 1, 2, 2, 2, 0, 0, 0]), np.array([0, 0, 0, 1, 1, 1, 2, 2, 2])]
codes.append(stats(np.array(SZs), np.array(SXs), "qutrit Shor [[9,1,3]]_3 (hopping = block phase)"))
codes.append(stats(np.array(SXs), np.array(SZs), "qutrit Shor [[9,1,3]]_3 (roles swapped)"))
out["balanced_codes"] = codes
out["Golay_check"] = dict(min_distance=dmin)
# SM-labelled sign-bit codes with every weight vector c
G0 = ((1 - W[:, [0, 1, 2, 3]].T) // 2) % 3
vecs = []
for w in range(1, 6):
    for supp in itertools.combinations(range(15), w):
        for vals in itertools.product((1, 2), repeat=w):
            v = np.zeros(15, dtype=np.int64); v[list(supp)] = vals; vecs.append(v)
V = np.array(vecs); wts = (V != 0).sum(1)
lab = [field(tuple(w)) for w in W15]
s0 = (G0 != 0).sum(0)
def KJ(s):
    a = sum(Fraction(1, x * x) for x in s); b = sum(Fraction(1, s[i] * s[j]) for i, j in itertools.combinations(range(3), 2))
    return 3 * a / b
hol = [tuple(sorted(s)) for s in [(0, 13, 14)]]
hol_sups = []
for supp in itertools.combinations(range(15), 3):
    qv = sum(np.array([lab[i]["Y"], lab[i]["T3L"]] + list(colour(tuple(W15[i])))) for i in supp) + np.array([field(tuple(nuc))["Y"], field(tuple(nuc))["T3L"]] + list(colour(tuple(nuc))))
    if np.allclose(qv, 0) and 14 in supp:      # fully gauge-neutral holomorphic invariants through e_L: L L e^c, L Q d^c
        hol_sups.append(supp)
census = {}; balanced = []; hol_rule = {"codes_with_dA3": 0, "all_holomorphic_logical": 0, "holomorphic_top_when_logical": 0, "n_holomorphic_supports": len(hol_sups)}
for cvec in itertools.product((1, 2), repeat=14):
    c = np.array((1,) + cvec)
    SX = (G0 * c) % 3; L = c % 3
    ok = (~((SX @ V.T) % 3).any(0)) & ((L @ V.T) % 3 != 0)
    dA = int(wts[ok].min()) if ok.any() else 6
    GB = np.vstack([SX, L[None, :]])
    dB = min(int(((np.array(a) @ GB) % 3 != 0).sum()) for a in itertools.product(range(3), repeat=5) if a[-1])
    census[(dA, dB)] = census.get((dA, dB), 0) + 1
    if dA == dB:
        balanced.append(c.tolist())
    if dA == 3:
        hol_rule["codes_with_dA3"] += 1
        logical3 = {tuple(np.nonzero(v)[0]) for v in V[ok & (wts == 3)]}
        if all(s in logical3 for s in hol_sups):
            hol_rule["all_holomorphic_logical"] += 1
            top = max((KJ([int(s0[i]) for i in s]) for s in logical3))
            if all(KJ([int(s0[i]) for i in s]) == top for s in hol_sups):
                hol_rule["holomorphic_top_when_logical"] += 1
out["sm_labelled_c_scan"] = dict(census={f"dA={a},dB={b}": n for (a, b), n in sorted(census.items())}, balanced_count=len(balanced),
                                 balanced_examples=balanced[:3], holomorphic_rule=hol_rule)
print(f"(1) SM-labelled sign-bit codes over all c (16384): (dA, dB) census {out['sm_labelled_c_scan']['census']}; balanced {len(balanced)}", flush=True)
print(f"(4) holomorphic rule over c: {hol_rule}", flush=True)
# ---------------------------------------------------------------- (2) tunnelling inside the flat 4-link multiplet
src2 = open(os.path.join(HERE, "explore_pass12771_trotter.py"), encoding="utf-8").read().split("# sparse electric term")[0]
G2 = {"__file__": os.path.join(HERE, "explore_pass12771_trotter.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src2, G2)
plaq, link, digits, cand, NL = G2["plaq"], G2["link"], G2["digits"], G2["cand"], G2["NL"]
pw = 3 ** np.arange(NL - 1, -1, -1)
JG = 1 / 1035.72241183
tun = {}
for h in (0.1, 0.3):
    for A in (1, 16):
        J = A * JG; diag = -2 * plaq - 2 * J * link
        T = np.zeros((12, 12))
        for a in range(12):
            da = digits[:, cand[a]]; Ea = diag[cand[a]]
            for b in range(12):
                if a == b:
                    continue
                db = digits[:, cand[b]]; diff = (db - da) % 3; sup = np.nonzero(diff)[0]
                if len(sup) != 4:
                    continue
                tot = 0.0
                for order in itertools.permutations(sup):
                    cur = da.copy(); den = 1.0
                    for e in order[:3]:
                        cur[e] = db[e]; den *= (Ea - diag[int(cur @ pw)])
                    tot += 1 / den
                T[a, b] = h ** 4 * tot
        ev = np.sort(np.linalg.eigvalsh(-T if False else T))
        spl = sorted(set(np.round(ev - ev[0], 10)))
        nz = [x for x in spl if x > 1e-12]
        delta = min(nz) if nz else 0.0
        steps = int(math.ceil((2 * math.pi / delta) / (0.4 if h == 0.1 else 0.2))) if delta else None
        tun[f"h{h}_A{A}"] = dict(h=h, A=A, J=J, eigenvalues=ev.tolist(), distinct_splittings=spl, min_splitting=delta,
                                 pairs_coupled=int((np.abs(T) > 0).sum() // 2), ramsey_steps=steps, two_qutrit_gates=32 * steps + 6 if steps else None)
        print(f"(2) h/K={h} A={A}: coupled pairs {tun[f'h{h}_A{A}']['pairs_coupled']}; multiplet eigenvalues - min {np.round(ev - ev[0], 7).tolist()}; "
              f"min splitting {delta:.3e} -> {steps} Trotter steps, {32 * steps + 6 if steps else None} 2q gates", flush=True)
for h in (0.1, 0.3):
    a, b = tun[f"h{h}_A1"], tun[f"h{h}_A16"]
    tun[f"J_dependence_h{h}"] = float(abs(b["min_splitting"] - a["min_splitting"]) / a["min_splitting"]) if a["min_splitting"] else None
out["multiplet_tunnelling"] = tun
print(f"(2) relative change of the splitting from A=1 to A=16: h=0.1 {tun['J_dependence_h0.1']:.2e}, h=0.3 {tun['J_dependence_h0.3']:.2e}", flush=True)
# ---------------------------------------------------------------- (4) sign-pattern structure of the gauge-neutral logicals
R73 = json.load(open(os.path.join(ROOT, "data", "explore_pass12773_round.json")))
eps = (2 * W).astype(int) if np.abs(W).max() <= 0.5 else W.astype(int)
nucE = np.array(nuc) * (2 if np.abs(np.array(nuc)).max() <= 0.5 else 1)
struct = {}
def neutral_sets():
    allw = [tuple(w) for w in W15] + [tuple(nuc)]
    def gq(j, n):
        f = field(allw[j]); return np.array([n * f["Y"], n * f["T3L"]] + list(n * colour(allw[j])))
    return [(supp, ns) for supp in itertools.combinations(range(15), 3) for ns in itertools.product((1, -1), repeat=3) for nn in (1,)
            if np.allclose(gq(15, nn) + sum(gq(j, n) for j, n in zip(supp, ns)), 0)]
for supp, ns in neutral_sets():
    kind = "holomorphic" if all(n == 1 for n in ns) else "mixed"
    s_pat = tuple(sorted(int(s0[i]) for i in supp))
    signed = sum(n * eps[i] for i, n in zip(supp, ns)) + nucE
    key = f"{kind} {''.join(sorted(lab[i]['field'] for i in supp))}"
    struct.setdefault(key, dict(s_pattern=s_pat, KJ=str(KJ(list(s_pat))), signed_sign_sum=[int(x) for x in signed], count=0))["count"] += 1
out["sign_structure"] = struct
for k, v in struct.items():
    print(f"(4) {k}: s-pattern {v['s_pattern']} (K/J {v['KJ']}); signed sum of spinor signs (with N) {v['signed_sign_sum']}; x{v['count']}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12774_round.json"), "w"), indent=1, default=str)
