"""Pass 13165 E: does light on the links have a gap?  Energy of the lightest wave with
momentum p in the sum over all repairs (Wilson price beta) in 3+1 directions.

Operator: sin of the plaquette angle in a plane (i,j), Fourier transformed at p along k
(all three different): the magnetic field along the k ... is longitudinal and vanishes for a free
field, so p is taken along i.  Correlation in time -> energy per step.
Massless on the grid: sinh(E/2) = sin(p/2).
usage: beta seed sweeps
"""
import json, sys, time
import numpy as np

L, NT = 8, 16


def run(beta, seed, sweeps, therm=400):
    rng = np.random.default_rng(seed)
    sh = (NT, L, L, L)
    th = np.zeros((4,) + sh)
    par = np.indices(sh).sum(0) % 2
    sft = lambda x, m, s=1: np.roll(x, -s, m)

    def staple(m):
        z = np.zeros(sh, complex)
        U = np.exp(1j * th)
        for n in range(4):
            if n == m: continue
            z += U[n] * sft(U[m], n) * sft(U[n], m).conj()
            a = sft(U[n], n, -1); z += a.conj() * sft(U[m], n, -1) * sft(sft(U[n], n, -1), m)
        return z

    ps = [2 * np.pi * q / L for q in (1, 2)]
    ph = [np.exp(1j * p * np.arange(L)) for p in ps]
    C = np.zeros((2, NT)); cnt = 0; blocks = []; plaq = 0
    for sw in range(therm + sweeps):
        for m in range(4):
            for q in (0, 1):
                z = staple(m); k = par == q
                a, g = np.abs(z[k]), np.angle(z[k])
                old = th[m][k]
                if sw % 4 == 3 or sw < 50:  # heat step: two Metropolis hits
                    for _ in range(3):
                        new = old + rng.uniform(-1.3, 1.3, old.shape)
                        acc = rng.random(old.shape) < np.exp(beta * a * (np.cos(new - g) - np.cos(old - g)))
                        old = np.where(acc, new, old)
                else:
                    old = 2 * g - old  # reflection keeps the price
                th[m][k] = (old + np.pi) % (2 * np.pi) - np.pi
        if sw >= therm:
            for i in (1, 2, 3):
                for j in (1, 2, 3):
                    if i == j: continue
                    B = np.sin(th[i] + sft(th[j], i) - sft(th[i], j) - th[j])
                    ax = tuple(x for x in (1, 2, 3) if x != i)
                    line = B.sum(axis=ax)  # (t, x_i)
                    for a, f in enumerate(ph):
                        o = line @ f
                        F = np.fft.fft(o); C[a] += np.fft.ifft(abs(F) ** 2).real / NT
            cnt += 1
            if cnt % (sweeps // 20) == 0:
                blocks.append(C / (sweeps // 20)); C = np.zeros((2, NT))
    return np.array(blocks)


def energy(c):
    """from C(1),C(2),C(3): cosh form around the half-way point"""
    from scipy.optimize import brentq
    out = []
    for t in (1, 2):
        r = c[t] / c[t + 1]
        g = lambda E: np.cosh(E * (NT / 2 - t)) / np.cosh(E * (NT / 2 - t - 1)) - r
        out.append(brentq(g, 1e-6, 20) if r > 1 and g(20) > 0 else float("nan"))
    return out


if __name__ == "__main__":
    b, s, n = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    t0 = time.time(); B = run(b, s, n)
    res = dict(beta=b, seed=s, sweeps=n, seconds=time.time() - t0, waves=[])
    for a, q in enumerate((1, 2)):
        m = B[:, a].mean(0); e = energy(m)
        jk = np.array([energy(np.delete(B[:, a], k, 0).mean(0)) for k in range(len(B))])
        err = np.sqrt((len(B) - 1) * np.var(jk, axis=0))
        res["waves"].append(dict(p=2 * np.pi * q / L, massless=float(2 * np.arcsinh(np.sin(np.pi * q / L))), energy=e, error=err.tolist()))
    json.dump(res, open(f"../data/toe_pass13165_light_{b}_{s}.json", "w"), indent=1); print(json.dumps(res))
