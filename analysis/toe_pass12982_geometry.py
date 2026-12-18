"""Pass 12982, parts 3 and 5: two make-or-break tests of the K3 geometry.  Rule fixed beforehand (as for magnetic flavour): the geometry is dropped unless P >= 0.02.
 (3) Family couplings of three localised families (mode a at the A2 point p_a of L; tau L at p_a + (1,1); tau^2 L at p_a + (2,2)).
     Z3 orbifold selection per coordinate: three points all equal (weight 1) or all different (weight eps); otherwise zero.  Y_ab = sum_c Y_abc h_c; eps1, eps2 and both Higgs directions free.
 (5) Flatness: the neutral triples T T T that multiply 27^3 carry the charge of W itself, so they also appear in W.  Vevs needed for a Yukawa must satisfy dW = 0 and D = 0.
     Solved numerically with random O(1) couplings for explicit consistent models; is the Yukawa combination f(T) nonzero on the solutions?"""
import itertools, json, math, os, io, contextlib
from collections import Counter, defaultdict
import numpy as np
from scipy.optimize import minimize
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}; src = open(os.path.join(ROOT, "analysis", "toe_pass12981_yukawa.py"), encoding="utf-8").read().split("rows = []\nfor s in (1, -1):")[0].replace("len(good_pairs) < 40", "len(good_pairs) < 6")
with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
store, idx, good_pairs, singlets, SH = (G[k] for k in ("store", "idx", "good_pairs", "singlets", "SH"))
C2 = np.linalg.inv(np.array([[-2., 1], [1, -2]])); PT = list(itertools.product(range(3), repeat=2)); conf = Counter()
def excess(k):
    d = np.array(k); out = []
    for p in PT:
        v = d[[idx[("A",) + p], idx[("B",) + p]]]; n = round(float(-v @ C2 @ v) * 3); out += [p] * ((n - (2 if n % 6 else 0)) // 6)
    return out
def kind(E):
    if len(E) != 3: return "one delocalised family"
    if len(set(E)) < 3: return "two families at one point"
    if any(sum(p[i] for p in E) % 3 for i in (0, 1)): return "triangle"
    d = ((E[1][0] - E[0][0]) % 3, (E[1][1] - E[0][1]) % 3); return "line along tau" if d in ((1, 1), (2, 2)) else "other line"
ex = {}
for k, *_ in store[10]: E = excess(k); t = kind(E); conf[t] += 1; ex.setdefault(t, E)
res["configurations"] = dict(conf); print("(3) positions of the three families:", dict(conf))
def Yabc(E, e1, e2):
    Y = np.zeros((3, 3, 3))
    for a, b, c in itertools.product(range(3), repeat=3):
        w = 1.
        for i, e in ((0, e1), (1, e2)):
            t = {(E[a][i]) % 3, (E[b][i] + 1) % 3, (E[c][i] + 2) % 3}; w *= 1. if len(t) == 1 else e if len(t) == 3 else 0.
        Y[a, b, c] = w
    return Y
T7 = np.array([1 / 290, 1 / 600, 1 / 50, 1 / 20, .225, .042, .0037])
def o7(Yu, Yd):
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd); V = np.abs(np.einsum("nji,njk->nik", Uu.conj(), Ud)); return np.stack([su[:, 1] / su[:, 0], su[:, 2] / su[:, 1], sd[:, 1] / sd[:, 0], sd[:, 2] / sd[:, 1], V[:, 2, 1], V[:, 1, 0], V[:, 2, 0]], -1)
rng = np.random.default_rng(1); n = 20000; res["flavour"] = {}
for t, E in ex.items():
    if len(E) != 3 or len(set(E)) < 3: continue
    Y0 = Yabc(E, 1., 1.); best = (0, None)
    for e1, e2 in itertools.product((1, .3, .1, .03, .01, .003), repeat=2):
        Y = Yabc(E, e1, e2)
        for lo in (-1, -3, -5):
            h = lambda: 10. ** rng.uniform(lo, 0, (n, 3)) * np.exp(1j * rng.uniform(0, 2 * np.pi, (n, 3))); o = o7(np.einsum("abc,nc->nab", Y, h()), np.einsum("abc,nc->nab", Y, h())); P = float(np.all(np.abs(np.log10(np.maximum(o, 1e-30) / T7)) < .5, -1).mean())
            if P >= best[0]: best = (P, dict(eps=(e1, e2), higgs_range_decades=-lo))
    res["flavour"][t] = dict(points=E, nonzero_entries=int((Y0 > 0).sum()), best_P=best[0], at=best[1]); print(f"    {t}: allowed couplings {int((Y0 > 0).sum())}/27; best P(7 quark observables) = {best[0]:.5f} at {best[1]}")
