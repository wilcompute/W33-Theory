"""Pass 13126b: which matter adds records only through its energy?  Same test as 13125b (ball in a weakly warmed field) for light and for massless fermions.
Light: each multipole l>=1 is one radial wave psi with energy (pi^2 + psi'^2 + l(l+1) psi^2/r^2)/2.  For a plain scalar the energy has (r (psi/r)')^2 instead of psi'^2; the difference is (psi^2/r)',
which against the weight (R^2-r^2)/2R gives exactly minus the field term 2 pi sum phi^2/(2R) of 13125.  So light needs no extra term.  Fermions: radial lattice with the two components on alternating places; both signs of k give the same spectrum, and only k<0 has no false state stuck at the first place (a first run had it)."""
import json, numpy as np
from multiprocessing import Pool
from toe_pass13125_capacity import entropy


def light(j):
    l, N, Rs, Ts = j; r = np.arange(1, N + 1.); K = np.diag(((r - .5)**2 + (r + .5)**2 + l * (l + 1)) / r**2); o = -(r[:-1] + .5)**2 / (r[:-1] * r[1:]); K += np.diag(o, 1) + np.diag(o, -1); w2, V = np.linalg.eigh(K); w = np.sqrt(w2); out = {}; g = 2 * (2 * l + 1)
    for T in (0., *Ts):
        c = np.ones_like(w) if T == 0 else 1 / np.tanh(np.minimum(w / (2 * T), 350.))
        for R in Rs: v = V[:R]; out["S", R, T] = g * entropy((v * (c / (2 * w))) @ v.T, (v * (c * w / 2)) @ v.T)
        if T:
            n2 = 1 / np.expm1(np.minimum(w / T, 700.)) / w; f = V**2 @ n2; p2 = V**2 @ (n2 * w2); D = np.diff(V, axis=0)**2 @ n2
            for R in Rs: Q = R + .5; W = lambda y: np.maximum(Q * Q - y * y, 0) / (2 * Q); out["K", R, T] = g * 2 * np.pi * ((W(r) * (p2 + l * (l + 1) / r**2 * f)).sum() + (W(r[:-1] + .5) * D).sum()) / 2
    return out


def fermi(j):
    k, N, Rs, Ts = j; out = {}; H = np.zeros((2 * N, 2 * N)); y = 1 + np.arange(2 * N) / 2                                          # f at r=1,2,..; g at r+1/2;  g' + k g/r and -f' + k f/r
    for a in range(2 * N - 1): s = 1. if a % 2 else -1.; H[a, a + 1] = H[a + 1, a] = s + k / (2 * (y[a] + .25))
    w, V = np.linalg.eigh(H); g = 4 * abs(k); S = lambda C: (lambda n: float(-(n * np.log(n) + (1 - n) * np.log(1 - n)).sum()))(np.clip(np.linalg.eigvalsh(C), 1e-15, 1 - 1e-15))
    C0 = (V * (w < 0)) @ V.T
    for R in Rs: out["S", R, 0.] = g * S(C0[:2 * R, :2 * R])
    for T in Ts:
        C = (V / (np.exp(np.clip(w / T, -700, 700)) + 1)) @ V.T; dC = C - C0
        for R in Rs: n = 2 * R; Q = y[n - 1] + .25; W = np.maximum(Q * Q - (y[:n - 1] + .25)**2, 0) / (2 * Q); out["S", R, T] = g * S(C[:n, :n]); out["K", R, T] = g * 2 * np.pi * 2 * float((W * np.diag(H, 1)[:n - 1] * np.diag(dC, 1)[:n - 1]).sum())
    return out


if __name__ == "__main__":
    Rs, Ts = (8, 12), (.01, .02, .05, .15); res = {}
    with Pool(4) as p: Q = dict(light=p.map(light, [(l, 420, Rs, Ts) for l in range(1, 45)], chunksize=2), fermions=p.map(fermi, [(-k, 300, Rs, Ts) for k in range(1, 40)], chunksize=2))
    for n, q in Q.items():
        t = lambda *k: float(sum(o[k] for o in q)); res[n] = [dict(R=R, T=T, dS=t("S", R, T) - t("S", R, 0.), dK=t("K", R, T), ratio=(t("S", R, T) - t("S", R, 0.)) / t("K", R, T)) for R in Rs for T in Ts]
        for a in res[n]: print(n, {k: round(v, 6) for k, v in a.items()})
    json.dump(res, open("data/toe_pass13126_matter.json", "w"), indent=1)
