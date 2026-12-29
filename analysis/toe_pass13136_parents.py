"""Pass 13136d: why two parents?  Contest of 1, 2, 3, 4 parents (world of 13135b, letters shared freely), but every parent beyond the
first makes children rarer: factor (1-a) per extra parent (finding and winning a further partner takes time).
Who leads at which price a?"""
import json
from multiprocessing import Pool

import numpy as np
from numba import njit  # noqa: F401

src = open(__file__.replace("13136_parents", "13135_price"), encoding="utf-8").read()
src = src[: src.index("W = {")].replace("(1 + care * (hab[nb[i, a]] > 1))", "(1.0 - care) ** (hab[nb[i, a]] - 1)").replace("cache=True", "cache=False")
exec(src)

if __name__ == "__main__":
    W = {"moving goal": (40, 0.3, 5, 0), "long texts": (200, 0.3, 5, 0)}
    A = (0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5)
    J = [(n, *w, 0.0, a, 4, s) for s in range(3) for n, w in W.items() for a in A]
    with Pool(6) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13136_parents.json", "w"), indent=1)
    for n in W:
        for a in A:
            q = [r["share"] for r in R if (r["world"], r["care"]) == (n, a)]
            print(n, "price per parent", a, "mean shares", np.round(np.mean(q, 0), 2).tolist(), "leaders", [int(np.argmax(x)) + 1 for x in q], flush=True)
