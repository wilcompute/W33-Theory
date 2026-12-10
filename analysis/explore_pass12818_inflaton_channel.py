r"""Pass 12818 -- gravitational production of the hidden sector by the inflaton condensate, and what it says about inflation.

Physics.  A homogeneous oscillating inflaton is, as far as other fields are concerned, nothing but an oscillating FRW scale
factor.  FRW is conformally flat, so it produces only fields that break conformal symmetry:
  * massless gauge bosons via the trace anomaly: 1/g^2 depends on ln a, X(t) = -eps ln a, eps = b g^2/(8 pi^2);
    hidden SO(8) (b = 9) is produced, hidden SU(3) (b = 0) is not;
  * scalars with non-conformal coupling: effective mass^2 -(1-6 xi) R/6;
  * massless fermions: not at all.
Perturbative rates for V ~ m^2 phi^2/2 (H << m), omega = 2m:
  delta ln a = -(3H^2/8m^2) cos 2mt,  delta R = 9 H^2 cos 2mt
  real scalar   : d rho/dt = 2m * (1.5 (1-6 xi) H^2)^2 / (64 pi)
  gauge boson   : d rho/dt = (2m)^5 (eps 3H^2/8m^2)^2 / (128 pi)   (two polarisations included)
Both are checked against exact Bogoliubov mode integration on the full inflation + oscillation background.

Then: rho_h/rho_SM at reheating = (rho_h a^4) rho_rh^(1/3) / (rho_phi a^3)^(4/3) for the inflaton channel, plus the
Redi-Tesi-Tillmann thermal channel (pass 12816), against the glueball target 5.66e-17 (pass 12816, SO(8), m0 = 5.3 Lambda_8).
"""
import json, os, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MP_GEV = 2.435e18; AS = 2.10e-9; NSTAR = 55.0
gstar = 106.75; TARGET = 5.6576e-17           # pass 12816 calibrated_RTT "r"
cD = 560                                      # RTT c_D for SO(8) gluons + gluinos
b8, INV_A_STR, LOG10_MS = 9, 47.25, 17.43          # pass 12815 hidden SO(8) coupling at the string scale
EPS = None                                           # set per model: eps = b g^2(m_phi)/(8 pi^2)
def eps_at(mu_GeV):
    inv_a = INV_A_STR - b8 / (2 * np.pi) * np.log(10 ** LOG10_MS / mu_GeV)
    return b8 * 4 * np.pi / inv_a / (8 * np.pi ** 2), inv_a
N_SCAL_SO8 = 9 * 8 * 2                       # nine chiral 8s -> 144 real scalars
N_GLUON = 28


# ---------------------------------------------------------------- models  (M_P = 1, V = V0 v(phi))
def model(name, alpha=1.0):
    if name == "starobinsky":
        c = np.sqrt(2 / 3)
        v = lambda p: (1 - np.exp(-c * p)) ** 2
        dv = lambda p: 2 * c * np.exp(-c * p) * (1 - np.exp(-c * p))
    else:  # T-model alpha attractor
        c = 1 / np.sqrt(6 * alpha)
        v = lambda p: np.tanh(c * p) ** 2
        dv = lambda p: 2 * c * np.tanh(c * p) / np.cosh(c * p) ** 2
    return v, dv


def slow_roll(v, dv):
    epsV = lambda p: 0.5 * (dv(p) / v(p)) ** 2
    pe = brentq(lambda p: epsV(p) - 1, 1e-3, 30)
    Nof = lambda p: np.trapezoid(v(np.linspace(pe, p, 4001)) / dv(np.linspace(pe, p, 4001)), np.linspace(pe, p, 4001))
    ps = brentq(lambda p: Nof(p) - NSTAR, pe + 1e-6, 60)
    V0 = AS * 24 * np.pi ** 2 * epsV(ps) / v(ps)
    h = 1e-4
    ns = 1 - 6 * epsV(ps) + 2 * (v(ps + h) - 2 * v(ps) + v(ps - h)) / h ** 2 / v(ps)
    return dict(phi_end=pe, phi_star=ps, V0=V0, r=16 * epsV(ps), ns=ns)


