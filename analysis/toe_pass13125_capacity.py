"""Pass 13125b: does a quiet state supply the two inputs of the balance rule?  Free massless field on a radial lattice (Srednicki 1993), ball of radius R:
 (1) correlation of the ball with the outside grows with its AREA: S = kappa R^2 (known kappa=.295);
 (2) a little extra energy adds S by 2 pi sum (R^2-r^2)/(2R) energy = 2 pi (4 pi R^4/15) energy density.  Test with weak and strong thermal excitation.
     A plain (not conformally improved) field needs one more term, 2 pi sum phi^2/(2R): a first run without it was wrong by factors up to 88.
Together with (4 pi l^4/15) G_uu of 13125a:  G_uu = (2 pi/eta) T_uu, eta = capacity per area = 1/(4G)."""
import json, numpy as np
from multiprocessing import Pool


def entropy(X, P):
    n = np.sqrt(np.maximum(np.linalg.eigvals(X @ P).real, .25 + 1e-15)); return float(((n + .5) * np.log(n + .5) - (n - .5) * np.log(n - .5)).sum())


def shell(j):
    l, N, Rs, Ts = j; r = np.arange(1, N + 1.); K = np.diag((np.where(r > 1, (r - .5)**2, .25 if l < 0 else 0.) + (r + .5)**2 + l * (l + 1)) / r**2)
    K[0, 0] = 1.5**2 + l * (l + 1); o = -(r[:-1] + .5)**2 / (r[:-1] * r[1:]); K += np.diag(o, 1) + np.diag(o, -1); w2, V = np.linalg.eigh(K); w = np.sqrt(w2); out = {}
    for T in (0., *Ts):
        c = np.ones_like(w) if T == 0 else 1 / np.tanh(np.minimum(w / (2 * T), 350.))
        for R in Rs: v = V[:R]; X = (v * (c / (2 * w))) @ v.T; P = (v * (c * w / 2)) @ v.T; out[R, T] = (2 * l + 1) * entropy(X, P)
    for T in Ts:                                                       # expected change, from the actual profiles of energy and phi^2 in this shell
        n2 = 1 / np.expm1(np.minimum(w / T, 700.)) / w; f = (V**2 @ n2); p2 = (V**2 @ (n2 * w2)); a = r + .5; d = V[:-1] / r[:-1, None] - V[1:] / r[1:, None]; gr = (d**2 @ n2) * a[:-1]**2
        for R in Rs:
            Q = R + .5; W = lambda y: np.maximum(Q * Q - y * y, 0) / (2 * Q); dK = (W(r) * (p2 + l * (l + 1) / r**2 * f) / 2).sum() + (W(a[:-1]) * gr / 2).sum(); out["K", R, T] = (2 * l + 1) * 2 * np.pi * dK; out["F", R, T] = (2 * l + 1) * 2 * np.pi * f[:R].sum() / (2 * Q)
    return l, out


if __name__ == "__main__":
    N, Rs = 60, (6, 9, 12, 15, 18, 21, 24); LM = 1200
    with Pool(4) as p: Q = p.map(shell, [(l, N, Rs, ()) for l in range(LM)], chunksize=20)
    S = {R: sum(o[R, 0.] for _, o in Q) for R in Rs}; tail = {R: Q[-1][1][R, 0.] * LM / 2 for R in Rs}                       # tail ~ l^-3
    a = np.polyfit([(R + .5)**2 for R in Rs], [S[R] + tail[R] for R in Rs], 1); eta = a[0] / (4 * np.pi); print("kappa", a[0], "tail", tail[24] / S[24])
    N2, Rs2, Ts = 500, (6, 10, 14), (.012, .02, .05, .15)
    with Pool(4) as p: Q2 = p.map(shell, [(l, N2, Rs2, Ts) for l in range(60)], chunksize=2)
    first = []; tot = lambda *k: float(sum(o[k] for _, o in Q2))
    for R in Rs2:
        for T in Ts: dS = tot(R, T) - tot(R, 0.); K, F = tot("K", R, T), tot("F", R, T); first.append(dict(R=R, T=T, RT=(R + .5) * T, dS=dS, energy_part=K, field_part=F, ratio_energy_only=dS / K, ratio=dS / (K + F)))
    for q in first: print({a: round(b, 4) for a, b in q.items()})
    out = dict(kappa=float(a[0]), entropies={str(R): S[R] + tail[R] for R in Rs}, capacity_per_area=float(eta), G_over_grain2=float(1 / (4 * eta)), grain_over_planck_one_field=float(np.sqrt(4 * eta)), first_law=first); json.dump(out, open("data/toe_pass13125_capacity.json", "w"), indent=1); print(out["G_over_grain2"], out["grain_over_planck_one_field"])
