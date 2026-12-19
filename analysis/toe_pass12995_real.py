"""Pass 12995, part 1.  HYPOTHESIS FIXED BEFORE RUNNING: CP is broken only by the positions of the three points, so every size is real, also the Majorana sizes n_A of the neutrino partners.
 Quark points from sign choice 12 with both patterns imposed (and the three runners-up).  Two real settings (n2/n1, n3/n1) for s12, s13, s23, splitting ratio: 2 degrees of freedom.
 RULE: pass if chi2 < 6 for sign choice 12; control = fraction of random point triples with chi2 < 6."""
import itertools, json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass12994_rays import rays, I
from toe_pass12994_patterns import inputs
from toe_pass12994_leptons import sizes
T0, E0 = np.array([.309, .0222, .48, .0298]), np.array([.009, .0007, .04, .001])
def lep(Ue, W, n):
    N = (W * n) @ W.T; R, d, _ = np.linalg.svd(N); R = R * np.exp(.5j * np.angle(np.diag(R.conj().T @ N @ R.conj()))); m = 1 / d; U = Ue.conj().T @ R; a = abs(U) ** 2; c = 1 - a[0, 2]; return U, m, np.array([a[0, 1] / c, a[0, 2], a[1, 2] / c, (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)])
def delta(U, o):
    s12, s13, s23 = np.sqrt(o[:3]); c12, c13, c23 = np.sqrt(1 - o[:3]); J = (U[0, 1] * U[1, 2] * U[0, 2].conj() * U[1, 1].conj()).imag; s = J / (s12 * c12 * s23 * c23 * s13 * c13 ** 2); c = (abs(U[2, 0]) ** 2 - s12 ** 2 * s23 ** 2 - c12 ** 2 * c23 ** 2 * s13 ** 2) / (-2 * s12 * s23 * c12 * c23 * s13); return math.degrees(math.atan2(s, c))
G = np.linspace(-3.5, 3.5, 12)
def scan(W, T=T0, E=E0, keep=3):
    res = []
    for s in itertools.product((1, -1), (1, -1), (1,)):
        c = sizes(W, np.array(s))
        if c is None: continue
        e, U0 = np.linalg.eigh((W * c) @ W.conj().T); Ue = U0[:, np.argsort(-abs(e))]
        for t in itertools.product((1, -1), repeat=2):
            f = lambda p: (lep(Ue, W, np.array([1, t[0] * np.exp(p[0]), t[1] * np.exp(p[1])]))[2] - T) / E
            g = sorted((float(np.sum(f((x, y)) ** 2)), x, y) for x in G for y in G)[:4]
            for _, x, y in g:
                r = least_squares(f, (x, y), max_nfev=60); n = np.array([1, t[0] * np.exp(r.x[0]), t[1] * np.exp(r.x[1])]); U, m, o = lep(Ue, W, n); k = np.sqrt(2.534e-3 / (m[2] ** 2 - m[0] ** 2)); res.append((2 * r.cost, delta(U, o), 1e3 * k * m.sum(), 1e3 * k * m[0], 1e3 * k * abs((U[0] ** 2 * m).sum()), *o, *(n / abs(n).max()), *c))
    res.sort(); out = []
    for q in res:
        if not any(abs(q[0] - v[0]) < .01 and abs(q[2] - v[2]) < .1 for v in out): out.append(q)
    return out[:keep]
def ideal(i):
    from toe_pass12994_predict import quark
    c = json.load(open(os.path.join(ROOT, "data", "toe_pass12994_predict.json")))[f"constrained_{i}"]; return c, quark
if __name__ == "__main__":
    out = {}; print("chi2 | delta sum m1 mbb | s12 s13 s23 r | n1 n2 n3 | charged sizes")
    for i in (12, 4, 11, 3):
        q = scan(rays(I.mixing(), I.PAIRS[i])[0]); out[f"branch_{i}"] = [list(map(float, x)) for x in q]; print("sign choice", i); [print("  ", np.round(x, 3).tolist()) for x in q]; sys.stdout.flush()
    rg = np.random.default_rng(11); C = []
    for _ in range(60): w = rg.normal(size=(3, 3)) + 1j * rg.normal(size=(3, 3)); C.append(scan(w / np.linalg.norm(w, axis=0), keep=1)[0][0])
    out["control_random"] = C; print("control random triples: fraction chi2<6:", np.mean(np.array(C) < 6), "quantiles", np.percentile(C, [5, 25, 50]).round(1))
    F = []
    for _ in range(60):
        V, m = inputs(); R = rays(V, I.PAIRS[12], m)
        if R is not None: F.append(scan(R[0], keep=1)[0])
    F = np.array(F); out["branch12_mc"] = F.tolist(); print("sign choice 12, quark input errors: chi2 percentiles", np.percentile(F[:, 0], [0, 16, 50, 84]).round(1), "fraction<6", np.mean(F[:, 0] < 6))
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12995_real.json"), "w"), indent=1)
