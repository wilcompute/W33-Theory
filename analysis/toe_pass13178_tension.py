"""Pass 13178 D: two EQUAL heights, as the law-choosing state wants, but sitting in families of different depth.  entry of the heavy table for pair (i,j) with height in family p: random * q^(n_i+n_j+n_p).  step 1/16, depths 2,1,0.  nothing fitted.
 heights in families (depth) (0,1), (0,2), (1,2), or spread in a random pair of mixtures."""
import json
import numpy as np
from scipy.stats import chi2
import toe_pass13176_depth as d
def cloud(mode, q, T, seed=3):
    r = np.random.default_rng(seed); g = lambda *z: (r.normal(size=(T,) + z) + 1j * r.normal(size=(T,) + z)) / np.sqrt(2); n = np.array([2., 1, 0]); v = q ** n; D = v[:, None] * v[None]; sym = lambda a: (a + a.transpose(0, 2, 1)) / np.sqrt(2); up = sym(g(3, 3)) * D
    if mode == "random":
        A = np.linalg.qr(g(3, 2))[0]
    else: A = np.zeros((T, 3, 2), complex); A[:, {2: 0, 1: 1, 0: 2}[mode[0]], 0] = 1; A[:, {2: 0, 1: 1, 0: 2}[mode[1]], 1] = 1
    def light():
        a = g(3, 3, 3) * v; b = g(3, 3, 3) * v; h = np.concatenate([np.einsum("tijp,tp->tij", a, A[:, :, 0]) * v, np.einsum("tijp,tp->tij", b, A[:, :, 1]) * v], 2); return np.linalg.qr(h.conj().transpose(0, 2, 1), "complete")[0][:, :, 3:]
    six = lambda: np.concatenate([g(3, 3) * D, g(3, 3) * D], 2) / np.sqrt(2); down = six() @ light(); NL = light(); lep = (six() @ NL).transpose(0, 2, 1); di = (six() @ NL).transpose(0, 2, 1); M = sym(g(3, 3)) * D
    w = lambda m: np.linalg.eigh(m @ m.conj().transpose(0, 2, 1)); eu, Uu = w(up); ed, Ud = w(down); el, Ul = w(lep); eu, ed, el = (np.sqrt(np.maximum(e, 1e-60)) for e in (eu, ed, el)); V = np.abs(Uu.conj().transpose(0, 2, 1) @ Ud); en, Un = w(di @ np.linalg.solve(M, di.transpose(0, 2, 1))); P = np.abs(Ul.conj().transpose(0, 2, 1) @ Un) ** 2
    return np.log(np.array([eu[:, 0] / eu[:, 2], eu[:, 1] / eu[:, 2], ed[:, 0] / ed[:, 2], ed[:, 1] / ed[:, 2], ed[:, 2] / eu[:, 2], el[:, 0] / el[:, 2], el[:, 1] / el[:, 2], el[:, 2] / ed[:, 2], V[:, 0, 1], V[:, 1, 2], V[:, 0, 2], P[:, 0, 1] / P[:, 0, 0], P[:, 1, 2] / P[:, 2, 2], P[:, 0, 2], (en[:, 1] - en[:, 0]) / (en[:, 2] - en[:, 0])]).T + 1e-300)
out = {}
for m in ((0, 1), (1, 0), (1, 2), (0, 2), (2, 0), "random"): X = cloud(m, 1 / 16, 30000); c = d.score(X)[1]; t = [k for i, k in enumerate(d.KEY) if 2 * min((X[:, i] < d.Y[i]).mean(), (X[:, i] > d.Y[i]).mean()) < .1]; out[str(m)] = dict(chi2=c, p=float(chi2.sf(c, 15)), outside=t); print(m, out[str(m)], flush=True)
json.dump(out, open("../data/toe_pass13178_tension.json", "w"), indent=1)