def background(v, dv, p0, t1):
    # time unit 1/sqrt(V0)
    def rhs(t, y):
        p, pd, N = y
        H = np.sqrt((0.5 * pd ** 2 + v(p)) / 3)
        return [pd, -3 * H * pd - dv(p), H]
    pd0 = -dv(p0) / (3 * np.sqrt(v(p0) / 3))
    return solve_ivp(rhs, (0, t1), [p0, pd0, 0.0], method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True)


def run_mode(v, dv, bg, t0, t1, k, kind, xi=0.0):
    p, pd, N0 = bg.sol(t0)
    def rhs(t, y):
        p, pd, N, ur, ui, wr, wi = y
        H = np.sqrt((0.5 * pd ** 2 + v(p)) / 3); Hd = -0.5 * pd ** 2
        a = np.exp(N)
        if kind == "scalar":
            R = 6 * (Hd + 2 * H ** 2)
            meff = -(1 - 6 * xi) * R / 6
        else:
            s2 = 1 - EPS * (N - N0)
            s = np.sqrt(s2)
            sd = -EPS * H / (2 * s)
            sdd = -EPS * Hd / (2 * s) - EPS ** 2 * H ** 2 / (4 * s ** 3)
            meff = -(sdd + H * sd) / s
        W2 = k ** 2 / a ** 2 + meff
        return [pd, -3 * H * pd - dv(p), H, wr, wi, -H * wr - W2 * ur, -H * wi - W2 * ui]
    a0 = np.exp(N0)
    u0 = 1 / np.sqrt(2 * k)
    y0 = [p, pd, N0, u0, 0.0, 0.0, -k / a0 * u0]
    sol = solve_ivp(rhs, (t0, t1), y0, method="DOP853", rtol=1e-10, atol=1e-14)
    p, pd, N, ur, ui, wr, wi = sol.y[:, -1]
    a = np.exp(N)
    u = ur + 1j * ui; up = a * (wr + 1j * wi)             # du/dtau
    beta2 = (abs(up) ** 2 + k ** 2 * abs(u) ** 2) / (2 * k) - 0.5
    return beta2, a


def born(tt, NN, H, Hd, Mfun, ks, i0, i1, taper_efolds=1.0):
    """First-order (Born) Bogoliubov coefficient for u'' + (k^2 - M(tau)) u = 0 :
       beta_k = (i/2k) int dtau M e^{-2ik tau};  dtau = dt/a.  Smooth taper at both ends removes truncation artefacts."""
    t = tt[i0:i1]; a = np.exp(NN[i0:i1])
    tau = np.concatenate([[0], np.cumsum(0.5 * (1 / a[1:] + 1 / a[:-1]) * np.diff(t))])
    M = Mfun(slice(i0, i1))
    N = NN[i0:i1] - NN[i0]
    w = np.clip(N / taper_efolds, 0, 1) ** 2 * (3 - 2 * np.clip(N / taper_efolds, 0, 1))
    tl = (t[-1] - t) / (0.15 * (t[-1] - t[0]))
    w = w * np.clip(tl, 0, 1) ** 2 * (3 - 2 * np.clip(tl, 0, 1))
    f = M * w / a                                   # integrand in dt
    out = []
    for k in ks:
        I = np.trapezoid(f * np.exp(-2j * k * tau), t)
        out.append(abs(I) ** 2 / (4 * k ** 2))
    return np.array(out)


