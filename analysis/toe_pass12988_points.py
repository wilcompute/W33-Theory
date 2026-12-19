"""Pass 12988.
 (1) flux bound: dilaton + Einstein equations of 6D gauged supergravity on S^2 fix sum_i (n_i / g_i)^2 = 1/g_R^2 (Salam-Sezgin: n_R = 1), hence |n_R| <= 1 for any mixture of fluxes.
 (2) parity: three points on a mirror circle, w = (cos a, sin a, 1)/sqrt2, M_q = sum_A m_A^q w_A w_A^T real.  Six quark masses fix the six sizes, two angle differences are left: fit V_us, V_cb, PREDICT V_ub.
 (3) CP with parity kept: the only local antisymmetric term at a mirror point is i eta (w w'^T - w' w^T), w' = dw/da (SO(10)-adjoint, one derivative).
 (4) scalars with flux n: m^2 R^2 = |n|/2 (lowest), spin |n|/2; flux along B-L changes family numbers.
 (5) decoupling rate of the parity-odd two-loop function, direct integration."""
import io, contextlib, itertools, json, math, os
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}; rg = np.random.default_rng(3)
# (1)
best = max((nr for nr in range(0, 5) for nx in range(0, 7) for k in np.linspace(.05, 20, 400) if abs(nr ** 2 + nx ** 2 / k ** 2 - 1) < 1e-9), default=0); out["max_R_flux"] = best; print("(1) largest |n_R| allowed:", best)
# (2) masses at ~1e11 GeV, ratios to the third family; seesaw limit Y = x^2 / M
ru, rd = np.array([1 / (290 * 600), 1 / 290, 1.]), np.array([1 / 1000, 1 / 50, 1.]); w = lambda a: np.stack([np.cos(a), np.sin(a), np.ones_like(a)]) / math.sqrt(2); dw = lambda a: np.stack([-np.sin(a), np.cos(a), 0 * a]) / math.sqrt(2)
def mat(a, m, eta=0.): W, Dw = w(a), dw(a); return (W * m) @ W.T + 1j * eta * ((W * m) @ Dw.T - (Dw * m) @ W.T)
def sizes(a, r, sg, eta=0.):                                                   # find point masses that reproduce the mass ratios exactly
    t = np.log(1 / r); x = t.copy()
    for _ in range(60):
        f = lambda y: np.log(np.sort(np.abs(np.linalg.eigvalsh(mat(a, sg * np.exp(y), eta))))[::-1]) - t
        F = f(x); J = np.array([(f(x + 1e-5 * e) - F) / 1e-5 for e in np.eye(3)]).T
        try: d = np.linalg.solve(J, F)
        except np.linalg.LinAlgError: return None
        x = x - np.clip(d, -1, 1)
        if np.abs(F).max() < 1e-10: return sg * np.exp(x)
    return None
def ckm(a, su, sd, eu=0., ed=0.):
    mu, md = sizes(a, ru, su, eu), sizes(a, rd, sd, ed)
    if mu is None or md is None: return None
    U = [(lambda e: e[1][:, np.argsort(-np.abs(e[0]))])(np.linalg.eigh(mat(a, m, e_))) for m, e_ in ((mu, eu), (md, ed))]; return U[0].conj().T @ U[1]            # rows u c t, columns d s b
obs = np.array([.225, .0435]); sol = []; signs = [np.array(s) for s in itertools.product((1, -1), repeat=3) if s[2] == 1]
for su in signs:
    for sd in signs:
        for t in range(24):
            a0 = rg.uniform(.15, math.pi, 2) * rg.choice([-1, 1], 2)
            def F(p):
                V = ckm(np.array([0, p[0], p[1]]), su, sd); return np.array([3., 3.]) if V is None else np.log(np.maximum(np.abs([V[0, 1], V[1, 2]]), 1e-9) / obs)
            r = least_squares(F, a0, method="trf", max_nfev=60, diff_step=1e-5)
            if np.abs(r.fun).max() < 1e-4: V = np.abs(ckm(np.array([0, r.x[0], r.x[1]]), su, sd)); p = np.degrees(np.mod(r.x + np.pi, 2 * np.pi) - np.pi); p = p if p[0] >= 0 else -p; sol.append((round(V[0, 2], 5), round(V[2, 0], 5), round(p[0], 1), round(p[1], 1), tuple(su.tolist()), tuple(sd.tolist())))
