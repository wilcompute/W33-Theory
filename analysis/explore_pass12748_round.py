"""Pass 12748 (1), (3), (5).
 (1) Apparent dark-energy equation of state w_app(z) for the joint-fit best points (LCDM, w0wa, B' beta > 0) and coupled variants with
     beta < 0: rho_app = 3H^2 - rho_b - rho_c(today) a^-3 - rho_r.  Does any coupled model cross w = -1 the DESI way (phantom at z > ~0.5,
     quintessence today)?  NEC note: a minimally coupled canonical field cannot truly cross; only apparent crossing through an interaction.
 (3) Reach in the (M_VL, y') plane: floor curve vs HL-LHC / FCC-hh pair-production reach (literature-level) and single-production
     sensitivity to the mixing kappa ~ y' v/(sqrt 2 M); the ttH-coupling shift dkappa_t ~ -kappa^2/2.
 (5) Ternary Golay [11,6,5]_3 on 3-level cells vs binary codes on 2-level cells at equal cell noise and swing.
usage: PASS12745_DATA=<dir> py -3 analysis/explore_pass12748_round.py"""
import json, math, os
import numpy as np
from scipy.special import erfc, comb
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12747_joint.py"), encoding="utf-8").read().split("# reference and omega_c calibration")[0]
import sys
sys.argv = ["x", "LCDM", "1"]
G = {"__file__": os.path.join(HERE, "explore_pass12747_joint.py"), "__name__": "x"}
exec(src, G)
solve, zgrid, Ngrid, omnu, og, onu_r = G["solve"], G["zgrid"], G["Ngrid"], G["omnu"], G["og"], G["onu_r"]
res = {}

def wapp(wb, wc, v0, model, **kw):
    E, cum, rho_m, dm = solve(wb, wc, v0, model, **kw)
    a = np.exp(Ngrid); H2 = (E / 100) ** 2
    rb = (wb + omnu) / a ** 3; rc0 = (rho_m[0] / 3 - (wb + omnu))  # today's DM density (omega units)
    rr = (og + onu_r) / a ** 4
    rde = H2 - rb - rc0 / a ** 3 - rr
    sel = zgrid <= 2.5
    w = -1 - np.gradient(np.log(rde[sel]), Ngrid[sel]) / 3
    zs = zgrid[sel]
    out = {f"{z:.1f}": float(np.interp(z, zs, w)) for z in (0.0, 0.3, 0.5, 0.8, 1.0, 1.5, 2.0)}
    cross = bool(np.any(w[zs > 0.4] < -1) and w[0] > -1)
    return out, cross

J = {m: json.load(open(os.path.join(ROOT, "data", f"explore_pass12747_joint_{m}.json"))) for m in ("LCDM", "w0wa", "Bprime")}
cases = {"LCDM best": (J["LCDM"]["best"][:3], "B", {}),
         "w0wa best": (J["w0wa"]["best"][:3], "w0wa", dict(w0=J["w0wa"]["best"][3], wa=J["w0wa"]["best"][4])),
         "B' best (beta > 0)": (J["Bprime"]["best"][:3], "B", dict(f=J["Bprime"]["best"][3], beta=J["Bprime"]["best"][4], lam=J["Bprime"]["best"][5]))}
for f, b, l in ((0.8, -0.06, 0.7), (0.8, -0.12, 0.7), (1.0, -0.15, 1.0), (0.8, 0.10, 0.3), (1.0, 0.15, 0.0)):
    cases[f"coupled f={f}, beta={b}, lambda={l}"] = ([0.02240, 0.1195, 0.30], "B", dict(f=f, beta=b, lam=l))
wa_rows = {}
for name, (p, model, kw) in cases.items():
    try:
        w, cr = wapp(*p, model, **kw)
    except Exception as e:
        print(name, "fail", e); continue
    wa_rows[name] = dict(w_app=w, desi_like_crossing=cr)
    print(f"(1) {name:38s}: w_app " + ", ".join(f"z={k}: {v:+.3f}" for k, v in w.items()) + f"  crossing: {cr}", flush=True)
