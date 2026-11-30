"""Pass 12737 (Claude track): the single rule "total flux = Koide ratio" (3 delta = Q), round four.
 (1) The 1e-5 residual: (B^2 = 2, delta = 2/9) predicts m_e/m_mu low by 9.8e-6.  Compare with a catalogue of natural small corrections
     (alpha/pi x ratios, (alpha/pi)^2, logs, weak, hadronic) and count how many land within +-20% (the trial-factor trap).
 (2) No-go: every gauge-invariant function of the circulant H depends on the flux only through cos(Phi) (Phi = 3 delta), so its extrema in Phi
     sit at 0 or pi.  "Phi = Q" needs an explicit flux term: S = Phi^2/2 - Q Phi (Q as a background charge) or a tuned Chern-Simons level.
     Verified numerically by scanning tr H^k, det H and log det over Phi.
 (3) Active neutrinos under the single rule: unknowns A, Q (delta = Q/3, B^2 = 6Q - 2); fit dm21/dm31 (JUNO 2025, NuFIT 6.1) for every
     ordering / sign assignment -> zero-parameter masses, sum, m_beta, m_bb.
 (4) Predict m_mu from m_e and m_tau under the rule (weak today; sharp at 10 keV in m_tau).
 (5) Note draft written separately (analysis/NOTE_DRAFT_lepton_triangle.md).
usage: py -3 analysis/explore_pass12737_round.py"""
import json, math, os, cmath

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
me, mmu, mtau, smt = 0.51099895, 105.6583755, 1776.93, 0.09
alpha = 1 / 137.036; GF = 1.1663787e-5


def lam(A, B, d):
    return [A * (1 + B * math.cos(d + 2 * math.pi * n / 3)) for n in range(3)]


def tri(A, B, d):
    l = lam(A, B, d); return l[1] ** 2, l[2] ** 2, l[0] ** 2  # e, mu, tau


# (1) residual catalogue
e0, m0, t0 = tri(1, math.sqrt(2), 2 / 9)
need = (e0 / m0) / (me / mmu) - 1  # relative miss of the predicted ratio
a = alpha / math.pi
cands = {"(alpha/pi) m_e/m_mu": a * me / mmu, "(alpha/pi)^2": a * a, "(alpha/pi)^2 ln(m_mu/m_e)": a * a * math.log(mmu / me),
         "alpha^2": alpha ** 2, "(alpha/pi)^2 pi^2/6": a * a * math.pi ** 2 / 6, "(alpha/pi) (m_e/m_mu) ln(m_mu/m_e)": a * me / mmu * math.log(mmu / me),
         "(alpha/pi)^3 ln^2": a ** 3 * math.log(mmu / me) ** 2, "G_F m_mu^2/(8 pi^2 sqrt2)": GF * (mmu / 1e3) ** 2 / (8 * math.pi ** 2 * math.sqrt(2)),
         "(alpha/pi)^2 (m_mu/m_rho)^2": a * a * (mmu / 775.3) ** 2, "(alpha/pi) (m_e/m_mu)^(1/2)": a * math.sqrt(me / mmu),
         "alpha/(4 pi) (m_e/m_mu)": alpha / (4 * math.pi) * me / mmu, "(alpha/pi)^2 / 2": a * a / 2}
ratios = {k: v / abs(need) for k, v in cands.items()}
within = [k for k, r in ratios.items() if 0.8 <= r <= 1.2]
res["residual"] = dict(relative_miss=need, candidates=cands, ratio_to_need=ratios, within_20pct=within,
                       verdict="several natural forms land within a factor ~2 and some within 20%: the residual cannot be identified from its size alone")
print(f"(1) (B^2=2, delta=2/9) ratio m_e/m_mu miss = {need:+.2e}; candidates/need: " + ", ".join(f"{k}: {r:.2f}" for k, r in ratios.items()))
print(f"    within 20%: {within}")

