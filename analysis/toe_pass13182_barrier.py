"""Pass 13182 E2: why does a flat slab stay when all E6 links are free?  13180/13181: a turn S of E6 carries left into mirror, so walls with S on their links cost nothing.
 start the links on the two walls of a slab (8 or 16 x 2 x 2 points, periodic; walls 4 or 8 apart) at S^s, s from 0 (no turn) to 1 (full turn), then slide downhill.  noise .02 on all links."""
import json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.linalg import expm
import toe_pass13182_ball as B
F, L, Wl = B.F, B.L, B.Wl
def run(a):
    s, M2, t, seed, n, links, l = a; sh = (l, 2, 2); r = np.random.default_rng(seed); A, C = (Wl.state(L.e[8], L.e[k]) for k in (7, 5)); q = np.arange(l); w = l // 4; ins = (q >= w) & (q < 3 * w); X = np.broadcast_to(np.where(ins[:, None, None, None, None], C, A), sh + (27, 3)).copy(); nm = lambda X: X / np.sqrt((abs(X) ** 2).sum((-1, -2), keepdims=True)); X = nm(X + .01 * (r.normal(size=X.shape) + 1j * r.normal(size=X.shape)))
    S = expm(s * np.einsum("a,aij->ij", t, F.ALL)).astype(np.complex64); X = X.astype(np.complex64); G = (F.ALL if links == "E6" else F.IN).astype(np.complex64); g = len(G); U = [B.turn((r.normal(size=sh + (g,)) * .02).astype(np.float32), G, 1.) for _ in range(3)]; U[0][w - 1] = S.conj().T @ U[0][w - 1]; U[0][3 * w - 1] = S @ U[0][3 * w - 1]; h = .12; e = [B.energy(X, U, M2)["total"]]
    for k in range(n):
        gx, c = B.slopes(X, U, M2, G); X = nm(X - h * gx / 2); U = [B.turn(c[i], G, h) @ U[i] for i in range(3)]
        if k % 25 == 24: e.append(B.energy(X, U, M2)["total"])
        if e[-1] < 5e-3: break
    return dict(length=l, links=links, turned=s, M2=M2, seed=seed, energy=[float(x) for x in e], end=float(e[-1]), steps=k + 1)
if __name__ == "__main__":
    t = F.swap_turn(); print("misfit", t.fun); J = [(s, 0., t.x, 0, 300, "E6", 8) for s in (0., .2, .3, .4, .5, .7, 1.)] + [(0., 0., t.x, 1, 600, "E6", 8), (0., 0., t.x, 0, 600, "SU3", 8), (0., 0., t.x, 1, 600, "SU3", 8)] + [(s, .1, t.x, 0, 300, "E6", 8) for s in (.5, 1.)] + [(s, 0., t.x, k, 900, g, 16) for s, k, g in ((0., 0, "E6"), (0., 1, "E6"), (0., 0, "SU3"), (0., 1, "SU3"), (.5, 0, "E6"), (1., 0, "E6"))]
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(run, J))
    for z in R: print(z["length"], z["links"], z["turned"], z["M2"], z["seed"], np.round(z["energy"][:3], 2), round(z["end"], 3), z["steps"])
    json.dump(R, open("../data/toe_pass13182_barrier.json", "w"), indent=1)
