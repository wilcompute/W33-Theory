"""Pass 13124c: how far does the slowed-carrier gravity get?  Static field: c = light speed, N = c^(1/2), A = c^(-1/2) (Pass 13124a, d=3, s=1).
 1) beta from c=(1-2U/k)^k.  2) shadow of the exponential metric.  3) moving bodies: no g_0i in the rest frame of the gas => PPN alpha1, alpha2.
 4) noise: a walker that turns at random single events is scattered at rate mass^2 (1-p)/p; what does that mean for real atoms?"""
import json, numpy as np, sympy as sp
from multiprocessing import Pool
from toe_pass13123_fall import packet


def ppn():
    U, k, r, g, b = sp.symbols("U k r gamma beta", positive=True); c = (1 - 2 * U / k)**k; N2 = sp.series(c, U, 0, 3).removeO(); A2 = sp.series(1 / c, U, 0, 2).removeO()
    beta = sp.simplify(N2.coeff(U, 2) / 2); gamma = sp.simplify(A2.coeff(U, 1) / 2); per = sp.simplify((2 + 2 * gamma - beta) / 3)
    f = sp.exp(2 / r) * r; r0 = sp.solve(sp.diff(f, r), r)[0]; shadow = f.subs(r, r0)     # impact parameter r A/N = r e^{2M/r}, M=1
    a1, a2 = sp.symbols("a1 a2"); so = sp.solve([4 * 1 + 3 + a1 - a2, 1 + a2], [a1, a2])
    return dict(gamma=str(gamma), beta=str(beta), perihelion_over_GR=str(per), perihelion_k1=float(per.subs(k, 1)), perihelion_k_infinite=float(sp.limit(per, k, sp.oo)), shadow_exponential=float(shadow), shadow_GR=float(3 * sp.sqrt(3)), alpha1=int(so[a1]), alpha2=int(so[a2]))


def noise(j):
    mu, p, s = j; r = np.random.default_rng(s); M = 4096; T = 400; a, b = packet(M, M // 2, 80, mu); u, v = a.copy(), b.copy(); out = []
    for t in range(T):
        for k, q in enumerate((mu, mu / p * (r.random(M) < p))):
            x, y = (a, b) if k == 0 else (u, v); c, d = np.cos(q), np.sin(q); x, y = c * x - 1j * d * y, c * y - 1j * d * x; x, y = np.roll(x, 1), np.roll(y, -1)
            if k == 0: a, b = x, y
            else: u, v = x, y
        out.append(abs((a.conj() * u + b.conj() * v).sum())**2)
    return dict(mass=mu, p=p, seed=s, rate=float(-np.log(out[-1]) / T), predicted=mu * mu * (1 - p) / p)


if __name__ == "__main__":
    J = [(mu, p, s) for mu, p in ((.02, .3), (.02, .6), (.04, .6), (.04, .8), (.03, .95)) for s in range(6)]
    with Pool(3) as P: R = P.map(noise, J, chunksize=1)
    h, tP = 6.582e-25, 5.391e-44; lim = {n: dict(mass_GeV=m, seconds=T, largest_event_time=(h / m)**2 / T, over_planck=(h / m)**2 / T / tP) for n, m, T in (("caesium atom, held 60 s", 123.8, 60.), ("electron, 1 day", 5.11e-4, 86400.))}
    jit = dict(planck_jitter_1e4s=tP**(2 / 3) * 1e4**(1 / 3), event_time_from_clocks=(1e-14)**1.5 / 1e4**.5)
    out = dict(ppn=ppn(), noise=R, limits=lim, clock=jit); json.dump(out, open("data/toe_pass13124_tests.json", "w"), indent=1); print(out["ppn"])
    for q in sorted({(r["mass"], r["p"]) for r in R}): z = [r for r in R if (r["mass"], r["p"]) == q]; print(q, "rate", f'{np.mean([r["rate"] for r in z]):.2e}', "predicted", f'{z[0]["predicted"]:.2e}')
    print(lim, jit)
