"""Pass 13200 F2: masses NEAR the special point of the full rank family (class N: shift 1, h 4, a 1, six missing terms).
 switch subsets of the six terms on with size eps, keep the Higgs by solving for one of them, and read how the singular values of the tables scale with eps."""
import itertools, json, sys
import numpy as np
import scipy.linalg as sl
import toe_pass13194_four as F
import toe_pass13198_texture as X
MO, w, add = F.MO, F.w, F.add
ZERO = [("A", (1, 2), (0, 0, 0, 0, 2)), ("A", (1, 3), (0, 2, 0, 0, 0)), ("A", (1, 4), (0, 0, 1, 0, 1)), ("A", (2, 3), (0, 0, 1, 0, 1)), ("A", (2, 4), (0, 0, 1, 1, 0)), ("c", (0, 0, 0, 1, 2))]
SH, HH, AA = 1, 4, 1; M = {d: [m for m in MO[d] if m[0] == 0] for d in (1, 3, 6)}; TT, TQ = X.terms(SH)
def coefs(seed): g = np.random.default_rng(seed); G = lambda: complex(g.normal(), g.normal()) / 2 ** .5; return {t: G() for t in TT}, {m: G() for m in TQ if m[0] == 0}
def cubics(C):
    f = [{} for _ in range(5)]
    for t, v in C.items():
        if t[0] == "c": f[0][t[1]] = f[0].get(t[1], 0) + v; continue
        (i, k), m = t[1], t[2]
        for p, q, s in ((i, k, 1), (k, i, -1)): n = add(m, tuple(int(x == q) for x in range(5))); f[p][n] = f[p].get(n, 0) + s * v
    return f
def rel(C, Q, c):
    T = [m for m in M[6] if w(m) == c % 5]; ix = {m: i for i, m in enumerate(T)}; R = []
    for p, d, q in [(f, 3, (SH - i) % 5) for i, f in enumerate(cubics(C))] + [(Q, 1, 0)]:
        for m in M[d]:
            if (w(m) + q - c) % 5 == 0:
                v = np.zeros(len(T), complex)
                for k, a in p.items(): v[ix[add(k, m)]] += a
                R.append(v)
    return ix, np.array(R)
CH = dict(up=("Q", "u", 1), neutrino=("L", "N", 1), down=("Q", "d", -1), lepton=("L", "e", -1)); q = dict(Q=AA, u=HH - AA, d=-HH - AA, e=3 * AA - HH, L=-3 * AA, N=HH + 3 * AA); BAS = {k: [m for m in M[3] if w(m) == (v + SH) % 5] for k, v in q.items()}
def quotient(C):
    """orthonormal basis of cubics orthogonal to the five cubics, by charge"""
    f = cubics(C); o = {}
    for k, v in q.items():
        B = BAS[k]; R = [[g.get(m, 0) for m in B] for i, g in enumerate(f) if (SH - i - v - SH) % 5 == 0]; R = np.array(R).reshape(-1, len(B)); o[k] = sl.null_space(R) if len(R) else np.eye(len(B))
    return o
def tables(C, Q):
    o = {}; K = quotient(C)
    for nm, (x, y, s) in CH.items():
        ix, R = rel(C, Q, s * HH + 2 * SH); U, S, V = np.linalg.svd(R); lam = V[-1].conj(); T = np.array([[lam[ix[add(a, b)]] for b in BAS[y]] for a in BAS[x]]); o[nm] = np.linalg.svd(K[x].T @ T @ K[y])[1]; o[nm + "_gap"] = (S[-1] / S[0], S[-2] / S[0])
    return o
def solve(C, Q, t):
    """values of the term t for which the Higgs pair exists"""
    C0 = dict(C); C0[t] = 0; C1 = dict(C); C1[t] = 1; A = rel(C0, Q, HH + 2 * SH)[1]; B = rel(C1, Q, HH + 2 * SH)[1] - A; g = np.random.default_rng(3); n = A.shape[1]; K = g.normal(size=(n, A.shape[0])); z = sl.eig(K @ A, -K @ B, right=False); z = z[np.isfinite(z)]; o = []
    for x in z:
        if abs(x) > 50: continue
        s = np.linalg.svd(A + x * B)[1]
        if s[-1] < 1e-9 * s[0]: o.append(x)
    return sorted(o, key=abs)
if __name__ == "__main__":
    o = []
    for on in [c for k in (1, 2, 3, 6) for c in itertools.combinations(range(6), k)]:
        for j in (on if len(on) > 1 else (None,)):
            pts = []
            for e in (1e-2, 1e-3):
                C, Q = coefs(5)
                for i, t in enumerate(ZERO): C[t] = C[t] * e if i in on else 0
                if j is not None:
                    C[ZERO[j]] = 0; z = [x for x in solve(C, Q, ZERO[j])]
                    if not z: break
                    C[ZERO[j]] = z[0]; 
                T = tables(C, Q); g = T["up_gap"]
                if g[0] > 1e-9: break
                pts.append((e, abs(C[ZERO[j]]) if j is not None else 0, T))
            if len(pts) < 2: continue
            (e1, x1, a), (e2, x2, b) = pts; sl_ = {k: [round(float(np.log10(max(a[k][i], 1e-17) / max(b[k][i], 1e-17))), 1) for i in range(3)] for k in CH}; val = {k: [float(v) for v in b[k]] for k in CH}; o.append(dict(on=on, solved=j, solved_value=[float(x1), float(x2)], slope=sl_, value=val))
    json.dump(o, open("../data/toe_pass13200_slope.json", "w"), indent=1); print(len(o))
    for x in o: print(x["on"], x["solved"], "%.1e %.1e" % tuple(x["solved_value"]), {k: ["%.0e(%g)" % (v, s) for v, s in zip(x["value"][k], x["slope"][k])] for k in CH})
