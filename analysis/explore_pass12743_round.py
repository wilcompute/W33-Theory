"""Pass 12743 (Claude track): testing the A+B' merger (one modulus axion coupled to quintessence).
 (3/4 first) Axion fraction at m_a = 230 ueV from the 2025 string-spectrum range (Kaltschmidt-Redondo-Saikawa-Vaquero 2502.02398: 100% DM for
     95 <~ m_a <~ 450 ueV, Omega ~ m^-1.17) and dark-matter budget closure f_meso + f_axion = 1 with f_meso in [0.20, 0.50].
 (1) Growth test: extended Pass 12725 solver -> DESI CPL chi2, sigma8 ratio, f sigma8(z) vs an RSD compilation, S8 vs KiDS-Legacy,
     for the budget-allowed (f, beta) of the merger (beta = sqrt(2/k) p) and for the non-axion B'.
 (2) Varying constants: field velocity today and excursions -> bounds on d ln alpha / d phi from Yb+ clocks, Oklo, quasars;
     the threshold leak if KSVZ quarks track f_a(phi) (field-theory KSVZ is then excluded -> the merger's axion must be KSVZ-free/geometric).
 (3) f_a drift: m_a at the QCD epoch vs today; MADMAX frequency band.
 (5) Ternary per joule: minimum Eb/N0 to reach rate R bits/real dimension with uniform PAM-2/3/4 (mutual information) vs Shannon.
usage: py -3 analysis/explore_pass12743_round.py"""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
Ob, Om = 0.049, 0.31
w0c, s0, wac, sa, rho = -0.857, 0.057, -0.55, 0.235, -0.9
Cinv = np.linalg.inv(np.array([[s0 ** 2, rho * s0 * sa], [rho * s0 * sa, sa ** 2]]))
chi2_cpl = lambda w0, wa: float(np.array([w0 - w0c, wa - wac]) @ Cinv @ np.array([w0 - w0c, wa - wac]))

# ---------------------------------------------------------------- budget
m_lo, m_hi = 95.0, 450.0
frac = lambda m100: (m100 / 230.0) ** 1.17
budget = dict(axion_fraction_range=[frac(m_lo), frac(m_hi)], meso_range=[0.20, 0.50], axion_needed=[0.50, 0.80],
              m100_for_needed=[230 * 0.5 ** (1 / 1.17), 230 * 0.8 ** (1 / 1.17)])
res["budget"] = budget
print(f"(budget) at 230 ueV the post-inflation axion is {frac(m_lo):.2f}-{frac(m_hi):.2f} of DM (2502.02398); closure with mesogenesis 20-50% "
      f"needs 50-80%, i.e. 100%-DM mass {budget['m100_for_needed'][0]:.0f}-{budget['m100_for_needed'][1]:.0f} ueV: inside the simulated range")


# ---------------------------------------------------------------- extended solver
def model(lam, beta, f):
    def H2of(N, phi, dphi, V0, A):
        rb = 3 * Ob * math.exp(-3 * N); r1 = f * A * math.exp(-3 * N) * math.exp(beta * phi); r2 = (1 - f) * A * math.exp(-3 * N)
        V = V0 * math.exp(-lam * phi); H2 = (rb + r1 + r2 + V) / (3 - dphi ** 2 / 2)
        return H2, rb, r1, r2, V
    def run(V0, A):
        def rhs(N, y):
            phi, dphi = y; H2, rb, r1, r2, V = H2of(N, phi, dphi, V0, A)
            dlnH = -0.5 * (rb + r1 + r2 + H2 * dphi ** 2) / H2
            return [dphi, -(3 + dlnH) * dphi - (-lam * V + beta * r1) / H2]
        return solve_ivp(rhs, (-7.0, 0.0), [0.0, 0.0], rtol=1e-9, atol=1e-11, dense_output=True)
    def eqs(p):
        V0, A = abs(p[0]), abs(p[1]); sol = run(V0, A); phi, dphi = sol.sol(0.0); H2, rb, r1, r2, _ = H2of(0.0, phi, dphi, V0, A)
        return [H2 - 1, (rb + r1 + r2) / (3 * H2) - Om]
    V0, A = fsolve(eqs, [3 * 0.69, 3 * (Om - Ob)], xtol=1e-12); V0, A = abs(V0), abs(A); sol = run(V0, A)
    def Q(N):
        phi, dphi = sol.sol(N); H2, rb, r1, r2, _ = H2of(N, phi, dphi, V0, A)
        return H2, rb, r1, r2, -0.5 * (rb + r1 + r2 + H2 * dphi ** 2) / H2, dphi, phi
    H0q = Q(0.0); r10, r20 = H0q[2], H0q[3]
    Ns = np.linspace(-1.1, 0, 160)
    rapp = np.array([3 * Q(N)[0] - Q(N)[1] - (r10 + r20) * math.exp(-3 * N) for N in Ns])
    wv = -1 - np.gradient(np.log(rapp), Ns) / 3; a = np.exp(Ns)
    w0, wa = np.linalg.lstsq(np.vstack([np.ones_like(a), 1 - a]).T, wv, rcond=None)[0]
    def grhs(N, y):
        d1, dd1, d2, dd2, db, ddb = y; H2, rb, r1, r2, dlnH, dphi, _ = Q(N); o1, o2, ob = r1 / (3 * H2), r2 / (3 * H2), rb / (3 * H2)
        src = o1 * d1 + o2 * d2 + ob * db
        return [dd1, -(2 + dlnH - beta * dphi) * dd1 + 1.5 * (src + 2 * beta ** 2 * o1 * d1), dd2, -(2 + dlnH) * dd2 + 1.5 * src,
                ddb, -(2 + dlnH) * ddb + 1.5 * src]
    a0 = math.exp(-7.0)
    sg = solve_ivp(grhs, (-7.0, 0.0), [a0] * 6, rtol=1e-9, atol=1e-14, dense_output=True)
    def dm(N):
        d1, dd1, d2, dd2, db, ddb = sg.sol(N); H2, rb, r1, r2, *_ = Q(N)
        tot = r1 + r2 + rb
        return (r1 * d1 + r2 * d2 + rb * db) / tot, (r1 * dd1 + r2 * dd2 + rb * ddb) / tot
    _, _, _, _, _, dphi0, phi0 = Q(0.0)
    phi_z = lambda z: Q(-math.log(1 + z))[6]
    return dict(w0=w0, wa=wa, chi2=chi2_cpl(w0, wa), dm=dm, dphi0=dphi0, phi0=phi0, phi_z=phi_z)


