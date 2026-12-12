"""Pass 12922 (Claude track): conjecture test - does the Higgs quartic vanish at the highest finitely-natural scale?
 The sqrt(v M_Pl) coincidence (Passes 12684, 12698, 12917) has a physical reading found in the literature search for this pass:
 Catinari, Del Grosso, Di Giovanni, Urbano, arXiv:2504.17846 (2025), Eq. (5): a heavy sector of mass M coupled to the SM only through
 gravity shifts the Higgs mass by  delta m_h^2 = 4 xi N M^4 / ((4 pi)^2 Mbar^2)  (one loop, xi = Higgs non-minimal coupling, N heavy
 states), so finite naturalness (delta m_h^2 <~ m_h^2) caps heavy new physics at M_nat ~ 1e10-1e11 GeV xi^(-1/4) ~ sqrt(m_h Mbar).
 Earlier versions of the same bound: Salvio-Strumia agravity M <~ sqrt(M_Pl M_h) (2014). The Kim-Nilles relation mu ~ f_a^2/M_Pl (1984)
 is the SUSY form of v ~ f^2/Mbar.
 Conjecture C: the SM quartic vanishes exactly where the gravitational correction from the heavy sector saturates m_h^2, i.e.
   lambda(M) = 0   and   4 |xi| N M^4 / ((4 pi)^2 Mbar^2) = m_h^2.
 This pass computes (1) the |xi| N that C requires as a function of M_t and alpha_s, (2) the M_t that C predicts for benchmark |xi| N
 (one-loop-induced 1/(4pi)^2, conformal 1/6, 1), (3) how well FCC-ee would measure |xi| N, and (4) the axion mass if the heavy sector is
 completion A's Peccei-Quinn sector (f_a = M).
usage: py -3 analysis/toe_pass12922_conjecture.py   (~2 min)"""
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
mu0 = G3["mu0"]
MBAR, MH = 2.435e18, 125.20
FOURPI2 = (4 * math.pi) ** 2


def xiN_needed(M):
    return FOURPI2 * MBAR ** 2 * MH ** 2 / (4 * M ** 4)


def ma_ueV(fa):  # QCD axion mass, Gorghetto-Villadoro 5.69 ueV (1e12 GeV / f_a)
    return 5.69 * 1e12 / fa


# ---- (1) required |xi| N versus M_t
rows = []
for a_s in (0.1180, 0.1183):
    for mt in (172.30, 172.56, 172.80, 173.10):
        M = mu0(mt, a3=a_s)
        rows.append(dict(alpha_s=a_s, Mt=mt, mu0_GeV=M, xiN_needed=xiN_needed(M), m_a_ueV=ma_ueV(M)))
        print(f"alpha_s {a_s}  M_t {mt:.2f}: mu0 = {M:.3e} GeV, C needs |xi| N = {xiN_needed(M):.3g}, axion (f_a = mu0) {ma_ueV(M):.0f} ueV")
res["required_xiN"] = rows

# local slope d log10 mu0 / d M_t
s = (math.log10(mu0(172.90, a3=0.1180)) - math.log10(mu0(172.70, a3=0.1180))) / 0.20
res["dlog10mu0_dMt"] = s
res["dMt_per_decade_xiN"] = 0.25 / s
print(f"d log10 mu0/d M_t = {s:.3f} per GeV -> one decade in |xi| N moves the predicted M_t by {0.25 / s:.3f} GeV")

# ---- (2) predicted M_t for benchmarks
bench = {"one-loop-induced xi = 1/(4 pi)^2, N = 1": 1 / FOURPI2, "conformal xi = 1/6, N = 1": 1 / 6, "xi = 1, N = 1": 1.0,
         "conformal xi = 1/6, N = 9 (three KSVZ colour-triplet Dirac quarks)": 1.5}
pred = []
for lab, xn in bench.items():
    M = (FOURPI2 * MBAR ** 2 * MH ** 2 / (4 * xn)) ** 0.25
    for a_s in (0.1180, 0.1183):
        mt = brentq(lambda m: math.log(mu0(m, a3=a_s)) - math.log(M), 170.5, 175.0, xtol=1e-4)
        pred.append(dict(benchmark=lab, xiN=xn, M_GeV=M, alpha_s=a_s, Mt_predicted=mt, pull_toponium=(mt - 172.80) / 0.26,
                         pull_direct=(mt - 172.56) / 0.31, m_a_ueV=ma_ueV(M)))
        print(f"{lab:66s} M = {M:.2e}, alpha_s {a_s}: M_t = {mt:.3f} (toponium {(mt - 172.80) / 0.26:+.1f} s, direct "
              f"{(mt - 172.56) / 0.31:+.1f} s), m_a = {ma_ueV(M):.0f} ueV")
res["predictions"] = pred

# ---- (3) FCC-ee reach on |xi| N: sigma(M_t) 0.040 GeV total (17 MeV stat + conversion), sigma(alpha_s) 0.0001,
#      lambda-running theory 0.10 GeV-equivalent in M_t (NNLO matching, Buttazzo et al. level)
dl_as = (math.log10(mu0(172.80, a3=0.1181)) - math.log10(mu0(172.80, a3=0.1179))) / 0.0002
sig_log_mu0 = math.hypot(math.hypot(s * 0.040, dl_as * 0.0001), s * 0.10)
res["fcc"] = dict(dlog10mu0_dalpha_s=dl_as, sigma_log10_mu0=sig_log_mu0, sigma_log10_xiN=4 * sig_log_mu0,
                  factor_on_xiN=10 ** (4 * sig_log_mu0),
                  factor_on_xiN_if_theory_0p04=10 ** (4 * math.hypot(math.hypot(s * 0.040, dl_as * 0.0001), s * 0.04)), today_sigma_log10_xiN=4 * math.hypot(math.hypot(s * 0.26, dl_as * 0.0009), s * 0.10))
print(f"FCC-ee: sigma(log10 mu0) = {sig_log_mu0:.3f} -> |xi| N known to a factor {10 ** (4 * sig_log_mu0):.1f}; "
      f"today: factor {10 ** res['fcc']['today_sigma_log10_xiN']:.0f}")

res["verdict"] = (
    "Conjecture C (lambda vanishes at the highest finitely-natural scale of arXiv:2504.17846) turns the sqrt(v Mbar) numerology into a statement "
    "about one number, |xi| N. Because M enters as M^4, the prediction is stiff: a decade in |xi| N moves M_t by only ~0.17 GeV, so every "
    "benchmark from the loop-induced xi to xi N = 1.5 lands in 172.3-172.9 GeV, inside today's band - C is consistent but not yet predictive. "
    "It is not a derivation: lambda(M) = 0 is imposed, not produced, and the sign of the gravitational shift (needed for it to generate rather "
    "than merely bound the weak scale) is not fixed by Eq. (5). FCC-ee (M_t 40 MeV, alpha_s 1e-4) fixes |xi| N to a factor ~4 with today's 0.10 GeV running uncertainty, "
    "a factor ~2 if that drops to 0.04 GeV: enough to separate conformal from loop-induced xi (factor 26) for a known N, not to fix N. Not new evidence for completion A; the ledger is unchanged (Pass 12915 policy: no new measurement).")
print(res["verdict"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12922_conjecture.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12922_conjecture.json")
