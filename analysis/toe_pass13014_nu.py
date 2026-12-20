"""Pass 13014, part 1.  Complete 45s also contain T_L, T_R, S: they give neutrino masses from the same family matrix as the up quarks.  Exact tree-level ratio
   R = m_nu / (y_u v^2/v')   per family, including nu_R (seesaw of the 2x2 block), for singlet mass m and 54 contribution b (45 vacuum B-L has no diagonal effect per family).
 Second family: m_nu2 = R y_c v^2/v' must not exceed sqrt(Dm31^2) = 0.050 eV (c_Delta of the second family = 1 unless the muon mass is 'direct')."""
from toe_pass13013_so10 import *
def masses(b, m=1.):
    d = np.array([1.] * 6 + [-1.5] * 4); return np.array([m + b * (d[i] + d[j]) / 2 for i, j in AB])
_Y = {f: y45(f) for f in H}
def el(a, f, b_, g, M): return (_Y[f][a] / M) @ _Y[g][b_]   # psi_a phi_f* psi_b phi_g*
def ratio(b):
    M = masses(b); HL = [h for h in H if lab[h] == "lL"]; HR = [h for h in H if lab[h] == "lR"]; best = []
    qL = [a for a in range(16) if lab[a] == "qL"]; qR = [a for a in range(16) if lab[a] == "qR"]; lL = [a for a in range(16) if lab[a] == "lL"]; lR = [a for a in range(16) if lab[a] == "lR"]
    f = HL[0]; g = None; out = {}
    # phi_f* is a fixed H_L component, phi_g* an H_R component; neutrino = lepton component with a Majorana term
    n = [a for a in lL if abs(el(a, f, a, f, M)) > 1e-12]; n = n[0]; g = HR[0]; N = [a for a in lR if abs(el(a, g, a, g, M)) > 1e-12][0]
    A = el(n, f, n, f, M); B = el(N, g, N, g, M); D = el(n, f, N, g, M) + 0 * 1j; D2 = el(n, g, N, f, M)
    yu = max(abs(el(a, f, c, g, M) + el(a, g, c, f, M)) for a in qL for c in qR)
    # mass terms: 1/2 [2A v^2 nn + 2B v'^2 NN + 2(D + D2) v v' nN] with the operator psi psi phi phi / (2M) counted once
    return float(abs(A - (D + D2)**2 / B) / yu), float(abs(A) / yu), float(abs(D + D2) / yu), float(yu)
if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.join(ROOT, "analysis")); from toe_pass13005_common import Y
    O = {}; r = ratio(0.); O["R0"] = r; print("degenerate 45: R =", r[0], "(without nu_R mixing", r[1], ", Dirac part", r[2], ")")
    yc = lambda v: Y["c"] * (v / 9e10)**(math.log(1.71 / 1.98) / math.log(1000)); yuu = lambda v: Y["u"] * (v / 9e10)**(math.log(3.37 / 3.90) / math.log(1000))
    for v in (9e10, 3e11, 1e12, 4e12, 1e13): s_ = 174.**2 / v * 1e9; O[f"{v:.0e}"] = [r[0] * yuu(v) * s_, r[0] * yc(v) * s_]; print(f"v' {v:.0e}: m_nu1 {r[0] * yuu(v) * s_ * 1e3:.2f} meV, m_nu2 {r[0] * yc(v) * s_ * 1e3:.0f} meV (limit 50)")
    z = np.linspace(-6.0007, 6.0011, 4801)
    def rs(b):
        try: return ratio(b)[0]
        except IndexError: return 9.
    R = np.array([rs(b) for b in z]); need = .050 / (yc(9e10) * 174.**2 / 9e10 * 1e9); ok = R < need; O["need"] = need; O["fraction"] = float(ok.mean()); O["fraction_unit"] = float(ok[abs(z) < 1].mean()); seg = []; i = 0
    while i < len(z):
        if ok[i]:
            j = i
            while j + 1 < len(z) and ok[j + 1]: j += 1
            seg.append((float(z[i]), float(z[j]))); i = j
        i += 1
    O["windows"] = seg; print("at v' = 9e10 need R <", round(need, 4), "; allowed 54/singlet ratios b/m:", [(round(a, 3), round(c, 3)) for a, c in seg], "share of |b/m| < 6: %.3f, < 1: %.3f" % (ok.mean(), ok[abs(z) < 1].mean()))
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13014_nu.json"), "w"), indent=1)
