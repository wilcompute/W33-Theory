"""Pass 12935 (Claude track): follow-ups to the U(1)' soft-broken axion of Pass 12934.
 (1) Leaner content: mix 10+10bar pairs (Dynkin 3/2) with 5+5bar (1/2). Colour anomaly: a X1 = b X2 with X = n5 + 3 n10 per PQ field, so the
     SM beta-function shift is Delta b = X1 + X2 = N_DW = a + b >= 11 in EVERY such model (a structural floor). Gravitational residual
     5(a n10_1 - b n10_2) is cancelled by 5 n10_1 singlet pairs on phi1 and 5 n10_2 on phi2. DP minimises b' = Sum q^2 at zero U'^3.
 (2) Two-loop gauge running: SM to mu0, MSSM two-loop B_ij above, plus N_DW-equivalent (5+5bar) units above the pair mass v (Martin 0910.2732
     per-(5+5bar) b = (1,1,1), B = [[7/15, 9/5, 32/15], [3/5, 7, 0], [4/15, 0, 34/3]]; a 10+10bar counts as 3 units at one loop), Yukawas neglected.
 (3) Ledger row for the built model (A-U1'). (4) Bino LSP by Boltzmann-suppressed freeze-in (Unwin 2609.28740 Eq. 46 form, bino couplings).
 (5) Haloscope classification for E/N = 8/3 (= DFSZ-I coupling, C_agamma = 0.75).
usage: py -3 analysis/toe_pass12935_round.py   (~2 min)"""
import json, math, os
from fractions import Fraction as Fr
import numpy as np
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
MP = 2.435e18; mu0 = 3.33e10; chi = 0.0755 ** 4
def n_min(v, m=mu0):
    n = 4
    while m * v ** n / MP ** (n - 3) > 1e-10 * chi: n += 1
    return n

# ---- (1) lean search with minimal b'
def dp(groups, base):
    # groups: list of (count, [(cubic, bprime, label), ...]); returns min b' at total cubic = -base, with witness
    reach = {0: (0, [])}
    for cnt, vals in groups:
        for _ in range(cnt):
            nxt = {}
            for c, (bp, w) in reach.items():
                for cv, bv, lab in vals:
                    key = c + cv; nb = bp + bv
                    if key not in nxt or nb < nxt[key][0]:
                        nxt[key] = (nb, w + [lab])
            # prune to keep it fast
            if len(nxt) > 60000:
                nxt = dict(sorted(nxt.items(), key=lambda kv: kv[1][0])[:60000])
            reach = nxt
    return reach.get(-base)

