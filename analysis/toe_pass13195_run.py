"""Pass 13195 H: forces and top quark with three doublet pairs (two of them with a free common mass mH), one loop, supersymmetric above ms.  which top coupling at the meeting point gives the measured top mass?"""
import json
import numpy as np
import toe_pass13182_unify as U
SM = np.array([41 / 10, -19 / 6, -7.]); MS = np.array([33 / 5, 1., -3.]); HP = np.array([3 / 5, 1., 0]); CC = np.array([13 / 15, 3., 16 / 3]); CS = np.array([17 / 20, 9 / 4, 8.])
def miss(M, ms, mH, n=2): L = lambda a, b: np.log(b / a) / 2 / np.pi; return U.A - SM * L(U.MZ, ms) - MS * L(ms, M) - n * HP * L(mH, M)
def top(yM, M, ms, mH, tb, n=2, st=400):
    """run down from M; returns running top mass at 163 GeV"""
    a = miss(M, ms, mH, n); ai = np.full(3, a.mean()); y = yM; t = np.linspace(np.log(M), np.log(163.), st); sb = tb / np.hypot(1, tb); below = False
    for i in range(st - 1):
        h = t[i + 1] - t[i]; mu = np.exp(t[i] + h / 2)
        if mu > ms: bb = MS + (n * HP if mu > mH else 0); ai = ai - bb * h / 2 / np.pi; g2 = 4 * np.pi / ai; y *= np.exp(h / 16 / np.pi ** 2 * (6 * y * y - CC @ g2))
        else:
            if not below: y *= sb; below = True
            ai = ai - SM * h / 2 / np.pi; g2 = 4 * np.pi / ai; y *= np.exp(h / 16 / np.pi ** 2 * (4.5 * y * y - CS @ g2))
    return y * 174.1
if __name__ == "__main__":
    R = [(float(np.ptp(v)), M, m, h, float(v.mean())) for M in np.logspace(15, 17.5, 26) for m in np.logspace(3, 5, 9) for h in np.logspace(3, 16, 27) if m <= h <= M for v in [miss(M, m, h)]]; b = min(R); ok = [r for r in R if r[0] < .5]; lo = min(r[3] for r in ok); print("best", np.round(b, 3), "extra doublets above %.1e" % lo, "M %.1e-%.1e" % (min(r[1] for r in ok), max(r[1] for r in ok)))
    o = dict(best=b, lowest_extra=lo, M=[min(r[1] for r in ok), max(r[1] for r in ok)], top=[]); g = np.sqrt(4 * np.pi / b[4])
    for tb in (2, 3, 5, 10, 30):
        y = np.linspace(.1, 3, 59); m = np.array([top(x, b[1], b[2], b[3], tb) for x in y]); k = np.interp(163, m, y) if m.max() > 163 else None; o["top"].append(dict(tanb=tb, needed=k, over_g=None if k is None else k / g, mass_at=dict(half_g=float(top(g / 2, b[1], b[2], b[3], tb)), g=float(top(g, b[1], b[2], b[3], tb)), sqrt2g=float(top(1.414 * g, b[1], b[2], b[3], tb))))); print(o["top"][-1])
    o["g"] = float(g); json.dump(o, open("../data/toe_pass13195_run.json", "w"), indent=1)
