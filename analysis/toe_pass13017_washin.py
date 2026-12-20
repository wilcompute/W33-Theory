"""Pass 13017, part 3.  Wash-in leptogenesis (Domcke, Kamada, Mukaida, Schmitz, Yamada 2011.09347) with the nu_R of the neutrino fits.  The nu_R only need fast inverse decays (K >> 1) while the electron Yukawa is still slow (T > ~1e5 GeV).
 They turn a primordial right-handed-electron charge with B - L = 0 into B - L.  No CP violation in the lepton sector, so delta = 180 survives.
 Chemical equilibrium at T between 1e5 and 1e6 GeV: all Yukawas but the electron one, both sphalerons, Y = 0, l_a + H = 0 for the flavours coupled to nu_R."""
import json, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def coefficient():
    # mu: q, u, d (flavour universal), l1..3, e1..3, H ; charges q_i = g mu (fermion g, scalar 2 g)
    n = ["q", "u", "d", "l1", "l2", "l3", "e1", "e2", "e3", "H"]; I = {k: i for i, k in enumerate(n)}; A = []; b = []
    def eq(r=0., **k): v = np.zeros(10); [v.__setitem__(I[a], c) for a, c in k.items()]; A.append(v); b.append(r)
    eq(q=1, H=1, u=-1); eq(q=1, H=-1, d=-1); eq(l2=1, H=-1, e2=-1); eq(l3=1, H=-1, e3=-1); eq(q=9, l1=1, l2=1, l3=1); eq(l1=1, H=1); eq(l2=1, H=1); eq(l3=1, H=1)
    eq(q=3 * 6 / 6, u=3 * 3 * 2 / 3, d=-3 * 3 / 3, l1=-1, l2=-1, l3=-1, e1=-1, e2=-1, e3=-1, H=2)       # hypercharge (H: 2 x 2 x 1/2)
    eq(r=1., e1=1); x, res, rk, _ = np.linalg.lstsq(np.array(A), np.array(b), rcond=None); assert rk == 10 and np.allclose(np.array(A) @ x, b)
    B = 3 * (6 * x[0] + 3 * x[1] + 3 * x[2]) / 3; Lp = sum(2 * x[I[f"l{i}"]] + x[I[f"e{i}"]] for i in (1, 2, 3)); return float(B - Lp)
if __name__ == "__main__":
    c = coefficient(); need = 8.7e-11 / (28 / 79) / abs(c); d = json.load(open(os.path.join(ROOT, "data", "toe_pass13016_cp.json"))); O = dict(BL_per_e=c, needed_e_charge_over_s=need, solutions={}); print("B-L per unit of primordial e_R charge: %.3f ; needed e_R charge / entropy: %.1e" % (c, need))
    for k, L in d.items():
        o = min(L, key=lambda z: abs(z["eta"])); M, mt = o["MR"], [x / 1.08e-3 for x in o["mtilde"]]; ok = M[0] > 1e5 and min(mt) > 5; O["solutions"][k] = dict(MR=M, K=mt, vprime=o["vprime"], works=ok); print(k, "v' %.1e" % o["vprime"], "nu_R masses", ["%.1e" % x for x in M], "K", [round(x) for x in mt], "conditions met" if ok else "fails")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13017_washin.json"), "w"), indent=1)
def survive():
    """above v' the operator l^c l^c H_R H_R M_R/v'^2 violates the e_R charge: temperature where its electron-flavour rate T^3 sum |M_ea|^2/(v'^4 pi^3) equals H = 17 T^2/M_Pl"""
    from toe_pass13016_cp import parts, leptonside, forms, pm
    import math
    C = json.load(open(os.path.join(ROOT, "data", "toe_pass13015_checks.json")))["sol"]; from toe_pass13005_common import Y; R = {}
    for z in C:
        Ls = leptonside(int(z["branch"][0])); Q = forms(Ls)[z["branch"][2:]]; Q = Q / np.abs(Q).max(); M, Yn, MR = parts(z["p"], Ls, Q, 0.); w = pm(M)[3]; m3 = math.sqrt(2.513e-3 / (1 - (w[0] / w[2])**2)) * 1.25e-9; kap = m3 / (174.**2 * w[2]); vp = Y["u"] / (3. * kap); U = Ls["U"]; e = (np.diag([1, 1, Ls["eps"]]) @ U.T @ (kap * vp**2 * MR) @ U @ np.diag([1, 1, Ls["eps"]]))[0]; G = float((abs(e)**2).sum() / vp**4 / math.pi**3); T = 17 / 1.22e19 / G; R[z["branch"]] = dict(vprime=vp, T_e=T, below=T < vp); print(z["branch"], "v' %.1e: electron charge is erased above T = %.1e GeV" % (vp, T), "-> source must act below that" if T < vp * 10 else "-> safe up to there")
    O = json.load(open(os.path.join(ROOT, "data", "toe_pass13017_washin.json"))); O["survive"] = R; json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13017_washin.json"), "w"), indent=1, default=float)
if __name__ == "__main__": survive()
def window():
    """W_R exchange e^c <-> nu^c (whose charge is lost through its Majorana mass) is fast above T_WR = (17 v'^4 / M_Pl)^(1/3).  A primordial electron charge survives only if made between ~1e5 GeV and T_WR."""
    O = json.load(open(os.path.join(ROOT, "data", "toe_pass13017_washin.json")))
    for k, z in O["survive"].items(): z["T_WR"] = (17 * z["vprime"]**4 / 1.22e19)**(1 / 3); print(k, "v' %.1e: source window 1e5 to %.1e GeV" % (z["vprime"], z["T_WR"]))
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13017_washin.json"), "w"), indent=1, default=float)
if __name__ == "__main__": window()
