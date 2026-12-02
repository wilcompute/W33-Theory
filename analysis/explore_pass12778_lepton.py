r"""Pass 12778 (3): origin of the exact baryon protection, and lepton number / B-L.
Same complete enumeration as Pass 12777 (every v in {-1,0,+1}^15, gauge neutral, code-allowed).  N = nu^c is a gauge singlet not among the 15
sites; its power is fixed mod 3 by the logical charge, n_N = -sum_i c_i v_i (mod 3), and it carries L = -1.  So lepton number is only defined
mod 3 per allowed operator: Delta L = Delta L_15 - n_N (mod 3).  Count allowed operators by (Delta B, Delta L_15, Delta L mod 3, Delta(B-L) mod 3).
Origin: on the gauge-neutral set, find every F3-linear combination alpha.(Q_1..Q_4) of the check charges that equals Delta B mod 3 (and
Delta L mod 3) identically -- i.e. which checks 'carry' baryon number -- and explain why Delta B = +-3 never survives.
usage: py -3 analysis/explore_pass12778_lepton.py"""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
q, B3, Lnum, charges, names = G["q"], G["B3"], G["Lnum"], G["charges"], G["names"]
qi = np.round(q * 6).astype(np.int64)
alphas = np.array(list(itertools.product(range(3), repeat=4)))
res = {}
for k in [None, 0, 3]:
    QK, cc = charges(k); name = "untwisted" if k is None else f"w{k+1}"
    hist = {}; tot = 0; neutral = 0
    okB = np.ones(len(alphas), bool); okL = np.ones(len(alphas), bool); okBL = np.ones(len(alphas), bool)
    big_dB_neutral = 0; big_dB_allowed = 0
    for hi in range(3 ** 5):
        top = np.array([(hi // 3 ** (4 - j)) % 3 for j in range(5)]) - 1
        lo = np.indices([3] * 10).reshape(10, -1).T - 1
        V = np.hstack([np.tile(top, (lo.shape[0], 1)), lo]).astype(np.int64)
        V = V[~((V @ qi).any(1))]
        if not len(V):
            continue
        neutral += len(V)
        ch = (V @ QK.T) % 3                                   # (n, 4) check charges
        dB = (V @ B3) // 3; dL15 = V @ Lnum; nN = (-(V @ cc)) % 3; dL = (dL15 - nN) % 3; dBL = (dB - dL) % 3
        big_dB_neutral += int((np.abs(dB) >= 3).sum())
        A = (ch @ alphas.T) % 3                               # (n, 81)
        okB &= (A == (dB % 3)[:, None]).all(0); okL &= (A == dL[:, None]).all(0); okBL &= (A == dBL[:, None]).all(0)
        al = ~(ch.any(1))
        tot += int(al.sum()); big_dB_allowed += int((np.abs(dB[al]) >= 3).sum())
        for t in zip(dB[al], dL15[al], dL[al], dBL[al]):
            key = f"dB={t[0]} dL15={t[1]} dLmod3={t[2]} d(B-L)mod3={t[3]}"
            hist[key] = hist.get(key, 0) + 1
    sol = lambda ok: [a.tolist() for a in alphas[ok]]
    res[name] = dict(neutral=neutral, allowed=tot, histogram=hist, dB_mod3_as_check_combination=sol(okB), dL_mod3_as_check_combination=sol(okL),
                     dBL_mod3_as_check_combination=sol(okBL), neutral_with_absdB_ge3=big_dB_neutral, allowed_with_absdB_ge3=big_dB_allowed)
    print(f"{name}: neutral {neutral}, allowed {tot}", flush=True)
    for key, n in sorted(hist.items(), key=lambda x: -x[1])[:10]:
        print(f"   {key}: {n}", flush=True)
    print(f"   Delta B mod 3 = alpha.Q on all neutral ops for alpha in {sol(okB)}; Delta L mod 3: {sol(okL)}; Delta(B-L) mod 3: {sol(okBL)}", flush=True)
    print(f"   neutral ops with |dB| >= 3: {big_dB_neutral}; allowed: {big_dB_allowed}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12778_lepton.json"), "w"), indent=1)
