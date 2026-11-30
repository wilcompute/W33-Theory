"""Pass 12749: kick test, mu0 sensitivity + numerology look-elsewhere, three quantum-gravity tests, qudit QEC.
 (1) Initial field velocity: chi^2 profile vs phi'(z ~ 2000) at the B' best point (joint likelihood with lensing).
 (4) What sets mu0: SM-only quartic zero vs M_t (+-0.26, +-1 GeV) and alpha_s; numerology: fraction of simple monomials
     M_Pl^a (Lambda^1/4)^b v^c with small rational exponents landing within the mu0 uncertainty band (look-elsewhere).
 (QG1) Asymptotic-safety boundary condition lambda(M_Pl) = 0 (Shaposhnikov-Wetterich) in the top-partner completion: the y'_AS(M_VL) that
     puts the quartic zero at M_Pl, beta_lambda there, and its distance from the mu0 floor -> a measurable discriminator.
 (QG2) Schwarzschild gravitational QNMs (l = 2) by Leaver's continued fraction with Nollert's remainder, overtones up to n ~ 200:
     does Re(omega) -> T_H ln 3 (the 'trit' area quantum)?
 (QG3) LQG Barbero-Immirzi parameter: ln 3 / (2 pi sqrt 2) (Dreyer, j = 1 'trits') vs the state-counting values (ABCK sum (2j+1),
     Domagala-Lewandowski/Meissner sum 2 e^{-2 pi gamma sqrt(j(j+1))}).
 (5) Qudit QEC: Brock et al. Nature 641 (2025) GKP qutrit gain 1.82, ququart 1.87 vs qubit GKP (Sivak et al. 2023) gain ~2.3.
usage: PASS12745_DATA=<dir> py -3 analysis/explore_pass12749_round.py"""
import json, math, os, sys, itertools
import numpy as np
from fractions import Fraction
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}

# ---------------------------------------------------------------- QG3 (fast, first)
def solve_gamma(term):
    return brentq(lambda g: sum(term(j / 2, g) for j in range(1, 4000)) - 1, 0.01, 2.0)
g_abck = solve_gamma(lambda j, g: (2 * j + 1) * math.exp(-2 * math.pi * g * math.sqrt(j * (j + 1))))
g_dl = solve_gamma(lambda j, g: 2 * math.exp(-2 * math.pi * g * math.sqrt(j * (j + 1))))
g_dreyer = math.log(3) / (2 * math.pi * math.sqrt(2))
g_bits = math.log(2) / (math.pi * math.sqrt(3))  # j = 1/2 only, degeneracy 2
res["QG3_immirzi"] = dict(dreyer_ln3=g_dreyer, j_half_only_bits=g_bits, ABCK=g_abck, DL_Meissner=g_dl,
                          verdict="ln3 (trit, j = 1) gives gamma = 0.124; full state counting gives 0.274 (ABCK) or 0.237 (DL/Meissner), dominated by "
                                  "j = 1/2 'bits' (j = 1/2 alone: 0.127). The QNM ln 3 does not fix the Immirzi parameter of modern LQG counting; "
                                  "black-hole microstates are bit-like, not trit-like")
print(f"(QG3) gamma: Dreyer ln3 {g_dreyer:.4f}, j=1/2 only {g_bits:.4f}, ABCK {g_abck:.4f}, DL/Meissner {g_dl:.4f}", flush=True)

# ---------------------------------------------------------------- QG2 Leaver + Nollert
def leaver_coeffs(n, w, l=2, s=2):
    eps = s * s - 1
    a = n * n + (2 - 2j * w) * n + 1 - 2j * w
    b = -(2 * n * n + (2 - 8j * w) * n - 8 * w * w - 4j * w + l * (l + 1) - eps)
    c = n * n - 4j * w * n - 4 * w * w - eps - 1
    return a, b, c
