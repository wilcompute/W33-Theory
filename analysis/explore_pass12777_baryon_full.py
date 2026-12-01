r"""Pass 12777 (5b): complete classification -- every operator v in {-1, 0, +1}^15 (each site absent, present, or conjugated; 3^15 = 1.4e7),
gauge neutral, code-allowed (all check charges sum to 0 mod 3).  Count Delta B != 0 among the allowed ones, untwisted vs twists; and the
smallest allowed Delta B != 0 operator of each twist.
usage: py -3 analysis/explore_pass12777_baryon_full.py"""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
q, B3, charges, names = G["q"], G["B3"], G["charges"], G["names"]
qi = np.round(q * 6).astype(np.int64)
res = {}
for k in [None, 0, 1, 2, 3, 4]:
    QK, cc = charges(k); name = "untwisted" if k is None else f"w{k+1}"
    tot = dict(neutral=0, allowed=0, allowed_dB0=0, allowed_dBnz=0); smallest = None; dBvals = {}
    for hi in range(3 ** 5):
        top = np.array([(hi // 3 ** (4 - j)) % 3 for j in range(5)]) - 1
        lo = np.indices([3] * 10).reshape(10, -1).T - 1
        V = np.hstack([np.tile(top, (lo.shape[0], 1)), lo]).astype(np.int64)
        neu = ~((V @ qi).any(1)); V = V[neu]
        if not len(V):
            continue
        tot["neutral"] += len(V)
        al = ~(((V @ QK.T) % 3).any(1)); V = V[al]; tot["allowed"] += len(V)
        dB = V @ B3
        nz = dB != 0
        tot["allowed_dB0"] += int((~nz).sum()); tot["allowed_dBnz"] += int(nz.sum())
        for d in np.unique(dB[nz] // 3):
            dBvals[int(d)] = dBvals.get(int(d), 0) + int((dB[nz] // 3 == d).sum())
        if nz.any():
            w = (V[nz] != 0).sum(1); j = int(np.argmin(w))
            if smallest is None or w[j] < smallest[0]:
                smallest = (int(w[j]), " ".join(("~" if x < 0 else "") + names[i] for i, x in enumerate(V[nz][j]) if x))
    res[name] = dict(tot, dB_values=dBvals, smallest_dB_violating=smallest)
    print(f"{name}: neutral {tot['neutral']}, allowed {tot['allowed']} (dB=0 {tot['allowed_dB0']}, dB!=0 {tot['allowed_dBnz']}, by dB {dBvals}); smallest violating {smallest}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12777_baryon_full.json"), "w"), indent=1)