def analysis(name, alpha=1.0, nk=70, n_osc=30, xi_list=(0.0,)):
    v, dv = model(name, alpha)
    sr = slow_roll(v, dv)
    V0 = sr["V0"]
    m = np.sqrt((v(1e-3) + v(-1e-3) - 2 * v(0)) / 1e-6)          # inflaton mass in sqrt(V0) units (V''(0))
    global EPS
    EPS, inv_a_mphi = eps_at(m * np.sqrt(V0) * MP_GEV)
    # start 6 e-folds (slow roll) before end
    pe = sr["phi_end"]
    Nof = lambda p: np.trapezoid(v(np.linspace(pe, p, 2001)) / dv(np.linspace(pe, p, 2001)), np.linspace(pe, p, 2001))
    p0 = brentq(lambda p: Nof(p) - 6.0, pe + 1e-6, 60)
    T1 = 400.0 / m + 200
    bg = background(v, dv, p0, T1)
    tt = np.linspace(0, T1, 400001)
    P, PD, NN = bg.sol(tt)
    H = np.sqrt((0.5 * PD ** 2 + v(P)) / 3)
    accel = -0.5 * PD ** 2 + H ** 2                                # a''/a
    iend = np.argmax(accel < 0)
    t_end, a_end, H_end = tt[iend], np.exp(NN[iend]), H[iend]
    t_fin = t_end + n_osc * 2 * np.pi / m
    ifin = np.searchsorted(tt, t_fin)
    a_fin = np.exp(NN[ifin])
    rho_phi_a3 = (0.5 * PD[ifin] ** 2 + v(P[ifin])) * a_fin ** 3
    # analytic perturbative estimate (H << m), integrate over the background from t_end
    sel = slice(iend, ifin)
    a4 = np.exp(4 * NN[sel])
    rate_s = 2 * m * (1.5 * H[sel] ** 2) ** 2 / (64 * np.pi)        # per real scalar, xi = 0
    rate_v = (2 * m) ** 5 * (EPS * 3 * H[sel] ** 2 / (8 * m ** 2)) ** 2 / (128 * np.pi)
    an_s = np.trapezoid(rate_s * a4, tt[sel]); an_v = np.trapezoid(rate_v * a4, tt[sel])
    # exact modes; start each mode when k/(aH) = 60 (or at t=0)
    ks = a_end * m * np.logspace(np.log10(0.4), np.log10(40), nk)
    kah = np.exp(NN) * H
    res = {}
    for kind, xis in (("vector", (None,)), ("scalar", xi_list)):
        for xi in xis:
            b2 = []
            for k in ks:
                hit = np.nonzero(kah[:iend] >= k / 60.0)[0]      # aH grows during inflation
                t0 = tt[hit[0]] if len(hit) else tt[iend]
                b, af = run_mode(v, dv, bg, t0, t_fin, k, kind, 0.0 if xi is None else xi)
                b2.append(b)
            b2 = np.array(b2)
            pol = 2 if kind == "vector" else 1
            rho_a4 = pol * np.trapezoid(ks ** 3 * b2 / (2 * np.pi ** 2), ks)
            # normalise to the same final a (modes all end at t_fin): rho_h a^4 is comoving; a_fin common
            key = kind if xi is None else f"scalar_xi{xi:g}"
            if key == "scalar_xi0":
                res_b2s = b2
            res[key] = dict(rho_a4=float(rho_a4), beta2_max=float(b2.max()),
                            k_peak_over_aend_m=float(ks[np.argmax(ks ** 4 * b2)] / (a_end * m)))
    # Born (first order in eps) for the anomaly channel -- free of ODE noise; validate on xi=0 scalar at high k
    Hd = -0.5 * PD ** 2
    def M_vec(sl):
        a = np.exp(NN[sl]); h = H[sl]; hd = Hd[sl]
        # s = sqrt(1 - eps N): (s_dd + H s_d)/s to first order in eps = -(eps/2)(Hd + H^2)
        return a ** 2 * (-(EPS / 2) * (hd + h ** 2))
    def M_sc(sl):
        a = np.exp(NN[sl]); R = 6 * (Hd[sl] + 2 * H[sl] ** 2)
        return a ** 2 * R / 6
    kb = a_end * m * np.logspace(np.log10(0.3), np.log10(30), 240)
    b2v = born(tt, NN, H, Hd, M_vec, kb, 0, ifin)
    res["vector"]["born_rho_a4"] = float(2 * np.trapezoid(kb ** 3 * b2v / (2 * np.pi ** 2), kb))
    b2s = born(tt, NN, H, Hd, M_sc, kb, 0, ifin)
    hi = kb > 3 * a_end * m
    res["scalar_xi0"]["born_rho_a4_k_gt_3"] = float(np.trapezoid(kb[hi] ** 3 * b2s[hi] / (2 * np.pi ** 2), kb[hi]))
    hk = ks > 3 * a_end * m
    res["scalar_xi0"]["ode_rho_a4_k_gt_3"] = float(np.trapezoid(ks[hk] ** 3 * res_b2s[hk] / (2 * np.pi ** 2), ks[hk]))
    res["vector"]["rho_a4"] = res["vector"]["born_rho_a4"]
    res["vector"]["analytic_rho_a4"] = float(an_v)
    res["scalar_xi0"]["analytic_rho_a4"] = float(an_s)
    # physical scales
    sV0 = np.sqrt(V0)
    out = dict(model=name, alpha=alpha, r=sr["r"], ns=sr["ns"], V0=V0, eps_anomaly=EPS, inv_alpha_hidden_at_mphi=inv_a_mphi,
               m_GeV=m * sV0 * MP_GEV, H_end_GeV=H_end * sV0 * MP_GEV, H_end_over_m=H_end / m,
               rho_end_quarter_GeV=((0.5 * PD[iend] ** 2 + v(P[iend])) * V0) ** 0.25 * MP_GEV,
               modes=res)
    # ratio at reheating:  V0^(2/3) * rho_a4' * rho_rh^(1/3) / (rho_phi_a3')^(4/3)    (rho_rh in M_P^4)
    def ratio(rho_a4, Trh):
        rho_rh = np.pi ** 2 / 30 * gstar * (Trh / MP_GEV) ** 4
        return V0 ** (2 / 3) * rho_a4 * rho_rh ** (1 / 3) / rho_phi_a3 ** (4 / 3)
    thermal = lambda Trh: 0.0035 * cD / gstar * (Trh / MP_GEV) ** 3
    gl = res["vector"]["rho_a4"] * N_GLUON                    # rho_a4 already includes both polarisations
    sc = res["scalar_xi0"]["rho_a4"] * N_SCAL_SO8
    out["per_dof_ratio_scalar_over_gluon"] = res["scalar_xi0"]["rho_a4"] / (res["vector"]["rho_a4"] / 2)
    rows = {}
    for lab, inf in (("gluons_only", gl), ("gluons+scalars_xi0", gl + sc)):
        f = lambda lT: np.log(ratio(inf, 10 ** lT) + thermal(10 ** lT)) - np.log(TARGET)
        try:
            lT = brentq(f, 3, 17)
            rows[lab] = dict(T_rh_GeV=10 ** lT, inflaton_fraction=ratio(inf, 10 ** lT) / TARGET)
        except ValueError:
            rows[lab] = dict(T_rh_GeV=None, note="overproduces for any T_rh > 1e3 GeV",
                             ratio_at_1e9=ratio(inf, 1e9) / TARGET)
    # largest |1-6 xi| allowed for 144 hidden scalars, at the gluon-only T_rh
    Tg = rows["gluons_only"]["T_rh_GeV"]
    if Tg:
        room = TARGET - ratio(gl, Tg) - thermal(Tg)
        rows["xi_tolerance_at_gluon_Trh"] = dict(
            max_abs_1m6xi=float(np.sqrt(max(room, 0) + 0.1 * TARGET) / np.sqrt(ratio(sc, Tg))))
    out["solutions"] = rows
    out["T_rh_thermal_only_GeV"] = 3.5433e13
    out["instant_reheat_T_GeV"] = float(((0.5 * PD[iend] ** 2 + v(P[iend])) * V0 * 30 / (np.pi ** 2 * gstar)) ** 0.25 * MP_GEV)
    return out


if __name__ == "__main__":
    t0 = time.time()
    quick = "--quick" in sys.argv
    nk = 30 if quick else 60
    results = []
    for name, al in (("starobinsky", 1.0), ("tmodel", 0.1), ("tmodel", 1.0), ("tmodel", 10.0)):
        o = analysis(name, al, nk=nk, xi_list=(0.0, 1 / 6))
        results.append(o)
        print(json.dumps({k: o[k] for k in ("model", "alpha", "r", "ns", "m_GeV", "H_end_over_m", "per_dof_ratio_scalar_over_gluon")}),
              flush=True)
        for kk, vv in o["modes"].items():
            print("   ", kk, vv, flush=True)
        print("   solutions", o["solutions"], " T_inst", o["instant_reheat_T_GeV"], f"[{time.time()-t0:.0f}s]", flush=True)
    json.dump(dict(target=TARGET, results=results),
              open(os.path.join(ROOT, "data", "explore_pass12818_inflaton_channel.json"), "w"), indent=1, default=float)
