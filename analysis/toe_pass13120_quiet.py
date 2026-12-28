"""Pass 13120d,e: is the quietest beginning unique?  And how alike must the links be?
 a) one oriented law J on every link + one field h: collect all quiet beginnings from random starts, compare the size of the first records (t^4).
 b) links J_kl = c_kl J with arbitrary strengths c: still quiet (u^T J u = 0 does not see c).  Exact evolution on the cube.
 c) one law per direction, J_a = J0 + d K_a, on a periodic 4x4x4 block: slowest start against d."""
import itertools, json, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares, minimize
from toe_pass13119_quiet import P, arrow, four, ham, mixed
CUBE = [(a, a | 1 << i) for a in range(8) for i in range(3) if not a >> i & 1]
NET = {"triangle": (3, [(0, 1), (1, 2), (2, 0)]), "ring of 4": (4, [(0, 1), (1, 2), (2, 3), (3, 0)]), "ring of 5": (5, [(k, (k + 1) % 5) for k in range(5)]), "all linked, 4": (4, list(itertools.combinations(range(4), 2))), "cube": (8, CUBE)}


def fr(x):
    a, b = x.reshape(-1, 2).T; ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b); return np.array([sa * cb, sa * sb, ca]).T, np.array([ca * cb - 1j * sb, ca * sb + 1j * cb, -sa + 0j]).T


def first(eig, n, N, t=1e-2):
    w, V = eig; v = np.ones(1)
    for k in range(N): v = np.kron(v, np.linalg.eigh(np.einsum("a,aij->ij", n[k], P))[1][:, 1])
    c = V.conj().T @ v; m = [mixed(V @ (np.exp(-1j * w * s) * c), N) for s in (t, 2 * t)]; return m[0] / t**4, float(np.log2(m[1] / m[0]))


def many(j):
    name, seed, sym = j; N, links = NET[name]; r = np.random.default_rng([N, len(links), seed, sym]); J = r.normal(size=(3, 3)); J = (J + J.T) / 2 if sym else J; h = r.normal(size=3); K, L = np.array(links).T; E = np.linalg.eigh(ham(N, links, [J] * len(links), h)); sol = []
    def f(x): u = fr(x)[1]; z = np.einsum("ka,ab,kb->k", u[K], J, u[L]); return np.concatenate([z.real, z.imag])
    for _ in range(150 if name == "cube" else 400):
        s = least_squares(f, np.stack([np.arccos(r.uniform(-1, 1, N)), r.uniform(0, 2 * np.pi, N)], 1).ravel(), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=200)
        if s.cost < 1e-22: 
            n = fr(s.x)[0]
            if all(abs(n - q).max() > 1e-5 for q in sol): sol.append(n)
    un = [np.tile(arrow(t), (N, 1)) for t in four(J)]; A = sorted(first(E, n, N)[0] for n in un); B = [(first(E, n, N), float(abs(n - n[0]).max())) for n in sol]; B = [(m, e, s) for (m, e), s in B if s > 1e-4]; b = min(B, default=(None,) * 3)
    return dict(network=name, seed=seed, symmetric=sym, found=len(sol), uniform=[float(a) for a in A], other_quietest=b[0], other_exponent=b[1], others=len(B))


def strengths(seed):
    r = np.random.default_rng([77, seed]); J = r.normal(size=(3, 3)); c = r.normal(size=12) * 2; E = np.linalg.eigh(ham(8, CUBE, [x * J for x in c], r.normal(size=3))); return dict(seed=seed, strengths=c.tolist(), exponents=[first(E, np.tile(arrow(t), (8, 1)), 8, 5e-3)[1] for t in four(J)])


def direction(j):
    d, seed = j; S = list(itertools.product(range(4), repeat=3)); I = {s: i for i, s in enumerate(S)}; links = [(I[s], I[tuple((c + (a == i)) % 4 for i, c in enumerate(s))], a) for s in S for a in range(3)]; K, L, A = np.array(links).T; r = np.random.default_rng([5, seed]); J0 = r.normal(size=(3, 3)); J = J0 + d * r.normal(size=(3, 3, 3))
    def F(x, J, K, L, N):
        u = fr(x)[1]; z = np.einsum("kab,ka,kb->k", J, u[K], u[L]); return (abs(z)**2).mean()
    one = np.arange(3) * 0; X = [np.array([np.arccos((n := arrow(t))[2]), np.arctan2(n[1], n[0])]) for t in four(J0)]; best = min(minimize(F, x, args=(J, one, one, 1), method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-16)).fun for x in X)
    typ = np.mean([F(np.stack([np.arccos(r.uniform(-1, 1, 64)), r.uniform(0, 2 * np.pi, 64)], 1).ravel(), J[A], K, L, 64) for _ in range(100)]); return dict(difference=d, seed=seed, uniform_slowest_over_typical=float(best / typ))


if __name__ == "__main__":
    with Pool(4) as p: A = p.map(many, [(n, s, y) for n in ("cube", "ring of 5", "all linked, 4", "ring of 4", "triangle") for y in (False, True) for s in (1, 2, 3)], chunksize=1); B = p.map(strengths, range(1, 6)); C = p.map(direction, [(d, s) for d in (.01, .03, .1, .3, 1.) for s in (1, 2, 3, 4, 5)])
    json.dump(dict(all_quiet=A, strengths=B, direction=C), open("data/toe_pass13120_quiet.json", "w"), indent=1)
    for a in A: print(a["network"], "sym" if a["symmetric"] else "gen", a["seed"], "found", a["found"], "non-uniform", a["others"], "| uniform", [f"{x:.3g}" for x in a["uniform"]], "| best other", a["other_quietest"] and f'{a["other_quietest"]:.3g}', a["other_exponent"] and round(a["other_exponent"], 2))
    print([np.round(b["exponents"], 2).tolist() for b in B]); [print(d, [f'{c["uniform_slowest_over_typical"]:.2g}' for c in C if c["difference"] == d]) for d in (.01, .03, .1, .3, 1.)]
