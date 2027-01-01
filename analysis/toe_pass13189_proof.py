"""Pass 13189 A: the counting rule.  V(t) = u sum_78 g(r.t) + q sum_27 g(w.t), g(x) = sum_k cos(kx)/k^5 (all walks).  t0 = turn to three SU(3).
 (1) curvature at t0 in units of 2 zeta(3): u - 5q/6 on two SU(3), u + 4q/3 on the third.  (2) the true threshold: where another turn reaches the same energy.
 (3) certificate: branch and bound over the whole cell of distinct turns (a simplex with 7 corners) at two values of q/u; V is linear in (u, q), so both together prove all values between."""
import itertools, json, sys, time
import numba
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import brentq, minimize
import toe_pass13186_full as F
s = np.sqrt(2 / (F.ROOT[0] @ F.ROOT[0])); R, W = F.ROOT * s, F.W27 * s; A = np.r_[R, W]
X = np.linspace(0, np.pi, 20001); k = np.arange(1, 3001)[:, None]; tab = lambda f, p: sum(f(j * X) / j ** p for j in range(1, 3001)); T5, T4, T3 = tab(np.cos, 5), tab(np.sin, 4), tab(np.cos, 3)
def fold(x): y = np.abs((x + np.pi) % (2 * np.pi) - np.pi); return y
g = lambda x: np.interp(fold(x), X, T5); g2 = lambda x: np.interp(fold(x), X, T3)
def g1(x): z = (x + np.pi) % (2 * np.pi) - np.pi; return np.sign(z) * np.interp(abs(z), X, T4)
GAPS = (0., .3, .6, .9, 1., 1.02, 1.04, 1.06, 1.08, 1.1, 1.15, 1.2)
def corners():
    h = np.random.default_rng(0).normal(size=6); P = R[R @ h > 0]; S = np.array([p for p in P if not any(np.allclose(p, a + b) for a, b in itertools.combinations(P, 2))]); top = P[np.argmax(P @ h)]; w = np.linalg.inv(S).T; m = np.rint(w @ top); return np.r_[np.zeros((1, 6)), 2 * np.pi * (w.T / m).T.reshape(6, 6)] if 0 else np.r_[np.zeros((1, 6)), np.array([2 * np.pi * np.linalg.inv(S)[:, i] / np.rint(np.linalg.solve(S.T, top))[i] for i in range(6)])], np.rint(np.linalg.solve(S.T, top))
def V(t, c): return 6 * c[0] * T5[0] + g(t @ A.T) @ c
def coef(u, q): return np.r_[np.full(72, float(u)), np.full(27, float(q))]
def best(c, n=60, seed=0):
    r = np.random.default_rng(seed); O = [minimize(lambda t: (V(t, c), -(g1(A @ t) * c) @ A), r.uniform(-9, 9, 6), jac=True, method="BFGS") for _ in range(n)]; return min(O, key=lambda o: o.fun)
@numba.njit(cache=False, fastmath=False)
def tl(T, x):                                                             # table, linear between 20001 points
    y = x % (2 * np.pi); y = 2 * np.pi - y if y > np.pi else y; f = y / np.pi * 20000; i = min(int(f), 19999); return T[i] + (f - i) * (T[i + 1] - T[i])