ref = model(1e-6, 0.0, 0.0)
s8_planck = 0.832; sig8_planck = 0.811
rsd = [(0.067, 0.423, 0.055), (0.38, 0.497, 0.045), (0.51, 0.458, 0.038), (0.61, 0.436, 0.034), (0.70, 0.473, 0.041), (0.85, 0.315, 0.095),
       (1.48, 0.462, 0.045)]  # 6dFGS, BOSS DR12 x3, eBOSS LRG, ELG, QSO


def growth_stats(m):
    d0, _ = m["dm"](0.0); r0, _ = ref["dm"](0.0)
    s8r = d0 / r0  # same early amplitude (CMB-fixed)
    dchi = 0.0
    for z, val, err in rsd:
        N = -math.log(1 + z)
        d, dd = m["dm"](N); dr, ddr = ref["dm"](N)
        fs_m = sig8_planck * dd / r0; fs_r = sig8_planck * ddr / r0
        dchi += ((fs_m - val) ** 2 - (fs_r - val) ** 2) / err ** 2
    S8m = s8_planck * s8r
    kids = lambda S: ((S - 0.815) / (0.016 if S > 0.815 else 0.021)) ** 2
    return dict(sigma8_ratio=s8r, dchi2_rsd=dchi, S8=S8m, dchi2_kids=kids(S8m) - kids(s8_planck))


rows = []
cases = [("merger k=3 p=1/2", 0.41), ("merger k=7", 0.53), ("merger LVS-like", 0.61), ("merger k=3", 0.82)]
for name, beta in cases:
    for f in (0.36, 0.5, 0.8):
        best = None
        for lam in (0.6, 0.75, 0.9, 1.05):
            try:
                m = model(lam, beta, f)
            except Exception:
                continue
            if best is None or m["chi2"] < best[1]["chi2"]:
                best = (lam, m)
        lam, m = best; g = growth_stats(m)
        tot = m["chi2"] - chi2_cpl(-1, 0) + g["dchi2_rsd"] + g["dchi2_kids"]
        rows.append(dict(model=name, beta=beta, f=f, f_beta=f * beta, lam=lam, chi2_desi=m["chi2"], **g, dchi2_total_vs_LCDM=tot,
                         dphi0=m["dphi0"], dphi_since_z0p16=m["phi0"] - m["phi_z"](0.16), dphi_since_z2=m["phi0"] - m["phi_z"](2.0),
                         dphi_total=m["phi0"]))
