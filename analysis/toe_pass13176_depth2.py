"""Pass 13176 A2: depths again, second height lower than the first by q^s.  (q,s) fitted for every depth list; then fixed q = 1/3, 1/9, 1/27 (clock values of the parallel packet) and 1/16.
 s large = the two heights far apart = what the strengths WITHOUT partners need (M_R/M_U about 1e-5)."""
import json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import toe_pass13176_depth as d
from scipy.stats import chi2
def cloud(n, q, s, T, seed=0):
    r = np.random.default_rng(seed); g = lambda *z: (r.normal(size=(T,) + z) + 1j * r.normal(size=(T,) + z)) / np.sqrt(2); D = q ** np.add.outer(n, np.array(n, float)); sym = lambda a: (a + a.transpose(0, 2, 1)) / np.sqrt(2); up = sym(g(3, 3)) * D
    def light(): R = q ** np.array(n, float)[:, None]; h = np.concatenate([g(3, 3) * D / R, g(3, 3) * D / R * q ** s], 2); h = h / np.array([1] * 6); return np.linalg.svd(np.linalg.qr(h.conj().transpose(0, 2, 1), "complete")[0][:, :, 3:])[0][:, :, :3] if False else np.linalg.qr(h.conj().transpose(0, 2, 1), "complete")[0][:, :, 3:]
    six = lambda: np.concatenate([g(3, 3) * D, g(3, 3) * D], 2) / np.sqrt(2)
    down = six() @ light(); NL = light(); lep = (six() @ NL).transpose(0, 2, 1); di = (six() @ NL).transpose(0, 2, 1); M = sym(g(3, 3)) * D
    w = lambda m: np.linalg.eigh(m @ m.conj().transpose(0, 2, 1)); eu, Uu = w(up); ed, Ud = w(down); el, Ul = w(lep); eu, ed, el = (np.sqrt(np.maximum(e, 1e-60)) for e in (eu, ed, el)); V = np.abs(Uu.conj().transpose(0, 2, 1) @ Ud); en, Un = w(di @ np.linalg.solve(M, di.transpose(0, 2, 1))); P = np.abs(Ul.conj().transpose(0, 2, 1) @ Un) ** 2
    X = [eu[:, 0] / eu[:, 2], eu[:, 1] / eu[:, 2], ed[:, 0] / ed[:, 2], ed[:, 1] / ed[:, 2], ed[:, 2] / eu[:, 2], el[:, 0] / el[:, 2], el[:, 1] / el[:, 2], el[:, 2] / ed[:, 2], V[:, 0, 1], V[:, 1, 2], V[:, 0, 2], P[:, 0, 1] / P[:, 0, 0], P[:, 1, 2] / P[:, 2, 2], P[:, 0, 2], (en[:, 1] - en[:, 0]) / (en[:, 2] - en[:, 0])]
    return np.log(np.array(X).T + 1e-300)
S = (0, .25, .5, .75, 1, 1.5, 2, 3, 4, 5); Q = np.arange(-4, -.59, .2)
def job(a): n, s = a; return min((*d.score(cloud(n, np.exp(l), s, 3000)), float(np.exp(l)), s, n) for l in Q)
if __name__ == "__main__":
    L = [(2, 1, 0), (3, 2, 0), (3, 1, 0), (4, 3, 0), (4, 1, 0), (1, 1, 0), (1, 0, 0)]
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(job, [(n, s) for n in L for s in S]))
    o = dict(grid=[dict(score=a, chi2=b, q=q, s=s, n=n, p=float(chi2.sf(b, 13))) for a, b, q, s, n in R]); [print(min(r for r in R if r[4] == n)) for n in L]; print("list 2,1,0 against s:"); [print("  s", r[3], "score %.1f chi2 %.1f q %.3f" % r[:3]) for r in R if r[4] == (2, 1, 0)]
    b = min(r for r in R if r[4] == (2, 1, 0)); X = cloud(b[4], b[2], b[3], 60000, 9); t = {k: [*(float(v) for v in np.exp(np.percentile(X[:, i], [5, 50, 95]))), d.MEAS[k], float(2 * min((X[:, i] < d.Y[i]).mean(), (X[:, i] > d.Y[i]).mean()))] for i, k in enumerate(d.KEY)}; o["best"] = dict(q=b[2], s=b[3], table=t); [print("  ", k, ["%.2g" % z for z in v]) for k, v in t.items()]
    cl = {}
    for nm, q in (("1/3", 1 / 3), ("1/9", 1 / 9), ("1/16", 1 / 16), ("1/27", 1 / 27)): a = min((*d.score(cloud((2, 1, 0), q, s, 20000)), s) for s in S); cl[nm] = dict(score=a[0], chi2=a[1], s=a[2]); print(nm, a)
    o["clock"] = cl; json.dump(o, open("../data/toe_pass13176_depth2.json", "w"), indent=1)
