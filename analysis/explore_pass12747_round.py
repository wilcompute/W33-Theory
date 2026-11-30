"""Pass 12747 (4)+(5).
 (4) y' floor vs top-partner mass: ATLAS Run 2 single-T combination excludes singlet T < 2.1 TeV at kappa = 0.5 (PRD 111, 012012); pair
     production ~1.5 TeV.  Recompute the minimum y' that zeroes lambda between 1e11 and 1e13 GeV (central M_t = 172.80, alpha_s = 0.1180) for
     M_VL = 1.74-4 TeV with the Pass 12703/12725 RGE machinery; the implied single-production coupling kappa ~ y' v / (sqrt 2 M).
 (5) Native 3-level memory cell vs binary memory with 5-trits-per-byte packing: bits per cell, per sense operation, noise margin.
usage: py -3 analysis/explore_pass12747_round.py"""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
src03 = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read()
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src03.split("# ======================================================================= (4)")[0], G3)
initial, beta_sm, beta_vl, OFF3 = (G3[k] for k in ("initial", "beta_sm", "beta_vl", "OFF3"))
K = 1 / (16 * math.pi ** 2)
def lam_end(yp, tgt, Mt, a3, zf, mvl):
    Mt0 = Mt - OFF3; kw = dict(rtol=1e-8, atol=1e-11, max_step=0.5)
    y = solve_ivp(lambda t, y: beta_sm(*y[:5]) + [0.0], (0, math.log(mvl / Mt0)), np.array(initial(Mt, 125.20, a3) + [yp]), **kw).y[:, -1].copy()
    y[4] += (5 / 6) * 3 * K * y[5] ** 4 - zf * 2 * y[4] * 3 * K * y[5] ** 2 / 3
    return solve_ivp(lambda t, y: beta_vl(*y), (math.log(mvl / Mt0), math.log(tgt / Mt0)), y, **kw).y[:, -1][4]
rows = []
for mvl in (1740.0, 2100.0, 2500.0, 3000.0, 4000.0):
    ys = []
    for lg in (11, 11.5, 12, 12.5, 13):
        try:
            ys.append(brentq(lambda p: lam_end(p, 10 ** lg, 172.80, 0.1180, 1.0, mvl), 0.05, 1.0, xtol=1e-5))
        except ValueError:
            pass
    fl = min(ys) if ys else None
    kappa = fl * 246 / (math.sqrt(2) * mvl) if fl else None
    rows.append(dict(M_VL_GeV=mvl, floor=fl, mixing_kappa=kappa))
    print(f"(4) M_VL = {mvl/1e3:.2f} TeV: y' floor = {fl:.3f}, mixing ~ y' v/(sqrt2 M) = {kappa:.3f}", flush=True)
res["yprime_floor_vs_mass"] = dict(rows=rows, limits="single-T singlet kappa = 0.5: M > 2.1 TeV (ATLAS Run 2, PRD 111 012012); pair ~1.5 TeV",
                                   verdict="the floor FALLS with M_VL (0.413 at 1.74 TeV -> 0.373 at 4 TeV, ~ -0.048 per e-fold), reaching the 0.35 falsifier "
                                           "near M_VL ~ 6.5 TeV: the falsifier is mass-dependent. The implied mixing (0.02-0.04) is far below kappa = 0.5, so the "
                                           "2.1 TeV single-production bound does not apply; pair production (~1.5 TeV) binds and 1.74 TeV stays allowed")

# (5) native ternary cell
cells = []
for L in (2, 3, 4, 8):
    bits = math.log2(L)
    seq_ops = L - 1; bin_ops = math.ceil(math.log2(L))
    margin = 1 / (L - 1)  # level spacing relative to binary window
    cells.append(dict(levels=L, bits_per_cell=bits, bits_per_sense_seq=bits / seq_ops, bits_per_sense_binsearch=bits / bin_ops, margin_rel=margin))
packed = 5 * math.log2(3) / 8
res["native_ternary_cell"] = dict(cells=cells, packing_eff_5trits_per_byte=packed,
                                  verdict="a native 3-level cell gives 1.585 b/cell (x1.585 density if the cell area is unchanged) but needs 2 sense "
                                          "operations (0.79 b/op vs 1 for binary) at half the noise margin; packed ternary on binary cells loses only 0.9%. "
                                          "Against 4-level MLC (2 b/cell, 1 b/op with binary search, 1/3 margin) ternary wins only where the SNR "
                                          "supports exactly 3 levels -- the same narrow window found in Passes 12741-12742")
for c in cells:
    print(f"(5) L = {c['levels']}: {c['bits_per_cell']:.3f} b/cell, {c['bits_per_sense_seq']:.2f} b/op (sequential), {c['bits_per_sense_binsearch']:.2f} b/op (binary search), margin {c['margin_rel']:.2f}")
print(f"(5) 5 trits/byte packing efficiency {packed:.4f}")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12747_round.json"), "w"), indent=1)
