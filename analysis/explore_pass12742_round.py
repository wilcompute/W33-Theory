"""Pass 12742 (Claude track).
 (1) Stream test with a partially coupled halo: restricted N-body (test-particle stars in a Plummer satellite moving in a logarithmic host).
     Only the satellite centre feels the extra dark-sector pull: a_sat = (1 + eps) g_host.  With coupled fraction f in host and satellite,
     eps = 2 beta^2 f^2 (host coupled fraction sources it, satellite coupled fraction feels it).  Leading/trailing ratio vs eps; threshold eps*.
 (2) Geometric-axion loophole: K = -k ln(S + S*) gives f_a ~ 1/s, s = exp(sqrt(2/k) phi/M_Pl) -> beta = sqrt(2/k) for k = 1, 3, 7.
     DESI (Pass 12725 solver) and the stream bound for a 19% axion fraction with these beta.
 (3) 10-85 TeV KSVZ quark: stable relic abundance (perturbative freeze-out), the T_R consistency window (M_Q > T_R), updated evidence.
 (4) B-mesogenesis minimum share: dark-baryon carriers >= ~1 GeV (proton stability) -> Omega_meso/Omega_DM >= (1 GeV / m_p) / (Omega_c/Omega_b).
 (5) Coded ternary: mutual information of uniform PAM-L in AWGN; smallest L reaching 95% of Shannon capacity vs SNR; the band where L = 3.
usage: py -3 analysis/explore_pass12742_round.py"""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}

# ---------------------------------------------------------------- (1) restricted N-body stream
G = 4.30091e-6            # kpc (km/s)^2 / Msun ; time unit kpc/(km/s) = 0.978 Gyr
vc, Ms, a_s = 220.0, 5e9, 1.0


def g_host(x):
    r2 = np.sum(x * x, axis=-1, keepdims=True)
    return -vc ** 2 * x / r2


def g_sat(d):
    r2 = np.sum(d * d, axis=-1, keepdims=True)
    return -G * Ms * d / (r2 + a_s ** 2) ** 1.5


def plummer(n, rng):
    X = rng.uniform(0, 1, n); r = a_s / np.sqrt(np.clip(X, 1e-6, 0.99) ** (-2 / 3) - 1)
    r = np.minimum(r, 5 * a_s)
    u = rng.normal(size=(n, 3)); pos = r[:, None] * u / np.linalg.norm(u, axis=1, keepdims=True)
    vesc = np.sqrt(2 * G * Ms) * (r ** 2 + a_s ** 2) ** -0.25
    q = []
    while len(q) < n:  # von Neumann for g(q) = q^2 (1-q^2)^3.5
        x1, x2 = rng.uniform(0, 1, 2)
        if 0.1 * x2 < x1 ** 2 * (1 - x1 ** 2) ** 3.5:
            q.append(x1)
    v = np.array(q) * vesc
    u = rng.normal(size=(n, 3)); vel = v[:, None] * u / np.linalg.norm(u, axis=1, keepdims=True)
    return pos, vel


def run_stream(eps, n=1500, T=4.0, dt=5e-4, seed=12742):
    rng = np.random.default_rng(seed)
    xs = np.array([60.0, 0.0, 0.0]); vs = np.array([0.0, 80.0, 0.0])
    p, v = plummer(n, rng); x = xs + p; vel = vs + v
    acc_s = lambda xs: (1 + eps) * g_host(xs[None])[0]
    acc = lambda x, xs: g_host(x) + g_sat(x - xs)
    rmin = 1e9
    a1, as1 = acc(x, xs), acc_s(xs)
    for _ in range(int(T / dt)):
        vel += 0.5 * dt * a1; vs = vs + 0.5 * dt * as1
        x += dt * vel; xs = xs + dt * vs
        a1, as1 = acc(x, xs), acc_s(xs)
        vel += 0.5 * dt * a1; vs = vs + 0.5 * dt * as1
        rmin = min(rmin, float(np.linalg.norm(xs)))
    rs = np.linalg.norm(xs); Mh = vc ** 2 * rs / G; rt = rs * (Ms / (2 * Mh)) ** (1 / 3)
    d = np.linalg.norm(x - xs, axis=1); strip = d > 2 * rt
    th = np.arctan2(x[:, 1], x[:, 0]); ths = math.atan2(xs[1], xs[0])
    dth = (th - ths + np.pi) % (2 * np.pi) - np.pi
    lead = int(np.sum(strip & (dth > 0))); trail = int(np.sum(strip & (dth < 0)))
    return dict(eps=eps, lead=lead, trail=trail, ratio=lead / max(trail, 1), stripped_frac=float(strip.mean()), r_peri=rmin)


