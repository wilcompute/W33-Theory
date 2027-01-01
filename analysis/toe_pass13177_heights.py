"""Pass 13177 D: an energy of the heights' own.  X_(family,left,right) = 27 complex numbers of fixed size = state of THREE three-level systems.
 Simplest energy blind to all turns: fourth order has, besides size^4, exactly three terms = the purities P_F, P_L, P_R of the three parts.   V = a P_L + b P_R + c P_F + g * (carriers' sea, 13176).
 Law left (generators, colour included): 12 = ours.   scan of all directions (a,b,c); every minimum with all 54 numbers free."""
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13176_sea as S
mp = S.maps(S.own); SIZE = .6
def val(v, co, g):
    a, b, c = co; X = (v[:27] + 1j * v[27:]).reshape(3, 3, 3); n = np.linalg.norm(X); X = X / n; rL = np.einsum("pab,pcb->ac", X, X.conj()); rR = np.einsum("pab,pac->bc", X, X.conj()); rF = np.einsum("pab,qab->pq", X, X.conj()); V = a * np.vdot(rL, rL).real + b * np.vdot(rR, rR).real + c * np.vdot(rF, rF).real
    G = 4 * (a * np.einsum("ac,pcb->pab", rL, X) + b * np.einsum("bc,pac->pab", rR, X) + c * np.einsum("pq,qab->pab", rF, X)); G = (G - X * np.vdot(X, G).real) / n; W = np.concatenate([G.real.ravel(), G.imag.ravel()])
    if g: e, d = S.value(v, mp, SIZE, 0); V += g * e; W = W + g * d
    return V, W
def pur(X): return [round(float(np.vdot(r, r).real), 3) for r in (np.einsum("pab,pcb->ac", X, X.conj()), np.einsum("pab,pac->bc", X, X.conj()), np.einsum("pab,qab->pq", X, X.conj()))]
def job(q):
    co, g, seed = q; r = np.random.default_rng(seed); best = None
    for _ in range(8):
        o = minimize(val, r.normal(size=54), args=(co, g), jac=True, method="L-BFGS-B", options=dict(maxiter=800, ftol=1e-14, gtol=1e-8))
        if best is None or o.fun < best.fun - 1e-10: best = o
    X = (best.x[:27] + 1j * best.x[27:]).reshape(3, 3, 3); X /= np.linalg.norm(X); s = np.linalg.svd(S.car_np(X), compute_uv=False); return dict(co=list(map(float, co)), g=g, left=int((s < 5e-3 * s[0]).sum()) + 8, purities=pur(X))
if __name__ == "__main__":
    r = np.random.default_rng(0); d = r.normal(size=(40, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; v = r.normal(size=54); G = val(v, d[0], 1.)[1]; e = 1e-5; print("gradient", abs(G - [(val(v + e * z, d[0], 1.)[0] - val(v - e * z, d[0], 1.)[0]) / 2 / e for z in np.eye(54)]).max())
    with ProcessPoolExecutor(5) as ex: out = list(ex.map(job, [(tuple(x), g, 1) for g in (0, 1., 10., 40.) for x in d], chunksize=4))
    for g in (0, 1., 10., 40.): print("carriers x", g, Counter(o["left"] for o in out if o["g"] == g), "purities of ours:", Counter(tuple(o["purities"]) for o in out if o["g"] == g and o["left"] == 12).most_common(4), [np.round(o["co"], 2).tolist() for o in out if o["g"] == g and o["left"] == 12][:4])
    json.dump(out, open("../data/toe_pass13177_heights.json", "w"), indent=1)
