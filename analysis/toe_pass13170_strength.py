"""Pass 13170 C: strengths.  SU(3)^3 with one common strength at M_U; broken to colour, weak, light at M_I.  First order; second order for the light part below M_I.
Light below M_I: standard model.  Above: three complete 27s, and n fields of the Higgs kind (1,3,3bar) (scalars) which only the weak and third force feel.
Matching: 1/a1 = (1/5)/aL + (4/5)/aR (light charge normalised by 3/5)."""
import json
import numpy as np
MZ = 91.19; ai, da = np.array([59.02, 29.57, 8.475]), np.array([.02, .02, .065])           # 1/a1, 1/a2, 1/a3 at MZ (MSbar)
b1 = np.array([41 / 10, -19 / 6, -7.]); B2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])


def low(a0, t, steps=400):
    a = 1 / a0; h = t / steps
    f = lambda a: a ** 2 / (2 * np.pi) * (b1 + B2 @ a / (4 * np.pi))
    for _ in range(steps): k = f(a); k2 = f(a + h * k / 2); a = a + h * k2
    return 1 / a


def solve(n, a0=ai):
    """find t_I, t_U: colour above: slope -5; weak and third: -5 + n/2 (first order), 1/aL and 1/aR from 1/a2, 1/a1 at M_I; aR,aL,aC must meet"""
    bC, bL = -5., -5 + n / 2; best = None; prev = None
    for t in np.linspace(5, 40, 1401):
        x = low(a0, t, 120); L, C = x[1], x[2]; Rr = (5 * x[0] - L) / 4; d = Rr - L       # L and R run alike: must already be equal at M_I
        if prev is not None and prev[1] * d <= 0:
            tI = prev[0] + (t - prev[0]) * prev[1] / (prev[1] - d); x = low(a0, tI, 400); L, C = x[1], x[2]
            dt = (L - C) * 2 * np.pi / (bL - bC) if n else np.inf                      # 1/a falls by b/(2 pi) per unit t
            return dict(n=n, log10_MI=float(np.log10(MZ) + tI / np.log(10)), invL=float(L), invC=float(C), log10_MU=float(np.log10(MZ) + (tI + dt) / np.log(10)) if np.isfinite(dt) else None, inv_common=float(L - bL * dt / (2 * np.pi)) if np.isfinite(dt) else None)
        prev = (t, d)


def backwards(n_sm=1):
    """no freedom: one strength for all three down to M_I (threefold symmetric matter) -> predict colour from weak and light"""
    q = solve(0); tI = (q["log10_MI"] - np.log10(MZ)) * np.log(10); f = lambda a3: low(np.array([ai[0], ai[1], a3]), tI); lo, hi = 5., 60.
    for _ in range(60):
        m = (lo + hi) / 2; x = f(m); lo, hi = (m, hi) if x[2] < x[1] else (lo, m)
    return float(1 / m)


if __name__ == "__main__":
    rows = [solve(n) for n in range(0, 7)]; pred = backwards(); err = []
    r = np.random.default_rng(0)
    for q in rows: print(q)
    print("colour predicted if all three stay alike down to M_I:", round(pred, 4), "measured", round(1 / ai[2], 4))
    # which mass must the extra pieces of the 27 have to repair it?  D quark pairs (3 families) / extra lepton doublets light from M_x to M_I
    fix = []
    for name, db in (("coloured halves D", np.array([4 / 5, 0, 2.0])), ("doublet halves", np.array([6 / 5, 2.0, 0])), ("both", np.array([2., 2., 2.]))):   # three families: 3 x (2/3)(...)
        for tx in np.linspace(1, 26, 251):
            x = low(ai, tx, 80); g = lambda t: x - (b1 + db) * (t - tx) / (2 * np.pi); den = ((b1 + db)[0] - (b1 + db)[1]) / (2 * np.pi); t = tx + (x[0] - x[1]) / den; y = g(t)
            if t > tx: fix.append((abs(y[1] - y[2]), name, float(np.log10(MZ) + tx / np.log(10)), float(np.log10(MZ) + t / np.log(10)), float(y[1]), float(y[2])))
    bestfix = {n: min(f for f in fix if f[1] == n) for n in {f[1] for f in fix}}; print(bestfix)
    json.dump(dict(rows=rows, colour_predicted=pred, colour_measured=float(1 / ai[2]), extras={k: dict(miss=v[0], log10_mass=v[2], log10_meeting=v[3], weak=v[4], colour=v[5]) for k, v in bestfix.items()}), open("../data/toe_pass13170_strength.json", "w"), indent=1)