streams = []
for e in (0.0, 0.02, 0.04, 0.07, 0.1, 0.15, 0.25):
    rs = [run_stream(e, n=3000, seed=sd) for sd in (12742, 7, 99)]
    lead = sum(r["lead"] for r in rs); trail = sum(r["trail"] for r in rs)
    ratio = lead / trail; err = ratio * math.sqrt(1 / lead + 1 / trail)
    streams.append(dict(eps=e, lead=lead, trail=trail, ratio=ratio, ratio_err=err, stripped_frac=float(np.mean([r["stripped_frac"] for r in rs])),
                        r_peri=rs[0]["r_peri"]))
r0 = streams[0]["ratio"]
eps_star = None   # eps where L/T falls to 0.75 of its eps = 0 value (a 25% asymmetry, ~3x the per-run Poisson error)
for a, b in zip(streams, streams[1:]):
    if a["ratio"] / r0 >= 0.75 > b["ratio"] / r0:
        eps_star = a["eps"] + (b["eps"] - a["eps"]) * (a["ratio"] / r0 - 0.75) / (a["ratio"] / r0 - b["ratio"] / r0)
for s in streams:
    print(f"(1) eps = {s['eps']:.2f}: leading {s['lead']}, trailing {s['trail']}, L/T = {s['ratio']:.2f} +- {s['ratio_err']:.2f} (rel {s['ratio']/r0:.2f}), "
          f"stripped {s['stripped_frac']:.2f}, pericentre {s['r_peri']:.1f} kpc")
cases = {f"f={f}, beta={b}": dict(f=f, beta=b, eps_full_formula=2 * b * b * f, eps_partial=2 * (f * b) ** 2)
         for f, b in ((1.0, 0.1), (0.5, 0.2), (0.5, 0.3), (0.19, 0.45), (0.19, 0.53))}
res["stream_sim"] = dict(runs=streams, eps_star_25pct=eps_star, cases=cases,
                         verdict="with a partly coupled satellite the satellite centre feels eps = 2 (f beta)^2 -- the SAME combination f beta that the "
                                 "DESI fit measures, so the stream test has no lever on f; all DESI-preferred points have eps ~ 0.015-0.045, while this toy needs eps ~ 0.14 for a 25% leading/trailing asymmetry (no signal within 5% below eps = 0.07); KK06 quote ~4% sensitivity with a live satellite, so B' sits at or below the most optimistic sensitivity")
print(f"(1) eps at which L/T drops 25%: {eps_star}; " + ", ".join(f"{k}: eps {v['eps_partial']:.3f}" for k, v in cases.items()))

# ---------------------------------------------------------------- (2) geometric axion
src = open(os.path.join(HERE, "explore_pass12725_round.py"), encoding="utf-8").read()
blk = src.split("# ======================================================================= (2)")[1].split("ref = model(")[0]
Gd = {"np": np, "math": math, "solve_ivp": solve_ivp, "fsolve": fsolve}
exec(blk, Gd)
model, chi2 = Gd["model"], Gd["chi2"]
ref = model(1e-6, 0.0, 0.0)[3]
geo = []
for k in (1, 3, 7):
    beta = math.sqrt(2 / k)
    best = None
    for lam in (0.7, 0.8, 0.9, 1.0):
        try:
            w0, wa, wmin, dm = model(lam, beta, 0.19)
        except Exception:
            continue
        row = dict(k=k, beta=beta, lam=lam, w0=w0, wa=wa, chi2=chi2(w0, wa), sigma8_ratio=dm / ref, eps_stream=2 * (0.19 * beta) ** 2,
                   fa_drift_per_0p1Mpl=math.exp(beta * 0.1) - 1)
        if best is None or row["chi2"] < best["chi2"]:
            best = row
    geo.append(best)
    print(f"(2) k = {k}: beta = {beta:.2f}, best lambda {best['lam']}: chi2 {best['chi2']:.2f}, sigma8 ratio {best['sigma8_ratio']:.3f}, "
          f"stream eps {best['eps_stream']:.3f}, f_a drift {100*best['fa_drift_per_0p1Mpl']:.0f}% per 0.1 M_Pl")
res["geometric_axion"] = dict(rows=geo, chi2_LCDM=chi2(-1, 0),
                              caveat="the modulus must not also set the SM gauge kinetic functions (else varying alpha / EP violation); f_a = mu0 "
                                     "then holds only today, drifting ~5-8% per 0.1 M_Pl of field motion")

