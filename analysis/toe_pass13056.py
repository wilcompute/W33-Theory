"""Pass 13056 (analytic and fit-based parts).
(1) Nucleophobic axion near 53 meV.  Nucleophobia (C_p = C_n = 0) needs quark couplings c_u = 2/3, c_d = 1/3 (Di Luzio et al.), realised
    if the PQ field gives the first-family partner masses with charges X_u = 2 X_d.  Family-dependent charges induce a flavour-violating
    coupling c_sd = c_d |(U)_{12} (U)_{11}*| with U the down-sector rotation (left or right).  NA62 (reinterpretation, CERN 2956235):
    F_sd = 2 f_a / |c_sd| > 1.6e12 GeV.  Compute the down rotations from the fitted mass matrices (tree level) and the resulting F_sd at
    f_a = 1.08e8 GeV.
(2) Kinetic misalignment with the O(1) factor C (rho_a/s = C m_a Y, C ~ 1-2): the dark-matter-saturating axion mass range.
(3) Contact term for the heaviest up partner (Pass 13055): the G162-invariant family bilinear is proportional to the identity (Schur), so
    it adds c/Lambda to all three inverse partner masses: relative shifts of the lighter two.
(4) Localisation by bulk masses: zero-mode overlaps f_q = sqrt(2 q a/(e^{2 q a} - 1)) (a = M L, flat for q = 0) for integer charges;
    step ratio kappa for charge sets (0,1,2), (1,2,3), (1,2,4), (2,3,4) when the steps are near 6.2."""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
sys.path.insert(0, os.path.join(ROOT, "research", "flavour_check")); cwd = os.getcwd(); os.chdir(os.path.join(ROOT, "research", "flavour_check"))
import independent as I
I.FAST = True
best = json.load(open("independent_fit.json"))[0][1]; p = np.array(best["p"]); xu = best["xu"]; sp = best["sp"]
os.chdir(cwd)
M = np.exp(p[:3]); S = np.diag(M / M[0]); a = I.sh(np.array(p[4:7]))
MD = math.exp(p[7]) * M[0] * (S + I.sh(p[3]) * np.eye(3) + 1j * I.cross(a)); xd = math.exp(p[9])
Cd = I.VP * xd * xd * np.linalg.inv(MD)
U, sv, Vh = np.linalg.svd(Cd); o = np.argsort(sv); U, Vr = U[:, o], Vh.conj().T[:, o]   # columns: d, s, b
def csd(R): return abs(R[0, 1] * np.conj(R[0, 0]))    # PQ charge on clock index 0 (the first-family partner), coupling between d and s
fa = 1.08e8; cd = 1 / 3
res = {}
for name, R in (("left", U), ("right", Vr)):
    for idx in range(3):
        P = np.zeros(3); P[idx] = 1
        cmat = R.conj().T @ np.diag(P) @ R
        c_sd = cd * abs(cmat[0, 1]); F = 2 * fa / c_sd if c_sd > 0 else float("inf")
        res[f"{name}, PQ on partner {idx}"] = dict(c_sd=float(c_sd), F_sd=float(F), allowed=bool(F > 1.6e12))
O["nucleophobic"] = res
for k, v in res.items(): print(f"(1) {k}: |c_sd| = {v['c_sd']:.2e}, F_sd = {v['F_sd']:.2e} GeV -> {'allowed' if v['allowed'] else 'EXCLUDED'} (needs > 1.6e12)")
# (2) KM factor
T, th, gstar = 3e5, 900.0, 106.75; s = 2 * math.pi ** 2 / 45 * gstar * T ** 3; DM = 4.4e-10
km = {}
for C in (1.0, 1.5, 2.0):
    f_max = DM * s / (C * 5.7e-12 * 1e9 * th); km[str(C)] = dict(f=f_max, ma_meV=5.7 * 1e9 / f_max)
O["km"] = km; print("(2) dark-matter-saturating QCD axion:", {k: (f"{v['f']:.2e}", f"{v['ma_meV']:.0f} meV") for k, v in km.items()})
# (3) contact term
S_fit = M; shifts = [S_fit[i] / S_fit[0] for i in (1, 2)]
O["contact_shifts"] = shifts; print(f"(3) identity contact term with 1/Lambda = 1/S0: relative shift of S1, S2 inverse masses = {shifts[0]:.1e}, {shifts[1]:.1e}")
# (4) bulk-mass localisation
def f(q, a): return 1.0 if q == 0 else math.sqrt(2 * q * a / math.expm1(2 * q * a))
loc = {}
for qs in ((0, 1, 2), (1, 2, 3), (1, 2, 4), (2, 3, 4), (0, 2, 4)):
    from scipy.optimize import brentq
    g = lambda a: math.log(f(qs[0], a) / f(qs[1], a)) - 6.27
    try: a0 = brentq(g, 0.01, 100)
    except ValueError: loc[str(qs)] = None; continue
    s1 = math.log(f(qs[0], a0) / f(qs[1], a0)); s2 = math.log(f(qs[1], a0) / f(qs[2], a0))
    loc[str(qs)] = dict(a=a0, steps=[s1, s2], kappa=s2 / s1)
O["localisation"] = loc
for k, v in loc.items(): print(f"(4) charges {k}: " + ("no solution" if v is None else f"a = {v['a']:.2f}, steps {v['steps'][0]:.2f}, {v['steps'][1]:.2f}, kappa {v['kappa']:.3f}"))
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13056.json"), "w"), indent=1, default=float)