lean = []
for n in (11, 12, 13):
    for a in range(1, n):
        b = n - a
        if math.gcd(a, b) != 1 or a > b:
            continue
        best = None
        for n10_1 in range(0, b // 3 + 1):
            for n10_2 in range(0, a // 3 + 1):
                n5_1, n5_2 = b - 3 * n10_1, a - 3 * n10_2
                p1, p2 = 5 * n10_1, 5 * n10_2
                base = a ** 3 - b ** 3 + (b - a) ** 3
                bp0 = a * a + b * b + (b - a) ** 2
                g = []
                R = range(-a - 5, 6); S = range(-5, b + 6)
                g.append((n5_1, [(5 * (x ** 3 + (-a - x) ** 3), 5 * (x * x + (a + x) ** 2), ("5a", x)) for x in R]))
                g.append((n10_1, [(10 * (x ** 3 + (-a - x) ** 3), 10 * (x * x + (a + x) ** 2), ("10a", x)) for x in R]))
                g.append((n5_2, [(5 * (y ** 3 + (b - y) ** 3), 5 * (y * y + (b - y) ** 2), ("5b", y)) for y in S]))
                g.append((n10_2, [(10 * (y ** 3 + (b - y) ** 3), 10 * (y * y + (b - y) ** 2), ("10b", y)) for y in S]))
                g.append((p1, [(s ** 3 + (-a - s) ** 3, s * s + (a + s) ** 2, ("sa", s)) for s in R]))
                g.append((p2, [(t ** 3 + (b - t) ** 3, t * t + (b - t) ** 2, ("sb", t)) for t in S]))
                r = dp(g, base)
                if r:
                    bp = bp0 + r[0]
                    if best is None or bp < best["b_prime"]:
                        best = dict(a=a, b=b, n10_1=n10_1, n10_2=n10_2, n5_1=n5_1, n5_2=n5_2, singlet_pairs=p1 + p2, b_prime=bp, witness=r[1],
                                    multiplets=n5_1 + n5_2 + n10_1 + n10_2)
        if best:
            L = math.log(MP / mu0)
            gmax = math.sqrt(4 * math.pi / (best["b_prime"] * L / (2 * math.pi)))
            v = mu0 / (gmax * max(a, b))
            fa = v / math.sqrt(a * a + b * b)
            best.update(g_max=gmax, v=v, f_a=fa, m_a_ueV=5.69e12 / fa, quality_ok=(a + b) >= n_min(v), N_DW=a + b,
                        DM_share=min(1.0, 5 * (fa / 9e11) ** 1.165))
            lean.append(best)
lean.sort(key=lambda d: d["b_prime"])
res["lean"] = lean
print("(1) minimal-b' anomaly-free models (Delta b_SM = N_DW in all):")
for d in lean[:8]:
    print(f"    (a,b)=({d['a']},{d['b']}) 5-pairs {d['n5_1']}+{d['n5_2']}, 10-pairs {d['n10_1']}+{d['n10_2']}, singlet pairs {d['singlet_pairs']}: "
          f"b' = {d['b_prime']}, g'max {d['g_max']:.3f}, v {d['v']:.1e}, m_a {d['m_a_ueV']:.0f} ueV, DM {d['DM_share']:.2f}, quality {'ok' if d['quality_ok'] else 'FAIL'}")

# ---- (2) two-loop running
B_SM = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]); b_SM = np.array([41 / 10, -19 / 6, -7])
B_MS = np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]]); b_MS = np.array([33 / 5, 1, -3])
dB5 = np.array([[7 / 15, 9 / 5, 32 / 15], [3 / 5, 7, 0], [4 / 15, 0, 34 / 3]]); db5 = np.ones(3)
def run2(Ndw, v_pairs, a0=np.array([59.0, 29.6, 8.47])):
    def rhs(t, ai, b, B):
        al = 1 / np.maximum(ai, 1e-3)
        return -b / (2 * np.pi) - (B @ al) / (8 * np.pi ** 2)
    out = {}
    s1 = solve_ivp(rhs, (math.log(91.19), math.log(mu0)), a0, args=(b_SM, B_SM), rtol=1e-8)
    s2 = solve_ivp(rhs, (math.log(mu0), math.log(v_pairs)), s1.y[:, -1], args=(b_MS, B_MS), rtol=1e-8)
    s3 = solve_ivp(rhs, (math.log(v_pairs), math.log(MP)), s2.y[:, -1], args=(b_MS + Ndw * db5, B_MS + Ndw * dB5), rtol=1e-8, dense_output=True)
    ts = np.linspace(math.log(v_pairs), math.log(MP), 2000); ys = s3.sol(ts)
    d12 = ys[0] - ys[1]; i = int(np.argmin(np.abs(d12)))
    return dict(M12=math.exp(ts[i]), alpha_inv_at_M12=list(ys[:, i]), a3_minus_a12=float(ys[2, i] - ys[0, i]), alpha3inv_MP=float(ys[2, -1]),
                min_alpha_inv=float(ys.min()))
r2 = {}
for Ndw in (11, 12, 13):
    for vp in (1e11, 1e12):
        r2[f"N_DW {Ndw}, pairs at {vp:.0e}"] = run2(Ndw, vp)
        x = r2[f"N_DW {Ndw}, pairs at {vp:.0e}"]
        print(f"(2) N_DW {Ndw}, pairs at {vp:.0e}: alpha1=alpha2 at {x['M12']:.1e} (alpha^-1 {x['alpha_inv_at_M12'][0]:.1f}), alpha3^-1 off by {x['a3_minus_a12']:+.2f}, "
              f"min alpha^-1 to M_P {x['min_alpha_inv']:.2f}")
res["two_loop"] = r2

# ---- (4) bino freeze-in (Boltzmann-suppressed), yield form of 2609.28740 Eq. 46 with g = 2 and a_B = gY^4 S r^4/(512 pi)
gY = 0.43; S = 3 * (6 * (1 / 6) ** 4 + 3 * (2 / 3) ** 4 + 3 * (1 / 3) ** 4 + 2 * (1 / 2) ** 4 + 1)
gs = 228.75
def x_needed(m, r):
    aB = gY ** 4 * S * r ** 4 / (512 * math.pi)
    Y = lambda x: (135 * math.sqrt(10) * 4 / (64 * math.pi ** 6)) * aB / (gs * math.sqrt(gs)) * (2.4e18 * math.sqrt(8 * math.pi) / m) * (2 * x + 1) * math.exp(-2 * x)
    from scipy.optimize import brentq
    return brentq(lambda x: math.log(m * Y(x) / 4.38e-10), 1, 80)
bino = {f"m {m:.0e}, r {r}": dict(x_rh=x_needed(m, r), T_rh=m / x_needed(m, r)) for m in (1e10, 3e10) for r in (0.3, 1.0)}
for k, v in bino.items():
    print(f"(4) bino {k}: x_rh = {v['x_rh']:.1f}, T_rh = {v['T_rh']:.1e} GeV")
res["bino_freeze_in"] = bino

