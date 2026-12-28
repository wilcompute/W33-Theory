"""Pass 13116b: what could set the weights?  Neighbour-only chains, generic couplings.

(1) Lists that hold a beginning are rare: distance of random / thermal lists from the nearest product state,
    with a real beginning as positive control.
(2) Selection rule 'longest history': product state with the largest number of energy levels in play,
    D_eff = 1/sum w^2.  How many different best states are there, and how large is D_eff/D?
(3) Check of the attach-a-site lemma: weak link to a site without its own law gives w_{i,+-} = a_i * b_{i,+-}.
"""
import json, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares, minimize
from toe_pass13115_beginning import SIG, op, product
from toe_pass13115_parts import gens


def chain(N, seed):
    rng = np.random.default_rng([13116, N, seed]); G = gens(N); H = np.tensordot(rng.normal(size=len(G)), G, 1); E, U = np.linalg.eigh(H)
    return E, U.conj().T, rng


def longest(job):
    N, seed, starts = job; E, V, rng = chain(N, seed); D = 2**N; got = []
    def f(x):
        p, d = product(x); a = V @ p; w = abs(a)**2; s = (w**2).sum()
        return np.log(s * D), 4 * ((w * a.conj()) @ (V @ d)).real / s
    typ = [np.exp(-f(rng.uniform(0, np.pi, 2 * N))[0]) for _ in range(300)]
    for _ in range(starts):
        r = minimize(f, rng.uniform(0, np.pi, 2 * N), jac=True, method="BFGS", options=dict(gtol=1e-8, maxiter=2000)); got.append((np.exp(-r.fun), product(r.x)[0]))
    got.sort(key=lambda t: -t[0]); kinds = []
    for v, p in got:
        if all(abs(np.vdot(p, q))**2 < 1 - 1e-5 for _, q in kinds): kinds.append((v, p))
    b = kinds[0]; w = abs(V @ b[1])**2
    return dict(N=N, seed=seed, starts=starts, typical=float(np.mean(typ)), best=float(b[0]), second=float(kinds[1][0]) if len(kinds) > 1 else None, times_best_found=sum(v > b[0] * (1 - 1e-7) for v, _ in got), local_optima=len(kinds), energy_over_width=float((w @ E - E.mean()) / E.std()))


def nearest(job):
    N, seed, kind, starts = job; E, V, rng = chain(N, seed); D = 2**N
    if kind == "beginning": w = abs(V @ product(rng.uniform(0, np.pi, 2 * N))[0])**2
    elif kind == "random list": w = rng.exponential(size=D)
    else: w = np.exp(-rng.uniform(0.1, 0.6) * (E - E.mean()) / E.std())
    w = w / w.sum(); best = 9.
    def fun(x): return np.sqrt(D) * 0 + D**.5 * (abs(V @ product(x)[0])**2 - w)
    def jac(x): v, d = product(x); return 2 * D**.5 * ((V @ v).conj()[:, None] * (V @ d)).real
    for _ in range(starts):
        r = least_squares(fun, rng.uniform(0, np.pi, 2 * N), jac=jac, max_nfev=200); best = min(best, float(abs(abs(V @ product(r.x)[0])**2 - w).sum() / 2))
    return dict(N=N, seed=seed, list=kind, distance=best)          # total-variation distance


def attach(N=3, seed=1):
    rng = np.random.default_rng(seed); G = gens(N); H = np.tensordot(rng.normal(size=len(G)), G, 1); E, U = np.linalg.eigh(H); J = rng.normal(size=(3, 3)); x = rng.uniform(0, 1.5, 2 * N + 2)
    A = product(x[:2 * N])[0]; b = product(x[2 * N:])[0]; a = abs(U.conj().T @ A)**2
    big = np.kron(H, np.eye(2)); L = sum(J[i, j] * op(N + 1, {N - 1: SIG[i], N: SIG[j]}) for i in range(3) for j in range(3)); s = [op(N, {N - 1: q}) for q in SIG]; err = []
    for eps in (1e-2, 1e-3, 1e-4):
        w = abs(np.linalg.eigh(big + eps * L)[1].conj().T @ np.kron(A, b))**2; pred = []
        for i in range(2**N):
            n = J.T @ np.array([(U[:, i].conj() @ q @ U[:, i]).real for q in s]); n /= np.linalg.norm(n); m = np.array([(b.conj() @ q @ b).real for q in SIG]); pred += [a[i] * (1 - n @ m) / 2, a[i] * (1 + n @ m) / 2]
        err.append(float(abs(w - pred).max()))
    return err


if __name__ == "__main__":
    A = [(N, s, n) for N, n in ((3, 60), (4, 80), (5, 100), (6, 100), (7, 60), (8, 24)) for s in range(4)]; B = [(N, s, k, 40) for N in (4, 5, 6) for s in range(3) for k in ("beginning", "random list", "thermal list")]
    with Pool(5) as p: r = p.map_async(longest, A[::-1], chunksize=1); q = p.map_async(nearest, B[::-1], chunksize=1); r, q = r.get()[::-1], q.get()[::-1]
    e = attach(); json.dump(dict(longest=r, nearest=q, attach_error=dict(zip(("1e-2", "1e-3", "1e-4"), e))), open("data/toe_pass13116_weights.json", "w"), indent=1, default=int); [print(*x.values()) for x in r + q]; print(e)
