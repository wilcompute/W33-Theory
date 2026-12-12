"""Pass 12901 (Claude track), leptogenesis part (completion A, MFV tree splitting of Pass 12705).
 (2) Inverted ordering with m3 = 0 (two heavy N): success fraction, Majorana-phase posterior and m_bb (here alpha enters m_bb directly).
 (3) A at the current inputs (M_t = 172.80, mu0 = f_a = 2.48e10 GeV; pre-inflation PQ, H_I <~ 1e5 GeV, Passes 12725-12727):
     O(2) degeneracy imposed at f_a instead of M_GUT; required N Yukawa to sigma; reheating window M0/5 < T_RH < min(f_a, T_max(H_I)).
usage: py -3 analysis/toe_pass12901_lepto.py   (~2 min)"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
src03 = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read()
G3 = {"math": math, "np": np}
exec(src03.split("V, MSTAR, ETA_OBS")[1].split("def lepto")[0].join(["V, MSTAR, ETA_OBS", ""]), G3)
V, MSTAR, ETA_OBS, m2n, m3n, pmns, kappa, t12, t13 = (G3[k] for k in ("V", "MSTAR", "ETA_OBS", "m2", "m3", "pmns", "kappa", "t12", "t13"))
K = 1 / (16 * math.pi ** 2)
fn = "def lepto_mfv" + open(os.path.join(HERE, "toe_pass12705_round.py"), encoding="utf-8").read().split("def lepto_mfv")[1].split("M0, YT = ")[0]
old_R = "Rm_ = np.array([[0, 0], [np.cos(z), -xi * np.sin(z)], [np.sin(z), xi * np.cos(z)]])"
old_m = "np.diag([0, math.sqrt(m2n), math.sqrt(m3n)])"
assert old_R in fn and old_m in fn and "return 0.96e-2 * abs(" in fn
exec(fn.replace(old_R, "Rm_ = RMAT(z, xi)").replace(old_m, "np.diag(SQM)").replace("return 0.96e-2 * abs(", "return 0.96e-2 * ("), globals())

# orderings (masses in GeV; Delta m21^2 = m2n^2 and |Delta m3l^2| = m3n^2 as in Pass 12703)
dm21, dm3 = m2n ** 2, m3n ** 2
ORD = {"NO (m1 = 0)": dict(m=[0.0, m2n, m3n], R=lambda z, xi: np.array([[0, 0], [np.cos(z), -xi * np.sin(z)], [np.sin(z), xi * np.cos(z)]])),
       "IO (m3 = 0)": dict(m=[math.sqrt(dm3 - dm21), math.sqrt(dm3), 0.0], R=lambda z, xi: np.array([[np.cos(z), -xi * np.sin(z)], [np.sin(z), xi * np.cos(z)], [0, 0]]))}
s12, c12, s13, c13 = math.sin(t12), math.cos(t12), math.sin(t13), math.cos(t13)


def mbb(m, de, al):                                                       # meV; U = pmns(delta, alpha): U_e = (c12 c13, s12 c13 e^{i al/2}, s13 e^{-i de})
    return np.abs(m[0] * (c12 * c13) ** 2 + m[1] * (s12 * c13) ** 2 * np.exp(1j * al) + m[2] * s13 ** 2 * np.exp(-2j * de)) * 1e12


M0, YT, FA, MGUT = 1.24e7, 0.0095, 2.48e10, 2e16
scan = {}
for oname, o in ORD.items():
    SQM = [math.sqrt(x) for x in o["m"]]; RMAT = o["R"]
    for lname, Lam in (("Lambda = M_GUT", MGUT), ("Lambda = f_a", FA)):
        rng = np.random.default_rng(12901); R_ = []
        for _ in range(30000):
            z = complex(rng.uniform(0, math.pi), rng.uniform(-1.5, 1.5)); de, al = rng.uniform(0, 2 * math.pi, 2); xi = rng.choice([-1, 1])
            c1 = rng.uniform(-3, 3); c2 = rng.choice([-1, 1]) * 10 ** rng.uniform(-0.5, 0.5)
            R_.append((lepto_mfv(M0, Lam, z, de, al, xi, YT, c1, c2)[0], de, al, z.imag))
        R_ = np.array(R_); ok = np.abs(R_[:, 0]) >= ETA_OBS; mb = mbb(o["m"], R_[:, 1], R_[:, 2]); n = int(ok.sum())
        r = dict(frac_ge_obs=float(ok.mean()), n_ok=n, eta_max=float(np.abs(R_[:, 0]).max()),
                 P_cos_alpha_pos=float(np.mean(np.cos(R_[ok, 2]) > 0)) if n else None, P_cos_delta_pos=float(np.mean(np.cos(R_[ok, 1]) > 0)) if n else None,
                 sigma=math.sqrt(0.25 / n) if n else None,
                 mbb_prior_meV=[float(x) for x in np.percentile(mb, [2.5, 50, 97.5])],
                 mbb_ok_meV=[float(x) for x in np.percentile(mb[ok], [2.5, 50, 97.5])] if n else None,
                 frac_mbb_gt_20meV_ok=float(np.mean(mb[ok] > 20)) if n else None, sum_mnu_meV=sum(o["m"]) * 1e12)
        scan[f"{oname}|{lname}"] = r
        print(f"(2/3) {oname} {lname:15s}: success {r['frac_ge_obs']:.3f} (n={n}), eta max {r['eta_max']:.1e}, P(cos a>0) {r['P_cos_alpha_pos']}, "
              f"P(cos d>0) {r['P_cos_delta_pos']}, m_bb prior {np.round(r['mbb_prior_meV'], 1).tolist()} -> ok {None if not n else np.round(r['mbb_ok_meV'], 1).tolist()} meV; sum {r['sum_mnu_meV']:.1f} meV")
res["orderings"] = scan
no, io = scan["NO (m1 = 0)|Lambda = M_GUT"], scan["IO (m3 = 0)|Lambda = M_GUT"]
assert abs(no["frac_ge_obs"] - 0.086) < 0.02                                            # reproduces Pass 12706 (8.6%)
assert 18 < io["mbb_prior_meV"][0] < 20 and 47 < io["mbb_prior_meV"][2] < 50

# reheating / Yukawa consistency of A with pre-inflation PQ breaking (Passes 12726-12727)
MPL_RED, GSTAR = 2.435e18, 106.75
HI_MAX = 1.4e5                                                                           # Pass 12726/12727 isocurvature bound at theta_i ~ 0.992 pi
T_max = (90 / (math.pi ** 2 * GSTAR)) ** 0.25 * math.sqrt(HI_MAX * MPL_RED)              # instantaneous reheating
res["A_cosmology"] = dict(y_N=math.sqrt(2) * M0 / FA, T_RH_min=M0 / 5, T_RH_max=min(FA, T_max), T_max_from_HI=T_max, H_I_max=HI_MAX,
                          note="Thermal resonant leptogenesis needs T_RH >~ M0/5 (N produced thermally; strong washout erases initial conditions); "
                               "pre-inflation PQ needs T_RH < f_a (no restoration). Instantaneous reheating at H_I = 1.4e5 GeV gives T_max ~ 3e11, so the "
                               "window is 2.5e6 < T_RH < 2.5e10 GeV: compatible. y_N = sqrt2 M0/f_a.")
print(f"(3) A cosmology: y_N = {res['A_cosmology']['y_N']:.1e}; T_RH window {M0 / 5:.1e} - {min(FA, T_max):.1e} GeV (T_max(H_I) = {T_max:.1e})")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12901_lepto.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12901_lepto.json")
