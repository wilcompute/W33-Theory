"""Pass 13176 A: depths.  Every 27 carries TWO sets of place-type particles (5bar) and one partner (5); heights make one combination of the six 5bar heavy per partner, three stay light (known: Bando-Kugo twisting in E6).
 Table entry (i,j) = random complex number x q^(n_i+n_j), n = ONE depth list for whole families.  'twist': light 5bar found from the 3x6 heavy table; 'plain': light 5bar = the one in the own family.
 For each list n and mechanism one number q is fitted; compared with 13 measured values at high energy.  score = likelihood of the measured point under the model cloud in log space (Student kernel-free: gaussian with robust covariance) -> -2 ln L.
 usage: depth.py           lists 0<=n1.. with n3=0, n1>=n2, n1<=4"""
import json, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
MEAS = dict(ut=7e-6, ct=.0036, db=9.5e-4, sb=.019, bt=.013, etau=2.8e-4, mutau=.0588, taub=1.6, us=.225, cb=.041, ub=.0037, t12=.307 / .693, t23=.561 / .439, s13=.022, gap=.0296)
KEY = list(MEAS); Y = np.log([MEAS[k] for k in KEY])
def cloud(n, q, twist, T, seed=0):
    r = np.random.default_rng(seed); g = lambda *s: (r.normal(size=(T,) + s) + 1j * r.normal(size=(T,) + s)) / np.sqrt(2); d = q ** np.array(n, float); sym = lambda a: (a + a.transpose(0, 2, 1)) / np.sqrt(2)
    D = d[:, None] * d[None]; up = sym(g(3, 3)) * D
    def light():                                                     # 3 light combinations of the six 5bar  (rows: 5_i ; columns 5bar_j of the first and of the second kind)
        if not twist: e = np.zeros((T, 6, 3), complex); e[:, [0, 1, 2], [0, 1, 2]] = 1; return e
        h = np.concatenate([g(3, 3) * D, g(3, 3) * D], 2); _, _, vh = np.linalg.svd(h); return vh[:, 3:].conj().transpose(0, 2, 1)
    six = lambda: np.concatenate([g(3, 3) * D, g(3, 3) * D], 2) / np.sqrt(2)
    down = six() @ light(); NL = light(); lep = (six() @ NL).transpose(0, 2, 1); dir_ = (six() @ NL).transpose(0, 2, 1); M = sym(g(3, 3)) * D
    w = lambda m: np.linalg.eigh(m @ m.conj().transpose(0, 2, 1)); s = lambda e: np.sqrt(np.maximum(e, 1e-60)); eu, Uu = w(up); ed, Ud = w(down); el, Ul = w(lep); eu, ed, el = map(s, (eu, ed, el)); V = np.abs(Uu.conj().transpose(0, 2, 1) @ Ud)
    nu = dir_ @ np.linalg.solve(M, dir_.transpose(0, 2, 1)); en, Un = w(nu); P = np.abs(Ul.conj().transpose(0, 2, 1) @ Un) ** 2; s13 = P[:, 0, 2]; gap = (en[:, 1] - en[:, 0]) / (en[:, 2] - en[:, 0])
    X = [eu[:, 0] / eu[:, 2], eu[:, 1] / eu[:, 2], ed[:, 0] / ed[:, 2], ed[:, 1] / ed[:, 2], ed[:, 2] / eu[:, 2], el[:, 0] / el[:, 2], el[:, 1] / el[:, 2], el[:, 2] / ed[:, 2], V[:, 0, 1], V[:, 1, 2], V[:, 0, 2], P[:, 0, 1] / P[:, 0, 0], P[:, 1, 2] / P[:, 2, 2], s13, gap]
    return np.log(np.array(X).T + 1e-300)
def score(X): m = np.median(X, 0); S = np.cov(X.T); d = Y - m; return float(d @ np.linalg.solve(S, d) + np.linalg.slogdet(S)[1]), float(d @ np.linalg.solve(S, d))
def best(a):
    n, tw = a; res = []
    for lq in np.arange(-5, -.19, .2) if max(n) else [0.]: res.append((*score(cloud(n, np.exp(lq), tw, 3000)), np.exp(lq)))
    return dict(n=n, twist=tw, score=min(res)[0], chi2=min(res)[1], q=float(min(res)[2]))
if __name__ == "__main__":
    L = [(a, b, 0) for a in range(5) for b in range(a + 1) if np.gcd(a, b) <= 1]; 
    with ProcessPoolExecutor(5) as ex: R = list(ex.map(best, [(n, t) for n in L for t in (False, True)]))
    R.sort(key=lambda x: x["score"]); [print(x) for x in R]; out = dict(ranking=R)
    for x in R[:1] + [next(y for y in R if not y["twist"])] + [next(y for y in R if y["n"] == (2, 1, 0) and y["twist"])]:
        X = cloud(x["n"], x["q"], x["twist"], 40000, 7); t = {k: [*(float(v) for v in np.exp(np.percentile(X[:, i], [5, 50, 95]))), MEAS[k], float(2 * min((X[:, i] < Y[i]).mean(), (X[:, i] > Y[i]).mean()))] for i, k in enumerate(KEY)}; out[f"{x['n']}{x['twist']}"] = t; print(x["n"], x["twist"], x["q"]); [print("  ", k, ["%.2g" % z for z in v]) for k, v in t.items()]
    json.dump(out, open("../data/toe_pass13176_depth.json", "w"), indent=1)
