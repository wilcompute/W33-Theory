"""Pass 13204 H: the far end of the knob.  F with the three fixed terms switched off (kappa = infinity), and with single fixed terms kept: how many light particles of each kind, and is the field still a field everywhere?"""
import sys, json, itertools
import numpy as np
import toe_pass13204_size as Z
from toe_pass13204_charm import FIX, OPT
def spec(keep, seed):
    r = np.random.default_rng(seed); F = {m: r.normal() for i, m in enumerate(FIX + OPT) if i in keep}; s = Z.M(F, r); n = [len(s.tens(c)[1]) for c in range(3)]; b = [len(s.bars(c)[1]) for c in range(3)]; t = {c: s.tens(c) for c in (1, 2)}; U = np.array([[sum(a * b * s.F.get(Z.add(m, n), 0) for (_, m), a in zip(t[2][0], x) for (_, n), b in zip(t[1][0], y)) for y in t[1][1]] for x in t[2][1]]); S = np.linalg.svd(U, compute_uv=False)
    return dict(keep=list(keep), seed=seed, tens=n, bars=b, up=(S / S[0]).round(6).tolist() if len(S) and S[0] > 0 else [], err=s.err)
if __name__ == "__main__":
    o = []
    for k in [eval(x) for x in sys.argv[1:]]: x = spec(k, 1); o.append(x); print(x, flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/limit_%s.json" % "_".join("".join(map(str, eval(a))) for a in sys.argv[1:]), "w"))
