"""Pass 13177 B: depths with NOTHING fitted.  (1) step 1/16 (two independent tree records agree, parallel packet tree_record_collision), heights apart by 1/8 (chance of a short event of the clock; 1/16 = long event).  Chosen after seeing 13176 -> not blind.
 control: how large a part of the (q,s) plane does equally well?   (2) a step of its own for every kind of particle: q_x = (C_x/24)^(k/2), C = charge squared of the law left (63/80.. /9 of exchange_arrow), k=1,2,3: with and without the spare set; control: fractions dealt out at random."""
import json, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import chi2
import toe_pass13176_depth as d
from toe_pass13176_depth2 import cloud
FR = dict(Q=63 / 80, u=3 / 5, d=21 / 40, L=27 / 80, e=9 / 40)
def kinds(q, ratio, T, seed=0, twist=True):
    r = np.random.default_rng(seed); g = lambda *z: (r.normal(size=(T,) + z) + 1j * r.normal(size=(T,) + z)) / np.sqrt(2); n = np.array([2., 1, 0]); P = {k: v ** n for k, v in q.items()}; O = lambda a, b: P[a][:, None] * P[b][None]
    def light(p):
        if not twist: e = np.zeros((T, 6, 3), complex); e[:, [0, 1, 2], [0, 1, 2]] = 1; return e
        h = np.concatenate([g(3, 3) * P[p], g(3, 3) * P[p] * ratio], 2); return np.linalg.qr(h.conj().transpose(0, 2, 1), "complete")[0][:, :, 3:]
    six = lambda a, b: np.concatenate([g(3, 3) * O(a, b), g(3, 3) * O(a, b)], 2) / np.sqrt(2); up = g(3, 3) * O("Q", "u"); down = six("Q", "d") @ light("d"); NL = light("L"); lep = (six("e", "L") @ NL).transpose(0, 2, 1); q1 = dict(P); P["N"] = np.ones(3); di = (six("N", "L") @ NL).transpose(0, 2, 1); M = g(3, 3); M = (M + M.transpose(0, 2, 1)) / np.sqrt(2)
    w = lambda m: np.linalg.eigh(m @ m.conj().transpose(0, 2, 1)); eu, Uu = w(up); ed, Ud = w(down); el, Ul = w(lep); eu, ed, el = (np.sqrt(np.maximum(e, 1e-60)) for e in (eu, ed, el)); V = np.abs(Uu.conj().transpose(0, 2, 1) @ Ud); en, Un = w(di @ np.linalg.solve(M, di.transpose(0, 2, 1))); U = np.abs(Ul.conj().transpose(0, 2, 1) @ Un) ** 2
    return np.log(np.array([eu[:, 0] / eu[:, 2], eu[:, 1] / eu[:, 2], ed[:, 0] / ed[:, 2], ed[:, 1] / ed[:, 2], ed[:, 2] / eu[:, 2], el[:, 0] / el[:, 2], el[:, 1] / el[:, 2], el[:, 2] / ed[:, 2], V[:, 0, 1], V[:, 1, 2], V[:, 0, 2], U[:, 0, 1] / U[:, 0, 0], U[:, 1, 2] / U[:, 2, 2], U[:, 0, 2], (en[:, 1] - en[:, 0]) / (en[:, 2] - en[:, 0])]).T + 1e-300)
def grid(a): lq, lr = a; return d.score(cloud((2, 1, 0), np.exp(lq), lr / lq, 4000))[1]
def own(a): k, tw, perm = a; v = list(FR.values()); q = {x: (v[perm[i]] / 9) ** (k / 2) for i, x in enumerate(FR)}; return min((d.score(kinds(q, r, 4000, twist=tw))[1], r) for r in ((1, .5, .25, .125, 1 / 16) if tw else (1,)))
if __name__ == "__main__":
    X = cloud((2, 1, 0), 1 / 16, .75, 60000, 5); c = d.score(X)[1]; inside = {k: float(2 * min((X[:, i] < d.Y[i]).mean(), (X[:, i] > d.Y[i]).mean())) for i, k in enumerate(d.KEY)}; print("nothing fitted: misfit %.1f for 15, p %.2f, outside 90%%:" % (c, chi2.sf(c, 15)), [k for k in inside if inside[k] < .1], flush=True)
    A = [(a, b) for a in np.linspace(-4.6, -.1, 16) for b in np.linspace(-4.6, 0, 10)]; PM = [(0, 1, 2, 3, 4)] + [tuple(np.random.default_rng(i).permutation(5).tolist()) for i in range(24)]
    with ProcessPoolExecutor(5) as ex: g = list(ex.map(grid, A, chunksize=8)); o = {f"k{k}_{'spare' if t else 'plain'}": ex.submit(own, (k, t, PM[0])) for k in (1, 2, 3) for t in (True, False)}; o = {k: v.result() for k, v in o.items()}; pm = list(ex.map(own, [(2, True, p) for p in PM[1:]]))
    frac = float(np.mean(np.array(g) <= c + 1)); print("part of the plane (1/100<q,ratio<1, log) as good:", frac); print("own step per kind:", o); print("dealt at random, k=2 spare: better than the true one", sum(p[0] <= o["k2_spare"][0] for p in pm), "of", len(pm), "best %.1f median %.1f" % (min(pm)[0], np.median([p[0] for p in pm])))
    uni = {k: d.score(kinds({x: 1 / 16 for x in FR}, 1 / 8, 4000, twist=k))[1] for k in (True, False)}; print("check: same step for all in this code", uni)
    json.dump(dict(fixed=dict(chi2=c, p=float(chi2.sf(c, 15)), tails=inside), part_of_plane=frac, own=o, shuffled=[p[0] for p in pm], uniform=uni[True]), open("../data/toe_pass13177_clock.json", "w"), indent=1)
