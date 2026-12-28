"""Pass 13119d: the slowest start on lattices, and the rule for the weights.
Theorem 2 of the Life paper (13118) is about laws in which every link has its own strengths.  If all links carry the SAME J, put
the same arrow everywhere: all conditions become the single equation u^T J u = 0, degree 4 on the conic, so 4 quiet beginnings on
ANY network (only the symmetric part of J counts, so the direction of a link does not matter).
 a) check by exact evolution: triangle, cube 2x2x2, all-to-all: records ~ t^4 for the same law, ~ t^2 for unequal links.
 b) lattices with links J0 + d*noise: slowest start / typical, against d and dimension.
 c) one J per direction (same everywhere): slowest start.
 d) do the four differ at order t^4 (with a common field)?  Would 'quietest beginning' pick one?"""
import itertools, json, sys, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from scipy.linalg import expm
P = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def rat(t): t = np.asarray(t, complex); return np.stack([1 - t * t, 1j * (1 + t * t), 2 * t], -1)


def four(J):
    """roots of u^T J u = 0"""
    p = [np.poly1d([-1, 0, 1]), np.poly1d([1j, 0, 1j]), np.poly1d([2, 0])]; return sum((p[a] * complex(J[a, b]) * p[b] for a in range(3) for b in range(3)), np.poly1d([0])).roots


def arrow(t): u = rat(t); n = np.cross(u.real, u.imag); return n / np.linalg.norm(n)


def ham(N, links, Js, h):
    H = np.zeros((2**N,) * 2, complex)
    def op(k, a): return np.kron(np.kron(np.eye(2**k), P[a]), np.eye(2**(N - k - 1)))
    O = [[op(k, a) for a in range(3)] for k in range(N)]
    for (k, l), J in zip(links, Js):
        for a in range(3):
            B = sum(J[a, b] * O[l][b] for b in range(3)); H += O[k][a] @ B
    for k in range(N): H += sum(h[a] * O[k][a] for a in range(3))
    return H


def mixed(v, N): return float(np.mean([1 - np.sum(abs((m := np.moveaxis(v.reshape((2,) * N), k, 0).reshape(2, -1)) @ m.conj().T)**2) for k in range(N)]))


def grow(H, n, N, ts=(1e-2, 2e-2)):
    w, V = np.linalg.eigh(H); a = np.linalg.eigh(np.einsum("a,aij->ij", n, P))[1][:, 1]; v = np.ones(1)
    for _ in range(N): v = np.kron(v, a)
    c = V.conj().T @ v; m = [mixed(V @ (np.exp(-1j * w * t) * c), N) for t in ts]; return m, float(np.log(m[1] / m[0]) / np.log(ts[1] / ts[0]))


def small(j):
    name, N, links, seed = j; r = np.random.default_rng([N, len(links), seed]); J = r.normal(size=(3, 3)); h = r.normal(size=3); H = ham(N, links, [J] * len(links), h); H2 = ham(N, links, [J + .3 * r.normal(size=(3, 3)) for _ in links], h); out = dict(network=name, sites=N, links=len(links), seed=seed, same=[], unequal=[], t4=[])
    for t in four(J): n = arrow(t); m, e = grow(H, n, N); out["same"].append(e); out["t4"].append(m[0] / 1e-8); out["unequal"].append(grow(H2, n, N)[1])
    return out


def lattice(j):
    kind, dims, d, seed = j; S = list(itertools.product(*map(range, dims))); I = {s: i for i, s in enumerate(S)}; D = len(dims)
    links = [(I[s], I[tuple((c + (a == i)) % dims[i] for i, c in enumerate(s))], a) for s in S for a in range(D)]; K, L, A = np.array(links).T; r = np.random.default_rng([len(S), D, seed]); J0 = r.normal(size=(3, 3)); Jd = r.normal(size=(D, 3, 3))
    J = Jd[A] if kind == "direction" else (r.normal(size=(len(links), 3, 3)) if kind == "random" else J0 + d * r.normal(size=(len(links), 3, 3))); N = len(S)
    def f(x, grad=True):
        a, b = x.reshape(-1, 2).T; ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b); o = 0 * a
        u = np.array([ca * cb - 1j * sb, ca * sb + 1j * cb, -sa + 0j]).T; ua = np.array([-sa * cb, -sa * sb, -ca]).T; ub = np.array([-ca * sb - 1j * cb, ca * cb - 1j * sb, o]).T
        l = np.einsum("kab,kb->ka", J, u[L]); q = np.einsum("ka,kab->kb", u[K], J); z = (u[K] * l).sum(1); g = np.zeros((N, 2))
        for i, du in enumerate((ua, ub)): np.add.at(g[:, i], K, 2 * (z.conj() * (du[K] * l).sum(1)).real); np.add.at(g[:, i], L, 2 * (z.conj() * (du[L] * q).sum(1)).real)
        return (abs(z)**2).sum() / len(links), g.ravel() / len(links)
    def rnd(): return np.stack([np.arccos(r.uniform(-1, 1, N)), r.uniform(0, 2 * np.pi, N)], 1).ravel()
    typ = np.mean([f(rnd())[0] for _ in range(100)]); X = [rnd() for _ in range(12)]
    if kind == "near":
        for t in four(J0): n = arrow(t); X.append(np.tile([np.arccos(n[2]), np.arctan2(n[1], n[0])], N))
    B = [minimize(f, x, jac=True, method="L-BFGS-B", options=dict(maxiter=3000, maxfun=4000, ftol=1e-15, gtol=1e-10)).fun for x in X]
    return dict(kind=kind, dims=dims, noise=d, seed=seed, slowest_over_typical=float(min(B) / typ), random_starts_best=float(min(B[:12]) / typ))


if __name__ == "__main__":
    cube = [(a, a | 1 << i) for a in range(8) for i in range(3) if not a >> i & 1]
    SJ = [(n, N, l, s) for n, N, l in (("triangle", 3, [(0, 1), (1, 2), (0, 2)]), ("all-to-all 5", 5, list(itertools.combinations(range(5), 2))), ("cube", 8, cube)) for s in (1, 2, 3)]
    LJ = [("random", d, 1, s) for d in ((64,), (8, 8), (4, 4, 4), (4, 4, 4, 4), (12, 12), (6, 6, 6)) for s in (1, 2, 3)] + [("near", (4, 4, 4), e, s) for e in (0., .01, .03, .1, .3) for s in (1, 2, 3)] + [("direction", d, 0, s) for d in ((8, 8), (4, 4, 4)) for s in (1, 2, 3)]
    with Pool(6) as p: A = p.map(small, SJ, chunksize=1); B = p.map(lattice, LJ, chunksize=1)
    json.dump(dict(small=A, lattices=B), open("data/toe_pass13119_quiet.json", "w"), indent=1)
    for x in A: print(x["network"], x["seed"], "exponents same", np.round(x["same"], 3), "unequal", np.round(x["unequal"], 2), "t4", np.round(x["t4"], 1))
    for x in B: print(*x.values())
