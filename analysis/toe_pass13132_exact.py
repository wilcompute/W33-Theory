"""Pass 13132f: what should the strip of 13132d show?  Exact: plain field on a grid of spacing a, rings of RING/a places, strip of l/a places in an endless direction; every sideways wave is a chain with its own mass (13131c)."""
import json, numpy as np
from toe_pass13131_line import chain
RING = .6; IR = 2.7


def strip(d, l, a):
    m = round(RING / a); k = 4 * np.sin(np.pi * np.arange(m) / m)**2; K = k if d == 3 else np.add.outer(k, k).ravel(); u, c = np.unique(np.round(K, 9), return_counts=True); n = max(1, round(l / a)); return float(sum(cc * chain(n, np.sqrt(x + (IR * a)**2), 4000) for x, cc in zip(u, c)))


if __name__ == "__main__":
    LS = (.2, .3, .4, .5, .6); out = {}
    for d in (3, 4):
        for a in (.1, .05, .1 / 3): z = [strip(d, l, a) for l in LS]; out[f"{d},{a:.3f}"] = z; print(d, round(a, 3), np.round(z, 2), "relative to .5", np.round(np.array(z) / z[3], 3))
    json.dump(dict(l=LS, records=out), open("data/toe_pass13132_exact.json", "w"), indent=1)