def cf(w, inv, N=None, l=2):
    if N is None:
        N = max(20000, int(400 * (inv + 10)))
    # Nollert remainder for R_N = a_{N+1}/a_N
    C1 = np.sqrt(-2j * w + 0j)
    if C1.real < 0:
        C1 = -C1
    R = -1 + C1 / math.sqrt(N) + (0.75 + 2j * w) / N
    # tail: from N down to inv+1: R_{k-1} = -gamma_k / (beta_k + alpha_k R_k)
    for k in range(N, inv, -1):
        a, b, c = leaver_coeffs(k, w, l)
        R = -c / (b + a * R)
    # now R = a_{inv+1}/a_inv ; equation: beta_inv + alpha_inv R + gamma_inv * (a_{inv-1}/a_inv) = 0
    a, b, c = leaver_coeffs(inv, w, l)
    T = 0j  # T_k = a_{k-1}/a_k, T_0 = 0; T_{k+1} = -alpha_k / (beta_k + gamma_k T_k)
    for k in range(0, inv):
        ak, bk, ck = leaver_coeffs(k, w, l)
        T = -ak / (bk + ck * T)
    lower = c * T if inv > 0 else 0
    return b + a * R + lower
def secant(f, x0, x1, tol=1e-10, it=60):
    f0, f1 = f(x0), f(x1)
    for _ in range(it):
        if f1 == f0:
            break
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0, x1, f1 = x1, f1, x2, f(x2)
        if abs(x1 - x0) < tol:
            break
    return x1
qnm = []
w0 = secant(lambda w: cf(w, 0), 0.74 - 0.18j, 0.75 - 0.17j)
qnm.append(dict(n=0, re=w0.real, im=w0.imag))
print(f"(QG2) n = 0: omega = {w0.real:.6f} {w0.imag:+.6f} i (2M = 1; literature 0.747343 - 0.177925 i)", flush=True)
lnT = math.log(3) / (4 * math.pi)
for n in (5, 10, 20, 40, 80, 160, 320, 640, 1280):
    guess = lnT - 0.5j * (n + 0.5)
    try:
        w = secant(lambda w: cf(w, n), guess, guess + 0.01 - 0.005j)
        qnm.append(dict(n=n, re=w.real, im=w.imag, re_over_lnT=w.real / lnT))
        print(f"(QG2) n = {n}: omega = {w.real:.6f} {w.imag:+.4f} i; Re / (T_H ln3) = {w.real/lnT:.4f}", flush=True)
    except Exception as e:
        print(f"(QG2) n = {n}: failed ({e})", flush=True)
hi = [q for q in qnm if q["n"] >= 320]
fit = np.polyfit([q["n"] ** -0.5 for q in hi], [q["re"] for q in hi], 1)
print(f"(QG2) extrapolation Re = a + b/sqrt(n) over n = 320-1280: a = {fit[1]:.6f} vs T_H ln3 = {lnT:.6f} ({100*(fit[1]/lnT-1):+.2f}%), b = {fit[0]:.3f}", flush=True)
res["QG2_qnm"] = dict(rows=qnm, T_H_ln3_2M1=lnT, extrapolated_re=float(fit[1]), slope=float(fit[0]),
                      verdict="high-overtone gravitational QNMs approach Re(omega) = T_H ln 3 as n^-1/2 (extrapolated within ~0.2%): the 'trit' area "
                              "quantum 4 ln3 l_P^2 is a robust classical-GR fact, but it does not match LQG state counting (QG3) and is absent for Kerr/RN",
                      note="Leaver continued fraction (2M = 1, s = 2, l = 2), n-th inversion, Nollert remainder R_N = -1 + sqrt(-2i w)/sqrt N + (3/4 + 2i w)/N")

# ---------------------------------------------------------------- (4) mu0 vs inputs and numerology
src03 = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read()
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src03.split("# ======================================================================= (4)")[0], G3)
initial, beta_sm, OFF3 = G3["initial"], G3["beta_sm"], G3["OFF3"]
def mu0_sm(Mt, a3):
    Mt0 = Mt - OFF3
    ev = lambda t, y: y[4]
    ev.terminal = True; ev.direction = -1
    s = solve_ivp(lambda t, y: beta_sm(*y[:5]), (0, math.log(1e20 / Mt0)), np.array(initial(Mt, 125.20, a3)), events=ev, rtol=1e-8, atol=1e-11, max_step=0.5)
    return Mt0 * math.exp(s.t_events[0][0]) if len(s.t_events[0]) else None