# (2) no-go scan
def H(a_, t, phi):
    w = cmath.exp(1j * phi)
    return [[a_, t * w, t / w], [t / w, a_, t * w], [t * w, t / w, a_]]
def mm(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def tr(X):
    return sum(X[i][i] for i in range(3)).real
def det(X):
    return (X[0][0] * (X[1][1] * X[2][2] - X[1][2] * X[2][1]) - X[0][1] * (X[1][0] * X[2][2] - X[1][2] * X[2][0]) + X[0][2] * (X[1][0] * X[2][1] - X[1][1] * X[2][0])).real
t = 1 / math.sqrt(2) / 1.0  # B = 2t/a = sqrt2 with a = 1
ext = {}
for name, f in (("tr H^2", lambda X: tr(mm(X, X))), ("tr H^3", lambda X: tr(mm(mm(X, X), X))), ("tr H^4", lambda X: tr(mm(mm(X, X), mm(X, X)))),
                ("det H", det), ("log|det H|", lambda X: math.log(abs(det(X)) + 1e-300))):
    vals = [(k * 2 * math.pi / 3600, f(H(1.0, t, k * 2 * math.pi / 3600 / 3))) for k in range(3601)]  # Phi from 0 to 2 pi, delta = Phi/3
    stat = []
    for i in range(1, len(vals) - 1):
        if (vals[i][1] - vals[i - 1][1]) * (vals[i + 1][1] - vals[i][1]) < 0:
            stat.append(round(vals[i][0], 3))
    ext[name] = dict(stationary_Phi=stat, constant=max(v for _, v in vals) - min(v for _, v in vals) < 1e-9)
res["no_go"] = dict(scan=ext, Q=2 / 3,
                    statement="all gauge-invariant functions of H depend on Phi via cos Phi: stationary points only at Phi = 0, pi (or none); "
                              "Phi = Q = 2/3 requires an explicit flux action, e.g. S = Phi^2/2 - Q Phi (Q as background charge)")
print("(2) stationary Phi (rad) per invariant: " + "; ".join(f"{k}: {'const' if v['constant'] else v['stationary_Phi']}" for k, v in ext.items()))

# (3) active neutrinos under the single rule
dm21, s21 = 7.50e-5, 0.12e-5; dm31, s31 = 2.529e-3, 0.021e-3; dm32IO = 2.50e-3
def nu_solutions(d21=dm21, d31=dm31):
    sols = []
    import itertools
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            if signs.count(-1) > 1:
                continue
            def ratio(q):
                l = lam(1, math.sqrt(6 * q - 2), q / 3)
                m = [(signs[i] * l[perm[i]]) ** 2 for i in range(3)]  # masses m1, m2, m3 (light to heavy for NO)
                return m
            prev = None
            qs = [1 / 3 + 1e-4 + i * (2 / 3 - 2e-4) / 4000 for i in range(4001)]
            for q in qs:
                m = ratio(q)
                for order in ("NO", "IO"):
                    if order == "NO" and not (m[0] < m[1] < m[2]):
                        continue
                    if order == "IO" and not (m[2] < m[0] < m[1]):
                        continue
                    if order == "NO":
                        r = (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2); target = d21 / d31
                    else:
                        r = (m[1] ** 2 - m[0] ** 2) / (m[1] ** 2 - m[2] ** 2); target = d21 / dm32IO
                    sols.append((order, perm, signs, q, r - target, m))
    # find sign changes in r - target along q for each (order, perm, signs)
    out = []
    from collections import defaultdict
    g = defaultdict(list)
    for s in sols:
        g[(s[0], s[1], s[2])].append(s)
    for key, lst in g.items():
        for x, y in zip(lst, lst[1:]):
            if x[4] * y[4] < 0 and abs(y[3] - x[3]) < 1e-3:
                q = (x[3] + y[3]) / 2; m = y[5]
                scale2 = (d31 / (m[2] ** 2 - m[0] ** 2)) if key[0] == "NO" else (dm32IO / (m[1] ** 2 - m[2] ** 2))
                sc = math.sqrt(scale2)
                ms = [v * sc for v in m]
                out.append(dict(order=key[0], perm=key[1], signs=key[2], Q=q, masses_eV=ms, sum_eV=sum(ms)))
    # deduplicate by masses
    uniq = []
    for o in out:
        if not any(abs(o["sum_eV"] - u["sum_eV"]) < 1e-6 and o["order"] == u["order"] for u in uniq):
            uniq.append(o)
    return uniq
sols = nu_solutions()
s12, s13 = 0.307, 0.0220
for s in sols:
    m = s["masses_eV"]
    s["m_beta"] = math.sqrt((1 - s13) * (1 - s12) * m[0] ** 2 + (1 - s13) * s12 * m[1] ** 2 + s13 * m[2] ** 2)
    a1, a2, a3 = (1 - s12) * (1 - s13) * m[0], s12 * (1 - s13) * m[1], s13 * m[2]
    s["m_bb_range"] = (max(0.0, max(a1, a2, a3) - (a1 + a2 + a3 - max(a1, a2, a3))), a1 + a2 + a3)
    print(f"(3) {s['order']} perm {s['perm']} signs {s['signs']}: Q = {s['Q']:.4f}, m = ({m[0]*1e3:.3f}, {m[1]*1e3:.3f}, {m[2]*1e3:.3f}) meV, "
          f"sum = {s['sum_eV']*1e3:.1f} meV, m_beta = {s['m_beta']*1e3:.2f} meV, m_bb {s['m_bb_range'][0]*1e3:.2f}-{s['m_bb_range'][1]*1e3:.2f} meV")
res["neutrinos_single_rule"] = dict(solutions=sols, n=len(sols), DESI_LCDM=0.064)

# (4) predict m_mu from m_e and m_tau under the rule 3 delta = Q
def pred_mu(mt):
    target = math.log(me / mt)
    lo, hi = 0.55, 0.75
    f = lambda q: math.log(tri(1, math.sqrt(6 * q - 2), q / 3)[0] / tri(1, math.sqrt(6 * q - 2), q / 3)[2]) - target
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0: hi = mid
        else: lo = mid
    q = (lo + hi) / 2; e_, m_, t_ = tri(1, math.sqrt(6 * q - 2), q / 3)
    return me * m_ / e_, q
mu_c, qc = pred_mu(mtau); mu_p, _ = pred_mu(mtau + smt); mu_m, _ = pred_mu(mtau - smt)
smu = abs(mu_p - mu_m) / 2
need10 = abs(pred_mu(mtau + 0.01)[0] - pred_mu(mtau - 0.01)[0]) / 2
res["muon_prediction"] = dict(m_mu_pred=mu_c, sigma=smu, measured=mmu, pull=(mu_c - mmu) / smu, Q_fit=qc, sigma_at_10keV=need10)
print(f"(4) rule + m_e + m_tau -> m_mu = {mu_c:.4f} +- {smu:.4f} MeV (measured {mmu:.4f}; pull {(mu_c - mmu)/smu:+.2f}); at 10 keV m_tau: +- {need10:.4f} MeV")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12737_round.json"), "w"), indent=1, default=float)

# (3b) error band on the single-rule neutrino sum
band = []
for d21 in (dm21 - s21, dm21 + s21):
    for d31 in (dm31 - s31, dm31 + s31):
        ss = nu_solutions(d21, d31)
        band += [s["sum_eV"] for s in ss if s["order"] == "NO"]
res["neutrinos_single_rule"]["sum_band_eV"] = [min(band), max(band)]
res["neutrinos_single_rule"]["vs_koide_2_3"] = dict(koide_sum=0.05932, rule_sum=sols[0]["sum_eV"], difference=sols[0]["sum_eV"] - 0.05932)
print(f"(3b) single-rule neutrino sum band: {min(band)*1e3:.1f}-{max(band)*1e3:.1f} meV (Koide Q = 2/3 gives 59.3 meV)")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12737_round.json"), "w"), indent=1, default=float)
