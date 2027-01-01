"""Pass 13198 F: sizes of the three heavy couplings over random spaces (aligned class, charges h = 2, a = 2), and dependence on the trial metric of the field."""
import json, sys
import numpy as np
import toe_pass13198_num as N
DROP = dict(aligned=((1, 3), (0, 2, 0, 0, 0), (0, 2, 0, 0, 1)), safe=((1, 3), (0, 2, 0, 0, 0), (0, 0, 0, 1, 2)))
def one(seed, n, kind="aligned", metric=None, mseed=0):
    M, T = N.model, N.tune; N.model = lambda s, sh=1, **k: M(s, sh=sh, drop=DROP[kind])
    if metric is not None: N.tune = lambda g: (g.setk(np.exp(np.r_[metric, 0])), (np.array(metric), 0))[1]
    try: o, r = N.run(seed, n, mseed=mseed, **(dict(a=2, h=2) if kind == "aligned" else dict(a=4, h=1)))
    finally: N.model, N.tune = M, T
    return dict(seed=seed, n=n, kind=kind, metric=None if metric is None else list(map(float, metric)), defect=o["defect"], **{k: o[k] for k in ("up", "down", "lepton", "neutrino", "ckm")})
if __name__ == "__main__":
    part, mode, n = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]); o = []; g = np.random.default_rng(part)
    J = [dict(seed=10 + 5 * part + i, n=n) for i in range(4)] if mode == "seeds" else [dict(seed=3, n=n, metric=g.normal(size=5) * .7) for i in range(4)] if mode == "metric" else [dict(seed=3, n=n, mseed=10 * part + i) for i in range(4)]
    for j in J: o.append(one(**j)); print(mode, {k: np.round(o[-1][k], 3).tolist()[:1] for k in ("up", "down", "lepton", "neutrino", "ckm")}, np.round(o[-1]["defect"], 1), flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/sz_%s_%d.json" % (mode, part), "w"))
