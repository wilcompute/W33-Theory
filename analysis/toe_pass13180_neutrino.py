"""Pass 13180 C: the ladder law fixes the two heights: p1/p2 = (2+x)/(2-x), x = price per step / repulsion.  The smaller height sits one step (1/16) deeper.  So the effective ratio is 16 sqrt(p1/p2).  Same 15 measured values and the same neutrino scale as in 13178 and 13179, nothing fitted; x scanned."""
import json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import chi2
import toe_pass13176_depth as d
from toe_pass13179_neutrino import draw, q3
def cloud(f, T, seed):                                                    # 13178 tension, mode (1,0), smaller height multiplied by f
    r = np.random.default_rng(seed); g = lambda *z: (r.normal(size=(T,) + z) + 1j * r.normal(size=(T,) + z)) / np.sqrt(2); v = np.array([1 / 256, 1 / 16, 1.]); D = v[:, None] * v[None]; sym = lambda a: (a + a.transpose(0, 2, 1)) / np.sqrt(2); up = sym(g(3, 3)) * D
    light = lambda: np.linalg.qr(np.concatenate([g(3, 3) * D * f / 16, g(3, 3) * D], 2).conj().transpose(0, 2, 1), "complete")[0][:, :, 3:]; six = lambda: np.concatenate([g(3, 3) * D, g(3, 3) * D], 2) / np.sqrt(2); down = six() @ light(); NL = light(); lep = (six() @ NL).transpose(0, 2, 1); di = (six() @ NL).transpose(0, 2, 1); M = sym(g(3, 3)) * D
    w = lambda m: np.linalg.eigh(m @ m.conj().transpose(0, 2, 1)); eu, Uu = w(up); ed, Ud = w(down); el, Ul = w(lep); eu, ed, el = (np.sqrt(np.maximum(z, 1e-60)) for z in (eu, ed, el)); V = np.abs(Uu.conj().transpose(0, 2, 1) @ Ud); en, Un = w(di @ np.linalg.solve(M, di.transpose(0, 2, 1))); P = np.abs(Ul.conj().transpose(0, 2, 1) @ Un) ** 2
    return np.log(np.array([eu[:, 0] / eu[:, 2], eu[:, 1] / eu[:, 2], ed[:, 0] / ed[:, 2], ed[:, 1] / ed[:, 2], ed[:, 2] / eu[:, 2], el[:, 0] / el[:, 2], el[:, 1] / el[:, 2], el[:, 2] / ed[:, 2], V[:, 0, 1], V[:, 1, 2], V[:, 0, 2], P[:, 0, 1] / P[:, 0, 0], P[:, 1, 2] / P[:, 2, 2], P[:, 0, 2], (en[:, 1] - en[:, 0]) / (en[:, 2] - en[:, 0])]).T + 1e-300)
def job(a):
    kind, x, s = a; f = np.sqrt((2 - x) / (2 + x)); return cloud(f, 30000, 3) if kind == "c" else draw(40000, s, ratio=16 / f)
if __name__ == "__main__":
    XS = [0., 2 / 3, 1., 1.5, 1.8, 1.95]; J = [("c", x, 0) for x in XS] + [("n", x, s) for x in XS for s in range(8)]; o = {}
    with ProcessPoolExecutor(5) as ex: A = dict(zip(J, ex.map(job, J)))
    for x in XS:
        c = d.score(A["c", x, 0])[1]; X = A["c", x, 0]; bad = [k for i, k in enumerate(d.KEY) if 2 * min((X[:, i] < d.Y[i]).mean(), (X[:, i] > d.Y[i]).mean()) < .1]
        m, bb, P, MR = (np.concatenate(z) for z in zip(*[A["n", x, s] for s in range(8)])); atm = np.sqrt(m[:, 2] ** 2 - m[:, 0] ** 2); gap = (m[:, 1] ** 2 - m[:, 0] ** 2) / atm ** 2; L = np.log(np.array([P[:, 0, 1] / P[:, 0, 0], P[:, 1, 2] / P[:, 2, 2], P[:, 0, 2], gap])).T; W = np.exp(-.5 * (((L - d.Y[11:]) / .5) ** 2).sum(1)); i = np.random.default_rng(1).choice(len(W), 30000, p=W / W.sum()); z = .0501 / atm[i]
        o[f"{x:.3f}"] = dict(height_ratio=float(np.sqrt((2 + x) / (2 - x))), chi2=c, p=float(chi2.sf(c, 15)), outside=bad, splitting_any=q3(atm), splitting_given_mixing=q3(atm[i]), draws=float(W.sum() ** 2 / (W ** 2).sum()), lightest_meV=q3(1e3 * m[i, 0] * z), sum_meV=q3(1e3 * m[i].sum(1) * z), bb_meV=q3(1e3 * bb[i] * z)); print(x, json.dumps(o[f"{x:.3f}"]), flush=True)
    json.dump(o, open("../data/toe_pass13180_neutrino.json", "w"), indent=1)