@numba.njit
def run(S0, A, c, t0, E0, base, T5, T4, T3, limit, margin):
    n, w = 6, len(A); st = np.empty((4000, 7, 6)); st[0] = S0; top = 1; done = 0; p0 = A @ t0; worst = 1e9
    while top:
        if done > limit: return done, False
        top -= 1; N = st[top].copy(); done += 1; x = np.zeros(6)
        for i in range(7): x += N[i] / 7
        lb = np.zeros(7); v = base; a = A @ x; H = np.zeros((6, 6)); con = True
        for k in range(w):
            r = 0.
            e = np.zeros(7)
            for i in range(7):
                for d in range(6): e[i] += A[k, d] * (N[i, d] - x[d])
                r = max(r, abs(e[i]))
            y = a[k] % (2 * np.pi); neg = y > np.pi; y = 2 * np.pi - y if neg else y; v += c[k] * tl(T5, a[k]); s1 = tl(T4, a[k]) * (-1. if neg else 1.); up = max(tl(T3, max(y - r, 0.)), 0.)
            for i in range(7): lb[i] += -c[k] * s1 * e[i] - .5 * c[k] * up * e[i] ** 2
            lo, hi = min(a[k] - r, p0[k]), max(a[k] + r, p0[k]); m, h = (lo + hi) / 2, (hi - lo) / 2
            if h > 1.5: con = False
            if con:
                y = m % (2 * np.pi); y = 2 * np.pi - y if y > np.pi else y; g = -c[k] * tl(T3, max(y - h, 0.))
                for d in range(6):
                    for f in range(6): H[d, f] += g * A[k, d] * A[k, f]
        if v + lb.min() > E0 + margin: continue
        if con:                                                           # positive pivots: convex between here and t0
            ok = True
            for d in range(6):
                if H[d, d] < 1e-7: ok = False; break
                for f in range(d + 1, 6):
                    q = H[f, d] / H[d, d]
                    for z in range(6): H[f, z] -= q * H[d, z]
            if ok: continue
        b, bi, bj = -1., 0, 0
        for i in range(7):
            for j in range(i):
                q = ((N[i] - N[j]) ** 2).sum()
                if q > b: b, bi, bj = q, i, j
        M = (N[bi] + N[bj]) / 2; st[top] = N; st[top, bi] = M; st[top + 1] = N; st[top + 1, bj] = M; top += 2
    return done, True
def part(z):
    S0, u, q, limit = z; C, m = corners(); t0 = C[1 + int(np.argmax(m))]; c = coef(u, q); return run(S0, A, c, t0, float(V(t0, c)), 6 * u * T5[0], T5, T4, T3, limit, 1e-7)
def cells(d):
    S = corners()[0][None]; P = np.array(list(itertools.combinations(range(7), 2)))
    for _ in range(d): L = ((S[:, P[:, 0]] - S[:, P[:, 1]]) ** 2).sum(2).argmax(1); i, j = P[L, 0], P[L, 1]; n = np.arange(len(S)); M = (S[n, i] + S[n, j]) / 2; X1, X2 = S.copy(), S.copy(); X1[n, i] = M; X2[n, j] = M; S = np.r_[X1, X2]
    return S
def certify(ex, u, q, limit): S = cells(9); r = list(ex.map(part, [(s, u, q, limit) for s in S], chunksize=4)); return dict(u=u, q=q, proved=all(b for _, b in r), checked=int(sum(a for a, _ in r)), parts_open=sum(not b for _, b in r), parts=len(r))
if __name__ == "__main__":
    C, m = corners(); t0 = C[1 + int(np.argmax(m))]; H = lambda u, q: np.linalg.eigvalsh(-(A.T * g2(A @ t0) * coef(u, q)) @ A) / (2 * T3[0]); o = dict(marks=m.tolist(), curvature_u=H(1, 0).round(5).tolist(), curvature_q=H(0, 1).round(5).tolist())
    def gap(q): c = coef(1, q); return best(c).fun - float(V(t0, c)) + 1e-7
    qs = [.9, .95, 1., 1.02, 1.05, 1.1]; gg = [gap(q) for q in qs]; print(list(zip(qs, np.round(gg, 6)))); lo = max(q for q, z in zip(qs, gg) if z > 0); hi = min(q for q, z in zip(qs, gg) if z <= 0)
    for _ in range(12): mid = (lo + hi) / 2; lo, hi = (mid, hi) if gap(mid) > 0 else (lo, mid)
    b = best(coef(1, hi)); un = int(6 + (fold(R @ b.x) < 1e-2).sum()); o.update(threshold_q_over_u=hi, rival_forces=un, rival_distance_of_light=int((fold(W @ b.x) < 1e-2).sum())); print(o); sys.stdout.flush()
    o["gaps"] = [[q, float(gap(q))] for q in GAPS]; o["certificates"] = []
    with ProcessPoolExecutor(5) as ex:
        for q in (0., .5, .9, 1.): o["certificates"].append(certify(ex, 1., q, int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 8)); print(o["certificates"][-1], flush=True); json.dump(o, open("../data/toe_pass13189_proof.json", "w"), indent=1)
    print(o["certificates"]); json.dump(o, open("../data/toe_pass13189_proof.json", "w"), indent=1)