uniq = {}
for s in sol: uniq.setdefault((round(s[0], 4), round(s[2]), round(s[3])), s)
sol = sorted(uniq.values()); out["two_angle_solutions"] = sol; vub = sorted({round(s[0], 4) for s in sol}); out["predicted_Vub"] = vub; out["Vub_observed"] = .0037; print("(2)", len(sol), "solutions; predicted |V_ub|:", vub, "(observed 0.0037-0.0040 at this scale)"); print("    closest:", min(sol, key=lambda s: abs(math.log(s[0] / .0039))) if sol else None)
near = np.array([abs(math.log(s[0] / .0039)) for s in sol]); out["fraction_within_30_percent"] = float((near < .3).mean()) if len(sol) else None
# null: what would |V_ub| be for random O(1) structure: log-uniform between 1e-4 and 0.05 -> chance that the closest of k values lands as close
kk = len(vub); d = near.min() if len(near) else 9; out["chance_of_such_a_match"] = float(1 - (1 - min(1, 2 * d / math.log(500))) ** kk); print("    chance that one of", kk, "values lands this close:", round(out["chance_of_such_a_match"], 2))
# (3) CP: scan eta on the solutions, refit angles
cp = []
for s in sol[:60]:
    su, sd = np.array(s[4]), np.array(s[5])
    for eu, ed in itertools.product((0., 1e-4, 1e-3), (1e-3, 1e-2, 3e-2, .1, .2)):
        def F(p):
            V = ckm(np.array([0, p[0], p[1]]), su, sd, eu, ed); return np.array([3., 3.]) if V is None else np.log(np.maximum(np.abs([V[0, 1], V[1, 2]]), 1e-9) / obs)
        r = least_squares(F, np.radians([s[2], s[3]]), max_nfev=40, diff_step=1e-5)
        if np.abs(r.fun).max() < 1e-3: V = ckm(np.array([0, r.x[0], r.x[1]]), su, sd, eu, ed); J = abs((V[0, 1] * V[1, 2] * V[0, 2].conj() * V[1, 1].conj()).imag); cp.append((eu, ed, round(abs(V[0, 2]), 5), float(J)))
good = [c for c in cp if abs(math.log(c[2] / .0039)) < .3 and abs(math.log(max(c[3], 1e-12) / 3.3e-5)) < .3]; out["cp_trials"] = len(cp); out["cp_max_J"] = max((c[3] for c in cp), default=0); out["cp_good"] = good[:10]; print("(3) CP: trials", len(cp), "max J", f"{out['cp_max_J']:.1e}", "(observed 3.3e-5); V_ub and J both within 35%:", len(good), good[:3])
# (4)
out["scalars"] = {f"flux {n}": dict(m2R2=n / 2, multiplicity=n + 1) for n in (0, 3, 6)}; fam = {m: dict(Q=3 + m, Qc=3 - m, L=3 - 3 * m, Lc=3 + 3 * m) for m in (0, 1)}; out["flux_along_B_minus_L"] = fam; print("(4)", out["scalars"], fam)
# (5)
lp = np.linspace(-14, 30, 1101); P = np.exp(lp); h = lp[1] - lp[0]; pp, qq = np.meshgrid(P, P, indexing="ij"); S = pp + qq + 1; a1 = 2 / (S + np.sqrt(np.maximum(S * S - 4 * pp * qq, 0))); a0 = 1 / np.maximum(pp, qq); K = a1 / (2 * qq) + ((qq - pp) / (2 * qq) + 1) * (a0 - a1)
wp = lambda M, m: h * P * P / ((P + M * M) * (P + m * m)) * M
F = lambda M: float((wp(1, 0) @ K @ wp(M, 1) - wp(1, 1) @ K @ wp(M, 0)) * M); Mg = np.array([10., 20, 40, 80, 160, 320]); fv = np.array([F(M) for M in Mg]); inf = F(2e4); dlt = np.abs(inf - fv); sl = np.diff(np.log(dlt)) / np.diff(np.log(Mg)); out["decoupling"] = dict(M=Mg.tolist(), deviation=dlt.tolist(), slopes=sl.tolist()); print("(5) deviation from the decoupled value:", ["%.1e" % x for x in dlt], "local powers", np.round(sl, 2).tolist())
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12988_points.json"), "w"), indent=1, default=float)