for f, beta in ((0.5, 0.12), (0.5, 0.2), (0.8, 0.12), (0.8, 0.2)):
    best = None
    for lam in (0.6, 0.75, 0.9, 1.05):
        try:
            m = model(lam, beta, f)
        except Exception:
            continue
        if best is None or m["chi2"] < best[1]["chi2"]:
            best = (lam, m)
    lam, m = best; g = growth_stats(m)
    rows.append(dict(model="B' (non-axion)", beta=beta, f=f, f_beta=f * beta, lam=lam, chi2_desi=m["chi2"], **g,
                     dchi2_total_vs_LCDM=m["chi2"] - chi2_cpl(-1, 0) + g["dchi2_rsd"] + g["dchi2_kids"], dphi0=m["dphi0"],
                     dphi_since_z0p16=m["phi0"] - m["phi_z"](0.16), dphi_since_z2=m["phi0"] - m["phi_z"](2.0), dphi_total=m["phi0"]))
for r in rows:
    print(f"(1) {r['model']:18s} f {r['f']:.2f} beta {r['beta']:.2f} (f beta {r['f_beta']:.2f}): DESI chi2 {r['chi2_desi']:.2f}, sigma8 x{r['sigma8_ratio']:.3f}, "
          f"S8 {r['S8']:.3f}, d chi2 RSD {r['dchi2_rsd']:+.2f}, KiDS {r['dchi2_kids']:+.2f}, total vs LCDM {r['dchi2_total_vs_LCDM']:+.2f}")
res["growth"] = dict(rows=rows, chi2_LCDM_cpl=chi2_cpl(-1, 0), rsd=rsd, kids="S8 = 0.815 +0.016 -0.021 (KiDS-Legacy)",
                     note="CMB-normalised: early amplitude fixed, sigma8_LCDM = 0.811, S8_LCDM = 0.832",
                     verdict="growth kills the merger: with the axion at >= 36% of DM (2025 string range) and beta = 0.41-0.82, f beta >= 0.15 raises S8 "
                             "by 3-10% and every merger point is worse than LCDM overall (best +1.5); the non-axion B' with f beta = 0.06-0.10 beats LCDM by "
                             "2.8-4.1 including growth. Rule: f beta <~ 0.12 (S8), >~ 0.06 (DESI)")

# ---------------------------------------------------------------- (2) varying constants
H0yr = 68 / 3.0857e19 * 3.156e7
best_merge = min((r for r in rows if r["model"].startswith("merger")), key=lambda r: r["dchi2_total_vs_LCDM"])
dphi0 = abs(best_merge["dphi0"]); dz016 = abs(best_merge["dphi_since_z0p16"]); dz2 = abs(best_merge["dphi_since_z2"])
bounds = {"Yb+ clocks 2014 (2.1e-17/yr)": 2.1e-17 / (dphi0 * H0yr), "Yb+ PTB newest (2.5e-19/yr, unconfirmed)": 2.5e-19 / (dphi0 * H0yr),
          "Oklo (|da/a| < 1e-8 at z = 0.16)": 1e-8 / dz016, "quasars (|da/a| < 1e-6 at z ~ 2)": 1e-6 / dz2}
alpha = 1 / 137.036
ksvz_leak = {k: alpha * (4 / 9) / (2 * math.pi) * b for k, b in (("beta=0.53", 0.53), ("beta=0.82", 0.82))}
res["varying_constants"] = dict(field_velocity_today=dphi0, dphi_since_z0p16=dz016, dphi_since_z2=dz2, bounds_dlnalpha_dphi=bounds,
                                ksvz_threshold_leak=ksvz_leak,
                                verdict="the photon (and gluon) coupling of the modulus must be < ~1e-6 (2014 clocks) to ~1e-8 (newest) of gravitational "
                                        "strength; a field-theory KSVZ quark with M_Q = y f_a(phi) leaks d ln alpha/d phi ~ 3-4e-4 through its threshold "
                                        "-- excluded by 3-4 orders; the merger's axion must be geometric (no KSVZ quarks) and the modulus must not sit "
                                        "in any SM gauge kinetic function. It also cannot be the QCD gauge-kinetic modulus (alpha_s would vary O(1) per M_Pl)")
print(f"(2) field velocity today dphi/dN = {dphi0:.3f}, since z=0.16 {dz016:.3f}, since z=2 {dz2:.3f}; bounds on dln(alpha)/dphi: " +
      ", ".join(f"{k}: {v:.1e}" for k, v in bounds.items()) + f"; KSVZ threshold leak {ksvz_leak}")

# ---------------------------------------------------------------- (3) f_a drift and MADMAX band
drift = []
for r in rows:
    if r["model"].startswith("merger") and r["f"] == 0.5:
        shift = math.exp(r["beta"] * r["dphi_total"])  # m today / m early (rho1 ~ e^{beta phi} at fixed n)
        drift.append(dict(model=r["model"], beta=r["beta"], m_today_over_early=shift, m_today_if_early_230=230 * shift,
                          m_early_if_today_230=230 / shift, GHz_today=230 * shift / 4.1357))
