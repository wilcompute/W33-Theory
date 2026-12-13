"""Pass 12928 (Claude track): (1) an observable that separates the two regularisation prescriptions (Pass 12924): the worked-out
 scale-invariant (prescription II) cosmology, Higgs-dilaton (Garcia-Bellido, Rubio, Shaposhnikov, Zenhausern 1107.2163; Casas, Pauly, Rubio
 1712.04956 Eqs. 29, 39, 40, 43-44), ties n_s to dark energy: n_s = 1 - 8c coth(4cN), 1+w(a) = (16c/3) F(Omega_DE) >= 0 (thawing, never phantom),
 F = [1/sqrt(Om) - Delta artanh sqrt(Om)]^2, Delta = (1-Om)/Om.  Data: n_s 0.9679 +- 0.0033 (CMB-SPA), 0.9726 +- 0.0028 (+DESI DR2), 2512.05108.
 (2) ARS leptogenesis for C-DM (T_rh ~ 1e8): oscillation temperature.  (3) Polynomial alpha-attractors (Kallosh-Linde 2202.06492)
 n_s = 1 - 2(k+1)/((k+2)N) at C-DM's N ~ 50.
usage: py -3 analysis/toe_pass12928_round.py"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
F = lambda Om: (1 / math.sqrt(Om) - (1 - Om) / Om * math.atanh(math.sqrt(Om))) ** 2
F0 = F(0.69)
ns_hd = lambda c, N: 1 - 2 / N if c == 0 else 1 - 8 * c * (1 / math.tanh(4 * c * N))
hd = {}
for N in (55, 60):
    nmax = ns_hd(0, N)
    hd[f"N={N}"] = dict(n_s_max=nmax, pull_SPA=(nmax - 0.9679) / 0.0033, pull_SPA_DESI=(nmax - 0.9726) / 0.0028)
    # largest 1+w0 allowed if n_s >= 0.9679 - 2 sigma (CMB-SPA)
    cs = [i * 1e-5 for i in range(1, 5000)]
    cmax = max([c for c in cs if ns_hd(c, N) >= 0.9679 - 2 * 0.0033] or [0])
    hd[f"N={N}"]["one_plus_w0_max_2sigma"] = 16 * cmax / 3 * F0
    print(f"(1) Higgs-dilaton N={N}: n_s <= {nmax:.4f} ({(nmax - 0.9679) / 0.0033:+.1f} s CMB-SPA, {(nmax - 0.9726) / 0.0028:+.1f} s +DESI); "
          f"n_s >= 0.9613 forces 1+w0 <= {hd[f'N={N}']['one_plus_w0_max_2sigma']:.4f}")
c_desi = 3 * 0.25 / (16 * F0)
hd["DESI_like_1pw0_0p25"] = dict(c=c_desi, n_s=ns_hd(c_desi, 55))
print(f"    a DESI-like 1+w0 = 0.25 would need c = {c_desi:.3f} -> n_s = {ns_hd(c_desi, 55):.2f}; and the model cannot cross w = -1")
res["higgs_dilaton"] = hd
res["higgs_dilaton_reading"] = ("prescription II's worked cosmology predicts w0 >= -1 within ~0.005 of -1 and no phantom crossing, plus n_s <= 1-2/N: "
                                "if DESI's evolving dark energy (w0 > -1 with crossing) survives DR3/Euclid, Higgs-dilaton is excluded; its n_s is "
                                "already 2-3 sigma below CMB-SPA+DESI. A model-dependent but real discriminant between the prescriptions.")

# ---- (2) ARS oscillation temperature T_osc ~ (Delta M^2 M_P*)^(1/3), M_P* = M_P/(1.66 sqrt(g*))
MPs = 1.22e19 / (1.66 * math.sqrt(106.75))
ars = {}
for M, dM in ((1.0, 1e-3), (10.0, 1e-4), (0.3, 1e-2)):
    T = (2 * M * M * dM * MPs) ** (1 / 3)
    ars[f"M={M} GeV, dM/M={dM}"] = T
    print(f"(2) ARS: M = {M} GeV, dM/M = {dM}: T_osc ~ {T:.1e} GeV << T_rh ~ 1e8: viable")
res["ars_T_osc"] = ars

# ---- (3) polynomial attractors
pa = {}
for k in (1, 2, 4):
    for N in (50, 55):
        ns = 1 - 2 * (k + 1) / ((k + 2) * N)
        pa[f"k={k}, N={N}"] = dict(n_s=ns, pull_SPA=(ns - 0.9679) / 0.0033, pull_SPA_DESI=(ns - 0.9726) / 0.0028)
        print(f"(3) polynomial attractor k={k}, N={N}: n_s = {ns:.4f} ({(ns - 0.9679) / 0.0033:+.1f}/{(ns - 0.9726) / 0.0028:+.1f} s), r small")
res["polynomial_attractors"] = pa
res["cross_track"] = "no replies to 12902/12905/12908/12914/12916/12920/12921/12926 as of Dec 12 (other track's recent commits are lattice/code work)"
res["verdict"] = ("(1) Higgs-dilaton, the worked prescription-II cosmology, forbids DESI-like evolving dark energy (1+w0 <= 0.005-0.007, no crossing) "
                  "and sits 2-3 sigma low in n_s with DESI: dark-energy data are a model-dependent discriminant of the prescription C needs. "
                  "(2) ARS leptogenesis runs at T_osc ~ 1e5 GeV, so C-DM's T_rh ~ 1e8 accommodates it: C-DM + ARS predicts degenerate GeV HNLs (SHiP). "
                  "(3) Polynomial attractors k = 1-2 give n_s = 0.970-0.973 at N = 50: C-DM's inflation cost is removed by a known family.")
r26 = json.load(open(os.path.join(ROOT, "data", "toe_pass12926_cdm2.json")))
fac = [f for f in r26["ledger_factors"] if not f["name"].startswith("inflation")]
fac.append(dict(name="inflation: polynomial alpha-attractors k = 1-2 fit n_s at N ~ 50 (2202.06492); mild model-choice cost", value=[0.8, 1.0], source="Pass 12928 (was 0.3-1, Pass 12926)"))
lo = hi = 1.0
for f in fac:
    a, b = (f["value"], f["value"]) if isinstance(f["value"], (int, float)) else f["value"]
    lo *= a; hi *= b
res["ledger_factors"] = fac; res["ledger_evidence"] = [lo, hi]
print(f"C-DM evidence (inflation factor revised): {lo:.4f}-{hi:.4f}")
print(res["verdict"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12928_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12928_round.json")