# --- (5)
res["flatness"] = []
for m, (k, q) in enumerate(good_pairs[:6]):
    A, Bb = singlets(k, q, SH[m % len(SH)][0], 1); w = list(A); st = {x: i for i, x in enumerate(w)}; N = len(w); L = np.array(w, float) / 6; tr = set()
    for i, j in itertools.combinations_with_replacement(range(N), 2):
        c = st.get(tuple(-np.array(w[i]) - np.array(w[j])));
        if c is not None: tr.add(tuple(sorted((i, j, c))))
    tr = np.array(sorted(tr)); r = np.random.default_rng(m); cz = lambda: (r.normal(size=len(tr)) + 1j * r.normal(size=len(tr))) / math.sqrt(2); a, b = cz(), cz(); sols = []
    I, Jj, K3 = tr.T
    def parts(t):
        F_ = np.zeros(N, complex); np.add.at(F_, I, a * t[Jj] * t[K3]); np.add.at(F_, Jj, a * t[I] * t[K3]); np.add.at(F_, K3, a * t[I] * t[Jj]); return F_, (np.abs(t) ** 2) @ L, (b * t[I] * t[Jj] * t[K3]).sum()
    def cost(x):
        nn = np.linalg.norm(x); y = x / nn; t = y[:N] + 1j * y[N:]; F_, D, _ = parts(t); v = (np.abs(F_) ** 2).sum() + (D ** 2).sum()
        g = np.zeros(N, complex); cF = F_.conj()                                         # d|F|^2/dt = sum conj(F_m) dF_m/dt
        for m1, m2, m3 in ((I, Jj, K3), (I, K3, Jj), (Jj, I, K3), (Jj, K3, I), (K3, I, Jj), (K3, Jj, I)): np.add.at(g, m2, cF[m1] * a * t[m3])
        gr = 2 * g.conj() + 4 * t * (L @ D); gx = np.concatenate([gr.real, gr.imag]); return v, (gx - y * (gx @ y)) / nn
    x0 = r.normal(size=2 * N); e0 = r.normal(size=2 * N); num = (cost(x0 + 1e-6 * e0)[0] - cost(x0 - 1e-6 * e0)[0]) / 2e-6; assert abs(num - cost(x0)[1] @ e0) < 1e-6 * max(1, abs(num)) + 1e-7
    for s in range(12):
        z = minimize(cost, r.normal(size=2 * N), jac=True, method="L-BFGS-B", options=dict(maxiter=20000, maxfun=40000, ftol=1e-18, gtol=1e-12)); y = z.x / np.linalg.norm(z.x); t = y[:N] + 1j * y[N:]; F_, D, f = parts(t); sols.append((float(z.fun), float(abs(f)), int((np.abs(t) > 1e-2).sum())))
    good = [x for x in sols if x[0] < 1e-9]; rec = dict(singlets=N, triples=len(tr), best_cost=min(x[0] for x in sols), n_flat=len(good), yukawa_on_flat=[x[1] for x in good][:8], fields_on=[x[2] for x in good][:8]); res["flatness"].append(rec); print("(5) model", m, {k_: (v if not isinstance(v, float) else f"{v:.1e}") for k_, v in rec.items()}, flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12982_geometry.json"), "w"), indent=1, default=str)
