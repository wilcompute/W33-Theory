"""Pass 13117e: a two-photon test.  Photon C (clock) and photon S (n qubits in one photon: polarisation, path, time bin)
share Psi = sum sqrt(w_i)|i>|E_i>.  A clock = a choice of phases for |i>.  For a product state q with weights b the best
clock gives overlap (sum sqrt(w_i b_i))^2.  Beginnings are peaks of height 1.  Two qubits (4 levels): several expected.
Three qubits (8 levels): exactly one (theorem 13116).  Pairs needed to tell the best rival peak from 1 at 5 sigma,
with white noise (visibility v), conditional on one of D clock outcomes, only the projection onto q being recorded."""
import json, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares, minimize
from toe_pass13115_beginning import product
from toe_pass13116_weights import chain


def peaks(job):
    N, seed, starts = job; E, V, rng = chain(N, seed); D = 2**N; p = product(rng.uniform(0, np.pi, 2 * N))[0]; w = abs(V @ p)**2; s = np.sqrt(w); top = []
    def f(x): q, d = product(x); a = V @ q; m = abs(a) + 1e-12; return -(s @ m), -((s / m * a.conj()) @ (V @ d)).real
    for _ in range(starts):
        r = minimize(f, rng.uniform(0, np.pi, 2 * N), jac=True, method="L-BFGS-B", options=dict(maxiter=600, ftol=1e-14, gtol=1e-9)); q = product(r.x)[0]
        if all(abs(np.vdot(q, t))**2 < 1 - 1e-4 for _, t, _x in top): top.append((r.fun**2, q, r.x))
    top.sort(key=lambda t: -t[0]); full = []; rest = []
    for g, q, x in top:                                # a peak is a beginning only if its weights can be made equal to rounding
        if g > 1 - 1e-4:
            r = least_squares(lambda z: D**.5 * (abs(V @ product(z)[0])**2 - w), x, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400); u = product(r.x)[0]
            if r.cost < 1e-24:
                if all(abs(np.vdot(u, t[1]))**2 < 1 - 1e-6 for t in full): full.append((1., u))
                continue
        rest.append(g)
    return dict(qubits=N, seed=seed, beginnings=len(full), original_found=any(abs(np.vdot(t[1], p))**2 > 1 - 1e-5 for t in full), best_rival=float(rest[0]) if rest else None, smallest_weight=float(w.min()))


def pairs(g, D, v): a = v + (1 - v) / D; b = v * g + (1 - v) / D; return D * (5 * (np.sqrt(a * (1 - a)) + np.sqrt(b * (1 - b))) / (a - b))**2


if __name__ == "__main__":
    with Pool(5) as p: R = p.map(peaks, [(N, s, n) for N, n, m in ((5, 60, 12), (4, 100, 20), (3, 150, 30), (2, 60, 10)) for s in range(m)], chunksize=2)
    out = dict(runs=R)
    for N in (2, 3, 4, 5): q = [r for r in R if r["qubits"] == N]; out[f"{N} qubits"] = dict(beginnings=sorted(r["beginnings"] for r in q), original_found=sum(r["original_found"] for r in q), rival_median=float(np.median([r["best_rival"] or 0 for r in q])), rival_lowest=float(min(r["best_rival"] or 0 for r in q)))
    for N in (3, 4, 5):
        k = min((r for r in R if r["qubits"] == N and r["beginnings"] == 1 and r["original_found"]), key=lambda r: r["best_rival"]); out[f"best law, {N} qubits"] = dict(seed=k["seed"], best_rival=k["best_rival"], pairs_needed={str(v): float(pairs(k["best_rival"], 2**N, v)) for v in (.99, .95, .9, .8)})
    json.dump(out, open("data/toe_pass13117_photon.json", "w"), indent=1); [print(k, v) for k, v in out.items() if k != "runs"]
