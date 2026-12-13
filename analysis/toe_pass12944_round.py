"""Pass 12944 (Claude track).
 (1) Cross-track flavour test: the parallel track's lower-bound Yukawa texture (analysis/TOE_20261213_EXACT_SPINOR_INTERACTIONS_YUKAWA_PROTECTED_CONTROL.md
     sec. 4: minimum orders [[4,4,5],[4,4,5],[5,5,6]] after the minimum-order coefficients vanish). If saturated, Y_ij = c_ij eps^n_ij with O(1)
     complex c_ij (log-normal |c|, uniform phase). Fair null: Monte Carlo of singular-value ratios against up-type m_c/m_t ~ 1/290, m_u/m_c ~ 1/600
     (at ~1e10 GeV, order of magnitude); best eps scanned. Control: a Froggatt-Nielsen texture with distinct rows [[8,6,4],[6,4,2],[4,2,0]].
 (2) Information per experiment per year to 2045 (three-model bits from the ledger + Pass 12943 dates).
 (3) Neutrino likelihood refit: Gaussian matched to the FC limit 0.053 instead of the Bayesian 0.0642; Bayes factor range.
 (4) Trials for derived-structure agreements: our mu0 at 2012 inputs (M_t 173.2, alpha_s 0.1184) vs the 2012 F-theory M_SS ~ 5e10.
usage: py -3 analysis/toe_pass12944_round.py"""
import io, contextlib, json, math, os
import numpy as np
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
rng = np.random.default_rng(11)

# ---- (1)
def frac(nmat, eps, n=20000):
    nmat = np.array(nmat, float)
    c = np.exp(rng.normal(0, 0.5, (n, 3, 3))) * np.exp(1j * rng.uniform(0, 2 * np.pi, (n, 3, 3)))
    Y = c * eps ** nmat
    s = np.linalg.svd(Y, compute_uv=False)
    r21, r32 = s[:, 1] / s[:, 0], s[:, 2] / s[:, 1]
    ok = (np.abs(np.log10(r21 / (1 / 290))) < 0.5) & (np.abs(np.log10(r32 / (1 / 600))) < 0.5)
    return ok.mean(), np.median(r21), np.median(r32)
fl = {}
for lab, nm in (("parallel texture (lower bound saturated)", [[4, 4, 5], [4, 4, 5], [5, 5, 6]]), ("FN control [[8,6,4],[6,4,2],[4,2,0]]", [[8, 6, 4], [6, 4, 2], [4, 2, 0]])):
    best = max(((frac(nm, e),) + (e,) for e in np.linspace(0.02, 0.6, 30)), key=lambda t: t[0][0])
    (p, m21, m32), e = best
    fl[lab] = dict(best_eps=e, P_match=p, median_r21=m21, median_r32=m32)
    print(f"(1) {lab}: best eps {e:.2f}: P(both up-type ratios within 0.5 dex) = {p:.4f}; median m2/m3 {m21:.2e}, m1/m2 {m32:.2e}")
res["flavour"] = fl

# ---- (2)
L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
bits = L["information_bits_three_models"]
when = {"haloscopes by ~2035 (A's band)": 2033, "Belle II inclusive 50 ab-1": 2042, "broadband to 1.5 meV by ~2045": 2045,
        "FCC-ee M_t inside C-DM band 172.50-172.85 (P|A,B' ~ 0.45 from today's M_t)": 2060, "FCC-hh top partner to ~10 TeV": 2075}
rate = sorted(((k, b, when[k], b / (when[k] - 2026)) for k, b in bits.items() if k in when), key=lambda t: -t[3])
res["bits_per_year"] = [dict(experiment=k, bits=b, year=y, bits_per_year=r) for k, b, y, r in rate]
for k, b, y, r in rate:
    print(f"(2) {k[:55]:55s} {b:.2f} bits by ~{y}: {r:.3f} bits/yr")

# ---- (3)
def bayes_up(mu, s):
    from scipy.optimize import brentq
    c0 = norm.sf(0, mu, s); return brentq(lambda U: (norm.cdf(U, mu, s) - norm.cdf(0, mu, s)) / c0 - 0.95, 0, 1)
Sig = lambda m1: m1 + math.sqrt(m1 ** 2 + 7.4e-5) + math.sqrt(m1 ** 2 + 2.51e-3)
def bf(mu, s):
    ms = np.logspace(-4, -1, 2000); return norm.pdf(Sig(0), mu, s) / np.mean([norm.pdf(Sig(m), mu, s) for m in ms])
r43 = json.load(open(os.path.join(ROOT, "data", "toe_pass12943_round.json")))["nu_likelihood"]
# simple alternative: narrower likelihood with the same mean whose Bayesian 95% limit equals 0.053
from scipy.optimize import brentq
s_alt = brentq(lambda ss: bayes_up(r43["mean"], ss) - 0.053, 0.005, 0.039)
res["nu_refit"] = dict(fit_bayes=dict(mean=r43["mean"], sigma=r43["sigma"], BF=bf(r43["mean"], r43["sigma"])),
                       fit_tight=dict(mean=r43["mean"], sigma=s_alt, BF=bf(r43["mean"], s_alt)))
print(f"(3) BF(m_nu1 = 0 : free): {bf(r43['mean'], r43['sigma']):.2f} (Bayes-matched) to {bf(r43['mean'], s_alt):.2f} (limit 0.053, sigma {s_alt:.3f})")

# ---- (4)
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
mu0 = G3["mu0"]
m12 = mu0(173.2, a3=0.1184)
res["derived_trials"] = dict(mu0_2012_inputs=m12, Ibanez_MSS=5e10, ratio=5e10 / m12, mu0_today=mu0(172.71, a3=0.1180))
print(f"(4) mu0 at 2012 inputs (173.2, 0.1184) = {m12:.1e} vs the 2012 F-theory M_SS 5e10 (ratio {5e10 / m12:.1f}); today's agreement is a drift, not a prediction")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12944_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12944_round.json")