res["fa_drift"] = dict(rows=drift, verdict="a coupled QCD axion's mass drifts by factor 2-5 since the QCD epoch (the coupling drives phi in matter domination); "
                                           "if f_a = mu0 at the QCD epoch the haloscope target today is 42-126 ueV (10-30 GHz). Moot once growth "
                                           "excludes the merger: A's uncoupled axion stays at 230 ueV")
for d in drift:
    print(f"(3) {d['model']}: m_today/m_QCD = {d['m_today_over_early']:.3f} -> today {d['m_today_if_early_230']:.0f} ueV ({d['GHz_today']:.1f} GHz) "
          f"if f_a(QCD) = mu0; early {d['m_early_if_today_230']:.0f} ueV if f_a(today) = mu0")

# ---------------------------------------------------------------- (5) ternary per joule
gh_x, gh_w = np.polynomial.hermite.hermgauss(80)
def mi_pam(L, snr):
    pts = np.arange(L) - (L - 1) / 2; pts = pts / math.sqrt(np.mean(pts ** 2)) * math.sqrt(snr)
    tot = 0.0
    for xi in pts:
        y = xi + math.sqrt(2) * gh_x
        den = np.mean(np.exp(-(y[:, None] - pts[None, :]) ** 2 / 2), axis=1)
        tot += np.sum(gh_w * np.log2(np.exp(-(y - xi) ** 2 / 2) / den)) / math.sqrt(math.pi)
    return tot / L
def ebn0_needed(L, R):
    if R >= math.log2(L) * 0.999:
        return None
    snr = brentq(lambda s: mi_pam(L, s) - R, 1e-4, 1e5)
    return 10 * math.log10(snr / (2 * R))   # Es/N0 per real dim = snr/2 ... Eb/N0 = snr/(2R)
pj = []
for R in (0.25, 0.5, 0.75, 0.9, 1.0, 1.2, 1.4):
    sh = 10 * math.log10((2 ** (2 * R) - 1) / (2 * R))
    row = dict(R=R, shannon_dB=sh)
    for L in (2, 3, 4):
        row[f"PAM{L}_dB"] = ebn0_needed(L, R)
    pj.append(row)
res["ternary_per_joule"] = dict(rows=pj, real_PAM3=["GDDR7 (3b/2sym)", "100BASE-T1 / 1000BASE-T1 automotive Ethernet", "USB4 v2 (80 Gb/s)"],
                                verdict="per joule, binary is within ~0.2 dB of Shannon for R <= 0.5 and nothing beats it there (deep space: binary + "
                                        "turbo/LDPC wins); ternary pays off only when bandwidth forces R ~ 0.9-1.4 bit/dim, where it saves ~1-3+ dB over "
                                        "binary (which cannot exceed 1) and is within ~0.3 dB of PAM4 -- i.e. bandwidth-limited wires, exactly where PAM3 ships")
for r in pj:
    print(f"(5) R = {r['R']}: Shannon {r['shannon_dB']:+.2f} dB, " + ", ".join(
        f"PAM{L} {r[f'PAM{L}_dB']:+.2f}" if r[f'PAM{L}_dB'] is not None else f"PAM{L} n/a" for L in (2, 3, 4)))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12743_round.json"), "w"), indent=1, default=lambda o: None)

# ---------------------------------------------------------------- (+) B' coupled component as a geometric ALP (not the QCD axion)
alp = []
for m in (1e-20, 1e-18, 1e-15, 1e-10):
    for fr in (0.5, 0.8):
        f = 1e17 * math.sqrt(fr / ((m / 1e-22) ** 0.5))  # theta ~ 1, Omega = 0.12 (m/1e-22)^0.5 (f/1e17)^2
        alp.append(dict(m_eV=m, fraction=fr, f_GeV=f, Lambda_h_eV=math.sqrt(m * f * 1e9)))
res["bprime_geometric_alp"] = dict(rows=alp, beta_needed=[0.12, 0.20], k_if_pure_modulus=[2 / 0.2 ** 2, 2 / 0.12 ** 2],
                                   verdict="B''s coupled boson as an ultralight geometric ALP: f ~ 1e14-1e16 GeV (string-natural) with a phi-independent "
                                           "confining scale Lambda_h ~ 0.5 keV - 3 MeV -- no naturalness problem since only f(phi) moves; needs beta = 0.12-0.20, "
                                           "i.e. f ~ s^-p with p sqrt(2/k) in that range (p ~ 0.1-0.25 for k = 3)")
print("(+) geometric ALP for B': " + ", ".join(f"m={r['m_eV']:.0e}, {r['fraction']}: f={r['f_GeV']:.1e} GeV, Lambda={r['Lambda_h_eV']:.1e} eV" for r in alp if r["fraction"] == 0.5))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12743_round.json"), "w"), indent=1, default=lambda o: None)