res["apparent_w"] = dict(rows=wa_rows, nec="canonical minimally coupled scalars obey w >= -1; crossing needs an interaction (apparent), a ghost, or modified gravity")

# (3) reach
fl = json.load(open(os.path.join(ROOT, "data", "explore_pass12747_round.json")))["yprime_floor_vs_mass"]["rows"]
reach = dict(HL_LHC_pair_excl_TeV=[1.9, 2.3], HL_LHC_single_TeV_at_kappa_0p1=[1.5, 2.0], FCC_hh_pair_excl_TeV=[8, 11], FCC_hh_single_TeV="15-20 (large couplings)")
rows = []
for r in fl:
    k = r["mixing_kappa"]
    rows.append(dict(M_TeV=r["M_VL_GeV"] / 1e3, floor=r["floor"], kappa=k, dkappa_t=-k * k / 2,
                     HL_LHC_pair="within reach" if r["M_VL_GeV"] / 1e3 <= 2.3 else "beyond",
                     FCC_pair="within reach" if r["M_VL_GeV"] / 1e3 <= 10 else "beyond"))
res["reach"] = dict(assumed=reach, rows=rows,
                    verdict="HL-LHC can discover/exclude the partner only up to ~2-2.3 TeV; FCC-hh covers the whole range up to ~10 TeV, i.e. past "
                            "the 6.5 TeV point where the floor meets 0.35. y' itself is hard to measure: kappa ~ 0.02-0.04 gives single-production "
                            "rates ~1e-3 of kappa = 0.5 benchmarks and a ttH shift ~1e-3 -- the testable statement is 'a top partner exists below "
                            "~6.5 TeV with y' above the floor', with y' inferred from the partner's width/single-production at FCC-hh")
for r in rows:
    print(f"(3) M {r['M_TeV']:.2f} TeV: floor {r['floor']:.3f}, kappa {r['kappa']:.3f}, d kappa_t {r['dkappa_t']:.1e}, HL-LHC {r['HL_LHC_pair']}, FCC-hh {r['FCC_pair']}")

# (5) codes
Q = lambda x: 0.5 * erfc(x / math.sqrt(2))
def pfail(n, t, p):
    return float(sum(comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(t + 1, n + 1)))
codes = [("binary Golay [23,12,7]", 2, 23, 12, 3), ("binary BCH [31,21,5]", 2, 31, 21, 2), ("binary BCH [15,7,5]", 2, 15, 7, 2),
         ("ternary Golay [11,6,5]_3", 3, 11, 6, 2), ("ternary Hamming [13,10,3]_3", 3, 13, 10, 1)]
tab = []
for pb_target in (1e-3, 1e-4, 1e-5):
    x = math.sqrt(2) * __import__("scipy.special", fromlist=["erfcinv"]).erfcinv(2 * pb_target)  # A/(2 sigma) for binary
    for name, q, n, k, t in codes:
        p = Q(x) if q == 2 else (4 / 3) * Q(x / 2)
        bits = k * math.log2(q)
        tab.append(dict(binary_cell_p=pb_target, code=name, cell_p=p, cells_per_bit=n / bits, fail_per_bit=pfail(n, t, p) / bits))
res["codes"] = dict(rows=tab, verdict="the ternary Golay code is perfect and dense (1.16 cells/bit vs 1.48-2.14 for binary t = 2 codes), but at equal swing "
                                      "and noise a 3-level cell's error rate is ~400x (p_b = 1e-4) higher, so per-bit failure is orders of magnitude "
                                      "worse; ternary codes only make sense on channels that are natively ternary at adequate SNR")
for r in tab:
    print(f"(5) p_b {r['binary_cell_p']:.0e} | {r['code']:28s}: cell p {r['cell_p']:.1e}, {r['cells_per_bit']:.2f} cells/bit, failure/bit {r['fail_per_bit']:.1e}")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12748_round.json"), "w"), indent=1, default=float)
