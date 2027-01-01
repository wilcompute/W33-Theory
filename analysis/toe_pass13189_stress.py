"""Pass 13189 E: stress test.  (1) E8 world: 90 more random starts per point, range of x with twelve forces and only Q + D light.  (2) higher meeting points.  (3) the 13186 world with all towers: best miss over the ratio l and M."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import toe_pass13186_full as F
import toe_pass13186_shift as S
import toe_pass13189_label as B
import toe_pass13189_rescue as R
def more(z):
    x, m, seed = z; B_r = np.random.default_rng; old = np.random.default_rng; np.random.default_rng = lambda s=0: old(1000 + seed) if s == 4 else old(s)
    try: w = B.job((8., x, 1, m, 4, True))
    finally: np.random.default_rng = old
    return dict(x=x, cost=m, seed=seed, forces=w["forces"], light=w["light"], touched=w["touched"], energy=w["energy"])
def tower(z):
    l, M, a = z; iR = 3 * M; m = 4 * np.pi / 33.7 * 2 * np.pi * 1.2e16 ** 2 * 9 / 7 / iR ** 2; q, d, _ = S.phases(a, 16, 1, m, l); pq, pd = abs(q).mean(), abs(d).mean(); ph = (S.PH / 3.).astype(float); ph[S.TQ] = pq; ph[S.TD] = pd; un = abs(np.exp(1j * F.ROOT @ S.T0) - 1) < .05; f, rr = B.index(un & B.HH); lg = lambda p: -np.log(2 * np.sin(np.pi * np.maximum(abs(p - np.round(p)), 1e-12))); LM = np.log(iR / 2 / np.pi); v = B.U.A - B.U.B / 2 / np.pi * (LM - np.log(B.U.MZ)) - 16 / 3 / 2 / np.pi * (lg(ph)[:, None] * f).sum(0); return l, M, a, float(np.ptp(v))
if __name__ == "__main__":
    with ProcessPoolExecutor(5) as ex:
        A = list(ex.map(more, [(x, .0045, s) for x in (.39, .4, .41, .42, .43) for s in range(4)])); H = list(ex.map(R.one, [(x, M, 1) for x in (.4, .41) for M in (2e17, 4e17)]))
    T = [tower((l, M, a)) for a in (20, 24) for l in np.linspace(.51, 2., 75) for M in (3e16, 6e16, 1.04e17, 2e17)]; b = sorted(T, key=lambda t: t[3])[:3]; one = [t for t in T if abs(t[0] - 1) < .011]; ok = [t for t in T if t[3] < .5]
    for z in A: print(z)
    for z in H: print(z["x"], "%.1e" % z["M"], z["forces"], z["light"], z["touched"], "%.1e" % (z["Q_GeV"] or 0), z["miss"])
    print("best", b, "ratio one", min(one, key=lambda t: t[3]), "windows", {"%g %.2e" % k: [min(t[0] for t in ok if (t[2], t[1]) == k), max(t[0] for t in ok if (t[2], t[1]) == k)] for k in {(t[2], t[1]) for t in ok}}); json.dump(dict(starts=A, high=H, towers=T), open("../data/toe_pass13189_stress.json", "w"), indent=1)
