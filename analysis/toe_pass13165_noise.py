"""Pass 13165 C: counting noise as vacuum energy.  Ticks count four-volume only up to a random
error, so the partner of four-volume, the vacuum energy, jitters: rho = alpha S(V)/V with S a random
walk of variance V (Sorkin; Ahmed, Dodelson, Greene, Sorkin 2004, model 1).  hbar=G=c=1.
Counter = the pentagram events of the other track: event rate lam per four-volume, tick cost 6 (3/4) or 8 (1/4).
Tested against the thirteen DESI DR2 distances plus the size of the sky pattern of the oldest light.
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
import types
_src = open(os.path.join(HERE, "explore_pass12801_desi_fit.py"), encoding="utf-8").read()
D = types.SimpleNamespace(); _ns = {"__file__": os.path.join(HERE, "explore_pass12801_desi_fit.py")}
exec(_src[:_src.index("def predict")], _ns)      # only the table of measured distances, not its fits
D.vec, D.y, D.Cinv = _ns["vec"], _ns["y"], _ns["Cinv"]

OM, OR, RD, CK = 0.1424, 4.18e-5, 147.09, 2997.92458   # omega_m, omega_r, Mpc, c/(100 km/s)
CMB = (94.31, 0.10)
A0, NSTEP = 1e-5, 900
lna = np.linspace(np.log(A0), 0, NSTEP + 1); a = np.exp(lna); dl = lna[1] - lna[0]
zd = np.array([v[0] for v in D.vec]); kd = np.array([v[1] for v in D.vec])


def distances(h2):
    """h2: (n, NSTEP+1) of (H/100)^2 -> chi2"""
    f = 1 / (a * np.sqrt(h2))                     # d chi / d ln a
    cum = np.concatenate([np.zeros((len(h2), 1)), np.cumsum((f[:, 1:] + f[:, :-1]) / 2 * dl, 1)], 1)
    chi = CK * (cum[:, -1:] - cum) / RD
    x = -np.log1p(zd); i = np.clip(((x - lna[0]) / dl).astype(int), 0, NSTEP - 1); w = (x - lna[i]) / dl
    DM = chi[:, i] * (1 - w) + chi[:, i + 1] * w
    H = np.sqrt(h2[:, i] * (1 - w) + h2[:, i + 1] * w); DH = CK / H / RD
    pred = np.where(kd == "M", DM, np.where(kd == "H", DH, (zd * DM**2 * DH) ** (1 / 3)))
    r = D.y - pred
    xs = -np.log(1090.9); j = int((xs - lna[0]) / dl); w = (xs - lna[j]) / dl
    cm = chi[:, j] * (1 - w) + chi[:, j + 1] * w
    return np.einsum("ni,ij,nj->n", r, D.Cinv, r), ((cm - CMB[0]) / CMB[1]) ** 2


def histories(alpha, n, seed):
    rng = np.random.default_rng(seed)
    base = OM / a**3 + OR / a**4
    h2 = np.zeros((n, NSTEP + 1)); h2[:, 0] = base[0]
    eta = np.full(n, a[0] / np.sqrt(OR)); m = np.zeros((4, n)); V = np.zeros(n); S = np.zeros(n)
    # start: radiation era four-volume before A0
    e0 = np.linspace(0, 1, 200)[None] * eta[:, None]; w = (np.sqrt(OR) * e0) ** 4 * eta[:, None] / 199
    for k in range(4): m[k] = (w * e0**k).sum(1)
    vol = lambda: 4 * np.pi / 3 * (eta**3 * m[0] - 3 * eta**2 * m[1] + 3 * eta * m[2] - m[3])
    V = vol(); S = rng.normal(size=n) * np.sqrt(V); alive = np.ones(n, bool)
    for t in range(1, NSTEP + 1):
        d = dl / (a[t - 1] * np.sqrt(h2[:, t - 1])); w = a[t - 1] ** 4 * d; mid = eta + d / 2
        for k in range(4): m[k] += w * mid**k
        eta = eta + d; Vn = vol(); dV = np.maximum(Vn - V, 0); V = Vn
        S = S + rng.normal(size=n) * np.sqrt(dV)
        x = base[t] + 8 * np.pi / 3 * alpha * S / V
        alive &= x > 0
        h2[:, t] = np.where(alive, x, base[t])
    return h2[alive], alive.mean()


def main():
    mean, sq = 0.75 * 6 + 0.25 * 8, 0.75 * 36 + 0.25 * 64
    noise = np.sqrt(sq) / mean                       # sd of volume read from ticks = noise sqrt(V/lam)
    hs = np.linspace(.6, .8, 2001)
    c1, c2 = distances(OM / a**3 + OR / a**4 + (hs**2 - OM - OR)[:, None])
    j = int(np.argmin(c1 + c2)); best = float((c1 + c2)[j])
    wide = np.linspace(.4, 1.2, 4001); w1, w2 = distances(OM / a**3 + OR / a**4 + (wide**2 - OM - OR)[:, None])
    evL = float(np.mean(np.exp(-(w1 + w2 - best) / 2)))
    out = dict(mean_cost=mean, noise_factor=float(noise), constant=dict(h=float(hs[j]), chi2=best, chi2_bao=float(c1[j]), evidence=evL), rows=[])
    for al in (0.001, 0.002, 0.003, 0.005, 0.0075, 0.01, 0.015):
        alive, tot, OL, good, ev, b, late = [], [], [], 0, 0, 1e9, 0
        N = 0
        for s in range(8):
            h2, f = histories(al, 2000, 100 * s + int(al * 1e4)); N += 2000
            alive.append(f)
            if not len(h2): continue
            x, y = distances(h2); q = x + y
            OL.append(1 - OM / h2[:, -1]); good += int((q < best + 10).sum())
            ev += float(np.exp(-(q - best) / 2).sum()); b = min(b, float(q.min()))
        OL = np.concatenate(OL) if OL else np.array([np.nan])
        out["rows"].append(dict(alpha=al, events_per_planck_volume=float((2 * noise * al) ** 2), histories=N, alive=float(np.mean(alive)),
                                share_like_ours=float(((OL > .6) & (OL < .8)).sum() / N), median_abs_vacuum_share=float(np.median(abs(OL))),
                                best_chi2=b, within_10=good, evidence_ratio=ev / N / evL))
    json.dump(out, open(os.path.join(HERE, "../data/toe_pass13165_noise.json"), "w"), indent=1)
    return out


if __name__ == "__main__":
    o = main(); print({k: v for k, v in o.items() if k != "rows"}); [print(r) for r in o["rows"]]
