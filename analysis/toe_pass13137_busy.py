"""Pass 13137f: where does the price of a partner come from?  Contest of 1..4 parents as in 13136d, but no price is written in.
Instead a text that takes part in a birth is busy for b rounds (exponential) and cannot take part in another.  A free place asks a
first parent; that one looks for its partners, among the neighbours, by quality; if a chosen one is busy, the birth fails.
mode 0: all parents are busy afterwards;  mode 1: only the first."""
import json
from multiprocessing import Pool

import numpy as np
from numba import njit  # noqa: F401

src = open(__file__.replace("13137_busy", "13135_price"), encoding="utf-8").read()
src = src[: src.index("W = {")].replace("cache=True", "cache=False")
src = src.replace("w = np.zeros(8)\n", "w = np.zeros(8)\n    until = np.zeros(N)\n    tried = np.zeros(hmax + 1)\n    fail = np.zeros(hmax + 1)\n", 1)
src = src.replace("        for _ in range(N):\n            i = np.random.randint(N)\n", "        for u_ in range(N):\n            i = np.random.randint(N)\n            now = t + u_ / N\n", 1)
src = src.replace("(1 + care * (hab[nb[i, a]] > 1))", "(until[nb[i, a]] <= now)")
src = src.replace("            h = 1\n            q = 0\n", "            if tot <= 0:\n                continue\n            h = 1\n            q = 0\n            miss = False\n", 1)
src = src.replace("                    h = hab[ps[0]]\n", "                    h = hab[ps[0]]\n                    tot = 0.0\n                    for a in range(8):\n                        w[a] = np.exp(k * (fit[nb[i, a]] - G))\n                        tot += w[a]\n                elif until[ps[q]] > now:\n                    miss = True\n", 1)
src = src.replace("            if h > 1 and np.random.random() < cost:", "            if t >= T // 2:\n                tried[h] += 1\n                fail[h] += miss\n            if miss:\n                continue\n            for z in range(h if cost == 0 else 1):\n                until[ps[z]] = now - care * np.log(np.random.random())\n            if False:", 1)
src = src.replace("    return hist\n", "    hist[:, 0] += 0\n    print_ = fail / np.maximum(tried, 1)\n    return hist, print_\n", 1)
src = src.replace("h = run(", "h, fl = run(").replace('return dict(world=nm,', 'return dict(world=nm, fail=fl[1:].tolist(),')
exec(src)

if __name__ == "__main__":
    W = {"moving goal": (40, 0.3, 5, 0), "long texts": (200, 0.3, 5, 0)}
    B = (0.0, 0.03, 0.1, 0.3, 1.0)
    J = [(n, *w, c, b, 4, s) for s in range(3) for n, w in W.items() for c in (0.0, 1.0) for b in B if b or not c]
    with Pool(4) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open("../data/toe_pass13137_busy.json", "w"), indent=1)
    for n in W:
        for c in (0.0, 1.0):
            for b in B:
                q = [r for r in R if (r["world"], r["cost"], r["care"]) == (n, c, b)]
                if q:
                    print(n, "busy:", "first only" if c else "all", "for", b, "shares", np.round(np.mean([r["share"] for r in q], 0), 2).tolist(), "leaders", [int(np.argmax(r["share"])) + 1 for r in q], "failed births", np.round(np.mean([r["fail"] for r in q], 0), 2).tolist(), flush=True)