mus = {}
for Mt in (171.80, 172.54, 172.80, 173.06, 173.80):
    for a3 in (0.1171, 0.1180, 0.1189):
        mus[f"{Mt}/{a3}"] = mu0_sm(Mt, a3)
c = mus["172.8/0.118"]
band = (mus["173.06/0.118"], mus["172.54/0.118"])
print(f"(4) SM quartic zero: central {c:.3e} GeV; M_t +-0.26 -> {band[0]:.2e} - {band[1]:.2e}; M_t +-1 -> {mus['173.8/0.118']:.2e} - {mus['171.8/0.118']:.2e}; "
      f"alpha_s +-0.0009 -> {mus['172.8/0.1189']:.2e} - {mus['172.8/0.1171']:.2e}", flush=True)
MPl, L4, v = 2.435e18, 2.25e-12, 246.22
lo, hi = math.log(min(band)), math.log(max(band))
exps = sorted(set(Fraction(p, q) for q in (1, 2, 3, 4, 6, 8) for p in range(-8, 9)))
hits = tot = 0; examples = []
for a in exps:
    for b in exps:
        cexp = 1 - a - b  # dimension: total exponent 1
        if abs(cexp.numerator) > 8 or cexp.denominator > 8:
            continue
        tot += 1
        val = float(a) * math.log(MPl) + float(b) * math.log(L4) + float(cexp) * math.log(v)
        if lo <= val <= hi:
            hits += 1
            if len(examples) < 8:
                examples.append(f"M_Pl^{a} Lambda^({b}/4) v^{cexp}")
frac = hits / tot
res["mu0"] = dict(sm_zero=mus, central=c, band_Mt_1sigma=band, numerology=dict(monomials=tot, hits=hits, fraction=frac, examples=examples),
                  verdict="mu0 is fixed by SM inputs (M_t, alpha_s) and moves by a factor ~2-3 for 1 sigma in M_t; among simple monomials "
                          "M_Pl^a Lambda^(b/4) v^c, a fraction lands inside this band by chance, so no 'explanation' of mu0 from those scales is "
                          "statistically meaningful; the dark dimension does not set it")
print(f"(4) numerology: {hits}/{tot} simple monomials land in the 1-sigma mu0 band ({100*frac:.1f}%); e.g. {examples[:3]}", flush=True)

# ---------------------------------------------------------------- QG1 asymptotic-safety boundary condition
src = open(os.path.join(HERE, "explore_pass12747_round.py"), encoding="utf-8").read().split("rows = []")[0]
G7 = {"__file__": os.path.join(HERE, "explore_pass12747_round.py")}
exec(src, G7)
lam_end, beta_vl, initial7, beta_sm7, OFF = G7["lam_end"], G7["beta_vl"], G7["initial"], G7["beta_sm"], G7["OFF3"]
K = 1 / (16 * math.pi ** 2)
def state_at(yp, tgt, mvl, Mt=172.80, a3=0.1180, zf=1.0):
    Mt0 = Mt - OFF; kw = dict(rtol=1e-8, atol=1e-11, max_step=0.5)
    y = solve_ivp(lambda t, y: beta_sm7(*y[:5]) + [0.0], (0, math.log(mvl / Mt0)), np.array(initial7(Mt, 125.20, a3) + [yp]), **kw).y[:, -1].copy()
    y[4] += (5 / 6) * 3 * K * y[5] ** 4 - zf * 2 * y[4] * 3 * K * y[5] ** 2 / 3
    return solve_ivp(lambda t, y: beta_vl(*y), (math.log(mvl / Mt0), math.log(tgt / Mt0)), y, **kw).y[:, -1]
