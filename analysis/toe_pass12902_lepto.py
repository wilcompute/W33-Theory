"""Pass 12902 (Claude track), completion A's neutrino ordering against current data.
 Re-runs Pass 12901's MFV resonant-leptogenesis scans (Lambda = f_a, both orderings, lightest mass 0) keeping the m_bb samples of the
 successful points, then forms the posterior odds NO : IO for A as a product of
   * the leptogenesis success fractions (the fraction of A's prior volume that gives eta_B >= observed: a marginal-likelihood proxy);
   * cosmology: DESI DR2 BAO + CMB in LCDM, Sum m_nu < 0.0642 eV (95%), modelled as a half-Gaussian likelihood with sigma = 0.0642/1.96;
     variant w0waCDM, Sum < 0.163 eV (95%) (arXiv:2503.14744);
   * 0nubb: KamLAND-Zen T1/2 > 3.8e26 yr (90%), m_bb < 28-122 meV (arXiv:2406.11438), likelihood exp(-1.355 (m/m_lim)^2) (zero best fit,
     Gaussian in the rate), averaged over a log-uniform m_lim in the NME range;
   * oscillations: NuFIT 6.0, Delta chi^2(IO - NO) = 6.1 with SK atmospheric, ~0 without (arXiv:2410.05380).
 Also: the fraction of A-IO's m_bb above the LEGEND-1000 (9-21 meV, arXiv:2107.11462) and nEXO (4.7-20.3 meV, arXiv:2106.16243) reaches.
usage: py -3 analysis/toe_pass12902_lepto.py   (~2 min)"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "toe_pass12901_lepto.py"), encoding="utf-8").read().split('res["orderings"] = scan')[0]
hook = '        scan[f"{oname}|{lname}"] = r'
assert hook in src
src = src.replace(hook, hook + "\n        SAMPLES[f\"{oname}|{lname}\"] = mb[ok].copy()")
src = src.replace('(("Lambda = M_GUT", MGUT), ("Lambda = f_a", FA))', '(("Lambda = f_a", FA),)')
G = {"__file__": os.path.join(HERE, "toe_pass12901_lepto.py"), "__name__": "p12901l", "SAMPLES": {}}
exec(src, G)
S = G["SAMPLES"]; scan = G["scan"]
NO, IO = "NO (m1 = 0)|Lambda = f_a", "IO (m3 = 0)|Lambda = f_a"
fs = {k: scan[k]["frac_ge_obs"] for k in (NO, IO)}; sig = {k: scan[k]["sum_mnu_meV"] / 1e3 for k in (NO, IO)}
res = dict(success=fs, sum_eV=sig)

L_cos = {}
for nm, b95 in (("DESI DR2 + CMB, LCDM (Sum < 0.0642)", 0.0642), ("DESI DR2 + CMB, w0wa (Sum < 0.163)", 0.163)):
    s_ = b95 / 1.96; L_cos[nm] = math.exp(-(sig[IO] ** 2 - sig[NO] ** 2) / (2 * s_ ** 2))
mlims = np.exp(np.linspace(math.log(28), math.log(122), 201))


def L_klz(mb):                                                       # averaged over NME
    return float(np.mean(np.exp(-1.355 * (mb[:, None] / mlims[None, :]) ** 2)))


L0 = {k: L_klz(S[k]) for k in (NO, IO)}
L_osc = {"NuFIT 6.0 with SK-atm (dchi2 = 6.1)": math.exp(-6.1 / 2), "NuFIT 6.0 without SK-atm (dchi2 ~ 0)": 1.0}
rows = []
for cn, lc in L_cos.items():
    for on, lo in L_osc.items():
        odds = fs[NO] / fs[IO] / (lc * (L0[IO] / L0[NO]) * lo)
        rows.append(dict(cosmology=cn, oscillation=on, odds_NO_to_IO=odds, P_IO=1 / (1 + odds)))
        print(f"{cn:38s} | {on:38s}: odds NO:IO = {odds:8.1f}  (P_IO = {1 / (1 + odds):.3f})")
print(f"factors: leptogenesis {fs[NO] / fs[IO]:.2f} (IO favoured), KamLAND-Zen L_IO/L_NO = {L0[IO] / L0[NO]:.3f}, "
      f"cosmology LCDM {L_cos['DESI DR2 + CMB, LCDM (Sum < 0.0642)']:.3f}, w0wa {L_cos['DESI DR2 + CMB, w0wa (Sum < 0.163)']:.3f}")
mio = S[IO]
reach = {"LEGEND-1000 (9-21 meV)": (9, 21), "nEXO (4.7-20.3 meV)": (4.7, 20.3)}
cover = {k: dict(frac_above_pessimistic=float(np.mean(mio > hi)), frac_above_optimistic=float(np.mean(mio > lo))) for k, (lo, hi) in reach.items()}
for k, v in cover.items():
    print(f"A-IO m_bb above {k}: {v['frac_above_pessimistic']:.1%} (pessimistic NME) / {v['frac_above_optimistic']:.1%} (optimistic)")
klz_now = float(np.mean(mio > 28)); print(f"A-IO m_bb already above the most optimistic KamLAND-Zen limit (28 meV): {klz_now:.0%}")
res.update(L_cosmology=L_cos, L_KamLANDZen={"NO": L0[NO], "IO": L0[IO]}, L_oscillation=L_osc, rows=rows, future_coverage_IO=cover,
           frac_IO_above_28meV=klz_now, mbb_IO_percentiles=[float(x) for x in np.percentile(mio, [2.5, 16, 50, 84, 97.5])],
           mbb_NO_percentiles=[float(x) for x in np.percentile(S[NO], [2.5, 50, 97.5])],
           note="approximate likelihoods (half-Gaussian cosmology, Gaussian-rate 0nubb with zero best fit); lightest mass fixed to 0 in both orderings "
                "(A has two heavy N), so the Sum values are the minimal ones")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12902_lepto.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12902_lepto.json")
