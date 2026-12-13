"""Pass 12942 (Claude track).
 (1) A pseudo-Goldstone (two-cosine) small-field inflaton V = L^4 [1 - cos(x) + k (1 - cos 2x)], x = phi/f: the hilltop curvature
     eta = -(1 + 4k) M_P^2/f^2 must give n_s = 1 + 2 eta = 0.97, so |1 + 4k| = 0.015 (f/M_P)^2 (the tuning); H <= 6e6 GeV (isocurvature, Pass 12940)
     fixes L, epsilon = H^2/(8 pi^2 A_s M_P^2); inflaton mass m ~ L^2/f; gravitational-strength decay Gamma ~ m^3/(64 pi M_P^2) -> T_rh.
 (2) Radiative PQ breaking (sequestered soft masses at a singularity are positive): m_phi^2(mu) ~ m0^2 [1 - (3 y^2 N/(8 pi^2)) ln(M_s/mu)],
     N = colour multiplicity of A's quarks; c_m = |m_phi|/M_SS as a function of y.
 (5) Forecast: future n_s with sigma 0.002 (Simons Observatory / CMB-S4 + DESI-final), truth drawn from today's posteriors; P(BF(I:II) > 100)
     and P(BF < 0.01), with and without a 2.5-sigma neutrino tension persisting.
 (3)/(4) analytic, see the round document; (4) updates C-DM's prescription factor from 0.5 to the data posterior P(I) over the n_s data sets.
usage: py -3 analysis/toe_pass12942_round.py"""
import json, math, os, random
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
MP = 2.435e18; As = 2.1e-9

# ---- (1)
infl = {}
for H in (1e6, 6e6):
    L = (3 * H * H * MP * MP) ** 0.25
    eps = H * H / (8 * math.pi ** 2 * As * MP ** 2)
    for f in (1e16, 1e17, MP):
        tune = 0.015 * (f / MP) ** 2
        m = L * L / f
        G = m ** 3 / (64 * math.pi * MP ** 2)
        Trh = (90 / (math.pi ** 2 * 106.75)) ** 0.25 * math.sqrt(G * MP)
        infl[f"H {H:.0e}, f {f:.1e}"] = dict(Lambda=L, epsilon=eps, tuning_1p4k=tune, m_inf=m, T_rh_grav=Trh)
        print(f"(1) H {H:.0e}, f {f:.1e}: Lambda {L:.1e}, eps {eps:.0e}, tuning |1+4k| = {tune:.0e}, m_inf {m:.1e}, gravitational T_rh {Trh:.1e} GeV")
res["pngb_inflaton"] = infl

# ---- (2) radiative PQ breaking
Ms, mu0 = 5e15, 3.33e10
lnr = math.log(Ms / mu0); N = 3 * (1 + 2 * 2)  # (3,1)+2(3,2): 15 colour states
rad = {}
for y in (0.3, 0.35, 0.4, 0.5, 0.7):
    x = 3 * y * y * N / (8 * math.pi ** 2) * lnr
    rad[str(y)] = dict(run_factor=x, tachyonic=x > 1, c_m=math.sqrt(max(x - 1, 0)))
    print(f"(2) y_Q = {y}: running factor {x:.2f} -> {'tachyonic, c_m = %.2f' % math.sqrt(x - 1) if x > 1 else 'no PQ breaking'}")
ymin = math.sqrt(8 * math.pi ** 2 / (3 * N * lnr))
res["radiative_PQ"] = dict(by_y=rad, y_min=ymin, verdict="c_m is set by y_Q (0 at y = %.2f, ~1 at y ~ 0.5): the band is not narrowed, the axion-top correlation measures y_Q" % ymin)
print(f"(2) PQ breaks radiatively only for y_Q >= {ymin:.2f}; c_m runs from 0 to ~1 over y_Q = {ymin:.2f}-0.5 -> band not narrowed")

# ---- (4) C-DM prescription factor from data
r34 = json.load(open(os.path.join(ROOT, "data", "toe_pass12934_extras.json")))["prescription_BF_by_dataset"]
r41 = json.load(open(os.path.join(ROOT, "data", "toe_pass12941_round.json")))["joint"]
bfs = list(r34.values()) + [v["BF_I_II"] for v in r41.values()]
pI = [b / (1 + b) for b in bfs]
res["CDM_prescription_factor"] = [min(pI), max(pI)]
print(f"(4) P(prescription I | data) over n_s data sets and neutrino-tension cases: {min(pI):.2f}-{max(pI):.3f} (replaces C-DM's prior 0.5)")

# ---- (5) forecast
def gavg(lo, hi, m, s, n=400):
    xs = np.linspace(lo, hi, n); return float(np.mean(np.exp(-0.5 * ((xs - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))))
fc = json.load(open(os.path.join(ROOT, "data", "toe_pass12932_round.json")))["critical"]["fraction_fine"]
LII = lambda m, s: (1 - fc) * gavg(0.955, 0.9649, m, s) + fc * gavg(0.967, 0.980, m, s)
LI = lambda m, s: gavg(0.950, 0.990, m, s)
random.seed(3)
fore = {}
for lab, (mu, sd) in {"truth ~ CMB-SPA+DESI (0.9737 +- 0.0025)": (0.9737, 0.0025), "truth ~ CMB-SPA (0.9693 +- 0.0029)": (0.9693, 0.0029),
                      "truth ~ Planck PR4 (0.9638 +- 0.0040)": (0.9638, 0.0040)}.items():
    for nu in (0.0, 2.5):
        hi = lo = 0
        for _ in range(2000):
            t = random.gauss(mu, sd); obs = random.gauss(t, 0.002)
            bf = LI(obs, 0.002) / LII(obs, 0.002) * math.exp(nu * nu / 2) ** 0  # n_s only
            if nu > 0:
                bf *= (0.5 + 0.5 * math.exp(-2.16) * math.exp(nu * nu / 2)) / 1.0  # neutrino tension persists: w0wa branch of I relieves it, II does not
            hi += bf > 100; lo += bf < 0.01
        fore[f"{lab}, nu tension {nu}"] = dict(P_decisive_I=hi / 2000, P_decisive_II=lo / 2000)
        print(f"(5) {lab}, neutrino tension {nu} sigma: P(BF > 100) = {hi / 2000:.2f}, P(BF < 0.01) = {lo / 2000:.2f}")
res["forecast"] = fore
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12942_round.json"), "w"), indent=1)
print("wrote data/toe_pass12942_round.json")