fl47 = {r["M_VL_GeV"]: r["floor"] for r in json.load(open(os.path.join(ROOT, "data", "explore_pass12747_round.json")))["yprime_floor_vs_mass"]["rows"]}
asr = []
for mvl in (1740.0, 3000.0, 4000.0):
    try:
        yas = brentq(lambda p: lam_end(p, MPl, 172.80, 0.1180, 1.0, mvl), 0.05, 0.9, xtol=1e-5)
    except ValueError:
        yas = None
    if yas:
        st = state_at(yas, MPl, mvl); bl = beta_vl(*st)[4]
        lam_min = min(state_at(yas, 10 ** e, mvl)[4] for e in np.arange(4, 18.4, 0.5))
        asr.append(dict(M_VL_GeV=mvl, y_AS=yas, beta_lambda_MPl=float(bl), lambda_min_below_MPl=float(lam_min), floor_mu0=fl47.get(mvl)))
        print(f"(QG1) M_VL {mvl/1e3:.2f} TeV: lambda(M_Pl) = 0 needs y' = {yas:.3f} (mu0 floor {fl47.get(mvl)}); beta_lambda(M_Pl) = {bl:+.2e}; "
              f"min lambda below M_Pl = {lam_min:+.4f}", flush=True)
res["QG1_asymptotic_safety"] = dict(rows=asr,
                                    verdict="the mu0 floor is a tangency (lambda touches 0 with beta_lambda = 0 at mu0: a multiple-point/criticality condition). The "
                                            "Shaposhnikov-Wetterich condition lambda(M_Pl) = 0 instead needs y'_AS = 0.464 (1.74 TeV) to 0.431 (4 TeV), ~0.05-0.06 ABOVE the "
                                            "floor, with lambda dipping to -0.006 in between (metastable) and beta_lambda(M_Pl) ~ +9e-4. A y' measurement at "
                                            "+-0.02 would discriminate asymptotic-safety boundary conditions from mu0 criticality")

# ---------------------------------------------------------------- (5) qudits
qd = dict(qubit_GKP_gain=2.27, qutrit_GKP_gain=1.82, ququart_GKP_gain=1.87,
          bits_x_gain=dict(qubit=1 * 2.27, qutrit=math.log2(3) * 1.82, ququart=2 * 1.87),
          verdict="logical qutrits/ququarts beat break-even (gains 1.82/1.87, slightly below the qubit GKP gain ~2.3); per bosonic mode, larger d "
                  "stores more information at similar gain, so in oscillator hardware the advantage grows with d -- qutrits are not special, "
                  "but quantum hardware is where multi-level ('ternary-and-up') encoding genuinely pays")
res["qudits"] = qd
print(f"(5) qudit GKP: gains qubit {qd['qubit_GKP_gain']}, qutrit {qd['qutrit_GKP_gain']}, ququart {qd['ququart_GKP_gain']}; bits x gain {qd['bits_x_gain']}", flush=True)

# ---------------------------------------------------------------- (1) kick test
sys.argv = ["x", "Bprime", "1"]
src = open(os.path.join(HERE, "explore_pass12749_joint.py"), encoding="utf-8").read().split("start = {")[0]
GJ = {"__file__": os.path.join(HERE, "explore_pass12749_joint.py"), "__name__": "x"}
exec(src, GJ)
b47 = json.load(open(os.path.join(ROOT, "data", "explore_pass12747_joint_Bprime.json")))["best"]
def chi2_kick(d0):
    wb, wc, v0, f, beta, lam = b47
    E, cum, rho, dm = GJ["solve"](wb, wc, v0, "B", f=f, beta=beta, lam=lam, dphi0=d0)
    c_cmb, c_bao, c_sn, DMs = GJ["distances_chi2"](E, cum, wb, wc)
    A = GJ["limber"](E, cum, rho, dm, DMs) / GJ["I_ref"] * (wc / 0.12) ** GJ["pcorr"]
    return c_cmb + c_bao + c_sn + GJ["lens_chi2"](A)
kick = [dict(dphi0=d, chi2=chi2_kick(d)) for d in (-2.0, -1.0, -0.5, 0.0, 0.5, 1.0, 2.0)]
res["kick"] = dict(rows=kick, verdict="any initial field velocity at z ~ 2000 is catastrophic (d chi2 > 2000 for |phi'_i| >= 0.5): the kinetic "
                                      "energy acts as early dark energy and breaks the CMB distance fit; a kick cannot boost the crossing amplitude")
print("(1) kick profile: " + ", ".join(f"{k['dphi0']:+.1f}: {k['chi2']:.2f}" for k in kick), flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12749_round.json"), "w"), indent=1, default=float)