# ---- (5) haloscopes for E/N = 8/3 (C = 0.75 = DFSZ-I): MADMAX goal DFSZ over ~40-400 ueV (LS3, 2026-2029 install); above 400: BREAD-class
p34 = json.load(open(os.path.join(ROOT, "data", "toe_pass12934_u1prime_axion.json")))["perturbative_quality_ok"]
cls = dict(MADMAX_DFSZ_40_400=sum(1 for x in p34 if 40 <= x["m_a_ueV"] <= 400), above_400=sum(1 for x in p34 if x["m_a_ueV"] > 400), total=len(p34))
res["haloscope"] = cls
print(f"(5) of {cls['total']} viable 12934 configurations: {cls['MADMAX_DFSZ_40_400']} in MADMAX's DFSZ-goal window 40-400 ueV, {cls['above_400']} above 400 ueV")

# ---- (3) ledger row for A-U1' : A's factors with the 1/8 coincidence replaced by derived-structure costs
r09 = json.load(open(os.path.join(ROOT, "data", "toe_pass12909_round.json")))
r10 = json.load(open(os.path.join(ROOT, "data", "toe_pass12910_round.json")))
W = 15.0
# DM: probability over a uniform initial angle that the axion supplies all DM, for the viable shares (Pass 12934)
def p_allDM(share):
    need = 5.0 / max(share, 1e-6)  # <theta^2 F> scaled: need theta^2 F(theta) >= need
    xs = np.linspace(1e-3, math.pi - 1e-4, 20000)
    F = (np.log(math.e / (1 - (xs / math.pi) ** 2))) ** (7 / 6)
    return float(np.mean(xs ** 2 * F >= need))
pdm = [p_allDM(x["DM_share"]) for x in p34]
fac = [("m_t sensitivity: W x 0.25 x |dlog10 mu0/dM_t| (as A)", W * 0.25 * abs(r09["A_audit"]["dlog10mu0_dMt"]), "Pass 12909"),
       ("viable fraction of the scanned U(1)' configurations (Pass 12934)", 22 / 90, "Pass 12934"),
       ("stop mixing |X_t| <~ 0.5 M_SS (uniform prior on [0, 2])", 0.25, "Pass 12934"),
       ("axion all of DM: uniform-angle probability over viable configs", (min(pdm), max(pdm)), "Pass 12935"),
       ("overclosure risk (as A)", (0.53, 0.77), "Pass 12744"),
       ("neutrino ordering (as A)", (0.843, 0.916), "Pass 12903"),
       ("baryogenesis density (as A; T_rh ~ 1e9 from the bino bound)", r10["baryogenesis"]["factors"]["A"], "Pass 12910")]
lo = hi = 1.0
for _, f, _ in fac:
    a_, b_ = (f, f) if isinstance(f, (int, float)) else f
    lo *= a_; hi *= b_
res["ledger_factors"] = [dict(name=a, value=b, source=c) for a, b, c in fac]; res["ledger_evidence"] = [lo, hi]
print(f"(3) A-U1' evidence vs SM: {lo:.4f}-{hi:.4f} (A 0.026-0.041); DM-all probability {min(pdm):.3f}-{max(pdm):.3f}")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12935_round.json"), "w"), indent=1, default=str)
print("wrote data/toe_pass12935_round.json")

# ---- (2b) where does perturbativity end? first scale with any alpha_i > 1 (alpha^-1 < 1), two loops
def pole_scale(Ndw, v_pairs, a0=np.array([59.0, 29.6, 8.47])):
    def rhs(t, ai, b, B):
        return -b / (2 * np.pi) - (B @ (1 / np.maximum(ai, 1e-3))) / (8 * np.pi ** 2)
    s1 = solve_ivp(rhs, (math.log(91.19), math.log(mu0)), a0, args=(b_SM, B_SM), rtol=1e-8)
    s2 = solve_ivp(rhs, (math.log(mu0), math.log(v_pairs)), s1.y[:, -1], args=(b_MS, B_MS), rtol=1e-8)
    ev = lambda t, ai, b, B: ai.min() - 1.0
    ev.terminal = True
    s3 = solve_ivp(rhs, (math.log(v_pairs), math.log(1e20)), s2.y[:, -1], args=(b_MS + Ndw * db5, B_MS + Ndw * dB5), rtol=1e-8, events=ev)
    if s3.t_events[0].size:
        y = s3.y_events[0][0]
        return dict(scale=math.exp(s3.t_events[0][0]), which=["alpha1", "alpha2", "alpha3"][int(np.argmin(y))])
    return dict(scale=None, which=None)
poles = {}
for Ndw in (11, 12, 13):
    for vp in (1e11, 1e12, 1e13):
        poles[f"N_DW {Ndw}, pairs at {vp:.0e}"] = pole_scale(Ndw, vp)
        p = poles[f"N_DW {Ndw}, pairs at {vp:.0e}"]
        print(f"(2b) N_DW {Ndw}, pairs at {vp:.0e}: {p['which']} reaches alpha = 1 at {p['scale']:.1e} GeV" if p["scale"] else f"(2b) N_DW {Ndw}, pairs at {vp:.0e}: perturbative to 1e20")
res["two_loop_poles"] = poles
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12935_round.json"), "w"), indent=1, default=str)
