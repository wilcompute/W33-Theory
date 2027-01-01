"""Pass 13186 D: mass of the heavy quarks from the shift of the turn.  near the aligned order three point: shift dt = - (second derivative)^-1 (push of the point); light state k gets phase w_k dt/(2 pi) and mass phase/R.
 size of the cost: m = g^2 2 pi |X|^2 R^2, |X|^2 = h1^2/(7/9), h1 = 1.2e16.  ratio l = cubic/force.  then: N sets (each Q + D with these masses) and the meeting of the strengths; 1/(3R) = meeting point."""
import json
import numpy as np
from scipy.optimize import brentq, minimize
import toe_pass13186_full as F
import toe_pass13182_unify as U
def aligned():
    e, sp = F.brane(.1, .75); r = np.random.default_rng(1); o = min((minimize(F.V, r.uniform(-9, 9, 6), args=(12., 8., 1, e, sp), jac=True, method="BFGS", options=dict(gtol=1e-9)) for _ in range(40)), key=lambda x: x.fun); p = np.round(F.W27 @ o.x / 2 / np.pi * 3) / 3; return np.linalg.lstsq(F.W27, p * 2 * np.pi, rcond=None)[0]
T0 = aligned(); PH = np.round(F.W27 @ T0 / 2 / np.pi * 3).astype(int) % 3; LIGHT = PH == 0; TD = LIGHT & ((F.TI + F.TJ) > 0); TQ = LIGHT & ~TD
def hess(a, b, ns):
    H = np.zeros((6, 6)); r, f = F.ROOT @ T0, F.W27 @ T0
    for k in F.KK: H -= F.K * k ** -3. * ((a - 3) * (F.ROOT.T * np.cos(k * r)) @ F.ROOT + (b - 2 * ns) * (F.W27.T * np.cos(k * f)) @ F.W27)
    return H
SL = {}
def slope(x, j):                                                          # d/dphase of the point energy at phase j/3 for cost x, by direct integral
    P = np.exp(np.linspace(np.log(1e-5), np.log(8), 4000)); ph = 2 * np.pi * j / 3; c = np.exp(-2 * np.pi * P); D = 1 + c * c - 2 * c * np.cos(ph); S = (1 - c * c) / 2 / D; dS = -(1 - c * c) / 2 / D ** 2 * 2 * c * np.sin(ph) * 2 * np.pi; return float(np.trapezoid(P ** 3 * (x / P * dS / (1 + x * S / P)) * P, np.log(P)) / 8 / np.pi ** 2)
def phases(a, b, ns, m, l):
    e = m * ((l - .5) * (F.SH[0] * F.TI + F.SH[1] * F.TJ) + .5 * (F.SH[0] * (np.arange(27) == F.I) + F.SH[1] * (np.arange(27) == F.Jx))); g = ns * sum(slope(e[k], PH[k]) * F.W27[k] for k in range(27) if e[k] > 0 and PH[k]) / 2 / np.pi; d = -np.linalg.solve(hess(a, b, ns), g); p = F.W27 @ d / 2 / np.pi; return p[TQ], p[TD], float(np.linalg.eigvalsh(hess(a, b, ns)).min())
def world(N, a, ns, l, M=1.04e17, g2=4 * np.pi / 33.7):
    iR = 3 * M; m = g2 * 2 * np.pi * 1.2e16 ** 2 * 9 / 7 / iR ** 2; q, d, h = phases(a, 4 * N, ns, m, l); mq, md = abs(q).mean() * iR, abs(d).mean() * iR; B = U.B / 2 / np.pi; c = lambda LM: U.A - B * (LM - np.log(U.MZ)) - N / 2 / np.pi * (np.array([2 / 15, 2, 4 / 3]) * (LM - np.log(mq)) + np.array([4 / 15, 0, 2 / 3]) * (LM - np.log(md))); return dict(sets=N, a=a, spinless=ns, ratio=l, cost=float(m), Q_GeV=float(mq), D_GeV=float(md), spread=[float(np.ptp(q)), float(np.ptp(d))], stiff=h, inverse=c(np.log(M)).tolist())
if __name__ == "__main__":
    o = dict(light=[int(TQ.sum()), int(TD.sum())], heights_phase=[int(PH[F.I]), int(PH[F.Jx])], worlds=[])
    full = [z for z in json.load(open("../data/toe_pass13186_full.json")) if z["cost"] == .1 and z["ratio"] == .75][0]; q, d, _ = phases(12, 8, 1, .1, .75); o["check_against_full"] = dict(largest_phase_shift=float(max(abs(q).max(), abs(d).max())), heights_full=full["heights_phase"])
    for N in range(2, 9):
        for l in (.6, 1., 2., 5.):
            w = world(N, 4 * (N + 2), 1, l); v = w["inverse"]; w["miss"] = float(np.ptp(v)); o["worlds"].append(w)
    for w in o["worlds"]: print(w["sets"], w["ratio"], "Q %.1e D %.1e" % (w["Q_GeV"], w["D_GeV"]), "stiff %.1e" % w["stiff"], np.round(w["inverse"], 1), round(w["miss"], 2), "%.0e" % max(w["spread"]))
    print({k: v for k, v in o.items() if k != "worlds"}); json.dump(o, open("../data/toe_pass13186_shift.json", "w"), indent=1)