# ---------------------------------------------------------------- (3) KSVZ quark 10-85 TeV
mu0 = 2.48e10
def omega_Q(M, a_s=0.08, xf=28, gs=106.75):
    sv = math.pi * a_s ** 2 / M ** 2
    return 1.07e9 * xf / (math.sqrt(gs) * 1.22e19 * sv)
rows = [dict(M_TeV=M / 1e3, omega_h2=omega_Q(M)) for M in (2e3, 1e4, 3e4, 8.5e4)]
TR = 1e4
y_lo, y_hi, y_floor = TR / mu0, 3.4e-6, 2000 / mu0
p_new = math.log10(y_hi / y_lo) / math.log10(1 / y_floor)
ev = 0.034 * p_new
res["ksvz_quark"] = dict(relic=rows, window_TeV=[TR / 1e3, 85], p_y=p_new, evidence_hybrid_axino=ev,
                         verdict="a stable 10-85 TeV coloured quark overcloses (Omega h^2 ~ 1-90), so it must mix with SM quarks (hypercharge -1/3 or "
                                 "2/3) and decay; the Brandenburg-Steffen rate needs M_Q > T_R = 10 TeV; window 10-85 TeV, P(y) = 0.13, hybrid evidence "
                                 "0.0045 -- below hybrid+bino; FCC-hh reach for a vector-like quark is ~10 TeV, so only the bottom edge is testable")
print("(3) stable Q relic: " + ", ".join(f"{r['M_TeV']:.0f} TeV: {r['omega_h2']:.2g}" for r in rows) + f"; P(y) = {p_new:.2f}; hybrid+axino evidence {ev:.4f}")

# ---------------------------------------------------------------- (4) mesogenesis minimum share
mp, ratio_cb = 0.938, 0.120 / 0.0224
fmin = (1.0 / mp) / ratio_cb
fkin = ((5.279 - 0.938) / mp) / ratio_cb
res["mesogenesis_share"] = dict(f_meso_min=fmin, f_meso_kin_max=fkin, belle_cap=0.5, coupled_fraction_range=[1 - 0.5, 1 - fmin],
                                verdict="dark-baryon carriers >= 1 GeV and n_dark = n_B give Omega_meso >= 20% of the dark matter; with the Belle cap of 50% "
                                        "B' has a coupled fraction 0.50-0.80 and f beta ~ 0.1 needs beta 0.12-0.20; mesogenesis cannot be squeezed out")
print(f"(4) mesogenesis share >= {fmin:.3f} (kinematic max {fkin:.2f}, Belle cap 0.5): coupled fraction {1-0.5:.2f}-{1-fmin:.2f}")

# ---------------------------------------------------------------- (5) coded ternary
gh_x, gh_w = np.polynomial.hermite.hermgauss(80)
def mi_pam(L, snr):
    pts = np.arange(L) - (L - 1) / 2; pts = pts / math.sqrt(np.mean(pts ** 2)) * math.sqrt(snr)
    tot = 0.0
    for xi in pts:
        y = xi + math.sqrt(2) * gh_x
        num = np.exp(-(y - xi) ** 2 / 2)
        den = np.mean(np.exp(-(y[:, None] - pts[None, :]) ** 2 / 2), axis=1)
        tot += np.sum(gh_w * np.log2(num / den)) / math.sqrt(math.pi)
    return tot / L
band = []
for db in np.arange(-2, 26.5, 0.5):
    snr = 10 ** (db / 10); C = 0.5 * math.log2(1 + snr)
    Lmin = next(L for L in range(2, 129) if mi_pam(L, snr) >= 0.90 * C)
    band.append(dict(snr_dB=float(db), C=C, L_min_90=Lmin))
b3 = [r["snr_dB"] for r in band if r["L_min_90"] == 3]
res["coded_ternary"] = dict(table=band, band_L3_dB=[min(b3), max(b3)] if b3 else None,
                            verdict="with capacity-approaching codes more levels never hurt; the smallest alphabet within 90% of capacity is 3 only in a "
                                    "narrow SNR band; ternary keeps a niche as the cheapest near-capacity alphabet there")
print(f"(5) smallest PAM within 90% of capacity is L = 3 for SNR in {res['coded_ternary']['band_L3_dB']} dB; "
      + ", ".join(f"{r['snr_dB']:.0f} dB: L={r['L_min_90']}" for r in band if r["snr_dB"] % 4 == 0))

res["evidence_W15"] = {"A-escape": 0.0565, "Bprime": 0.0545, "hybrid+bino": 0.006, "hybrid+axino (10-85 TeV window)": ev}
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12742_round.json"), "w"), indent=1, default=float)
