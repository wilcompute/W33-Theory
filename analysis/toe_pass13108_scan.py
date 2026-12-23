"""Pass 13108: other members of the quintic monad family.  (a) holomorphic family cubic for random coefficients of the monad map: is it always equivalent to x^3+y^3+z^3?  (b) normalised couplings and angles."""
import itertools as it, json, math, os, sys, time
import numpy as np
from multiprocessing import Pool
import toe_pass13108_quintic as Q
HERE = os.path.dirname(os.path.abspath(__file__)); C, B, VAR = Q.C, Q.B, Q.VAR
def red(a):
    if a[4] < 5: return [(a, 1)]
    b = list(a); b[4] -= 5; return [(z, -s) for i in range(4) for z, s in red(tuple(b[j] + 5 * (j == i) for j in range(5)))]
MON = {d: [tuple(int(v) for v in a) for a in Q.mons(d)] for d in (5, 6)}; W5 = lambda a: sum(i * v for i, v in enumerate(a))
SPACE = [(a, t) for t in it.combinations_with_replacement(range(3), 3) for a in MON[6] if a[4] < 5 and (W5(a) + sum(C[j] for j in t)) % 5 == 0]; IX = {s: i for i, s in enumerate(SPACE)}
def cubic(coef):
    """ten numbers T(q_i q_j q_k), q = REPS in the first target component, from the one-dimensional cokernel; second value = gap of the rank test"""
    rows = []
    for t in it.combinations_with_replacement(range(3), 2):
        for i in range(6):
            for a in MON[5]:
                if a[4] < 5 and (W5(a) + B[i] + sum(C[j] for j in t)) % 5 == 0:
                    v = np.zeros(len(SPACE))
                    for j in range(3):
                        for m, s in red(tuple(a[k] + (k == VAR[j, i]) for k in range(5))): v[IX[(m, tuple(sorted(t + (j,))))]] += s * coef[j, i]
                    rows.append(v)
    M = np.array(rows); u, s, vt = np.linalg.svd(M, full_matrices=True); n = vt[-1]; return np.array([sum(s_ * n[IX[(m, (0, 0, 0))]] for m, s_ in red(tuple(sum(Q.REPS[i][k] for i in t) for k in range(5)))) for t in it.combinations_with_replacement(range(3), 3)]), [float(s[-1] / s[0]), float(s[-2] / s[0])]
def aronhold(T):
    e = np.zeros((3, 3, 3))
    for p in it.permutations(range(3)): e[p] = np.linalg.det(np.eye(3)[list(p)])
    S = np.einsum("abc,def,ghi,jkl,adg,bej,chk,fil", T, T, T, T, e, e, e, e, optimize=True); A = np.einsum("abc,def,ghi,jkl,adg,bej,chk,fil", *[abs(T)] * 4, *[abs(e)] * 4, optimize=True); return float(S / A)
def job(q):
    k, coef = q; coef = np.array(coef, float); x, gap = cubic(coef); T = Q.tensor(x); S = aronhold(T); cen = Q.centres(coef, n=40000); R = np.concatenate([Q.constant((60000, s, coef, cen)) for s in (1, 2)]); m, e = R.mean(0), R.std(0) / math.sqrt(len(R)) + 1e-300; wt = (x / e)**2; c = (m / x * wt).sum() / wt.sum(); chi = float((abs(m - c * x)**2 / e**2).sum() / 18)
    out = dict(k=k, coef=coef.tolist(), rank=gap, aronhold=S, smin=float(min([b for _, b in cen] + [9])), const_err=float(1 / math.sqrt(wt.sum()) / abs(c)), chi2=chi)
    try:
        o = Q.compute(12000, 2, 1, 1, coef=coef, cen=cen); Y = T * abs(c); o["T"] = Y.tolist(); G = np.array(o["gram"]); L = np.linalg.inv(np.linalg.cholesky(G)).T; Y = np.einsum("abc,ai,bj,ck->ijk", Y, L, L, L); out.update(hym=o["hym"], norm=float(np.linalg.norm(Y)), Y=Y.tolist(), gram=G.tolist())
        r = np.random.default_rng(0).normal(size=(2, 3)); w, U = np.linalg.eig(np.linalg.solve(Y @ r[0], Y @ r[1])); s = np.einsum("abc,ai,bi,ci->i", Y, U, U, U); v = np.linalg.inv(U) * (s + 0j)[:, None]**(1 / 3); n = np.linalg.norm(v, axis=1); h = np.argsort(-n); v, n = v[h], n[h]; out.update(kappa=(n**3).tolist(), cos=[float(abs(np.vdot(v[i], v[j])) / n[i] / n[j]) for i, j in ((0, 1), (0, 2), (1, 2))], real=bool(abs(w.imag).max() < 1e-9 * abs(w).max()), diag=float(np.linalg.norm(np.einsum("ia,ib,ic->abc", v, v, v) - Y) / np.linalg.norm(Y)))
    except Exception as ex: out["error"] = repr(ex)
    return out
if __name__ == "__main__":
    t = time.time(); r = np.random.default_rng(13108); n = int(sys.argv[1]) if len(sys.argv) > 1 else 21; J = [(0, Q.COEF.tolist())] + [(k, (r.integers(1, 10, (3, 6)) if k % 3 else r.normal(size=(3, 6))).tolist()) for k in range(1, n)]
    with Pool(7) as P: O = P.map(job, J, chunksize=1)
    for o in O: print(o["k"], "gap %.0e %.0e S %.1e smin %.2f cerr %.3f chi %.2f" % (*o["rank"], o["aronhold"], o["smin"], o["const_err"], o["chi2"]), np.round(o.get("kappa", [0]), 3), np.round(o.get("cos", [0]), 2), o.get("real"), "%.0e" % o.get("diag", 9), "hym %.2f" % o.get("hym", 0), o.get("error", ""))
    json.dump(O, open(os.path.join(HERE, "..", "data", "toe_pass13108_scan.json"), "w"), indent=1); print(round(time.time() - t), "s")
