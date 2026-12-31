"""Pass 13164b: the border law outside galaxies, nothing fitted.
 1. clusters of galaxies: 84 points of the CLASH clusters (Tian et al. 2020, arXiv 2001.08340), read off the vector drawing of their figure 2
 2. does the unit of the law grow with the depth of the well?  one unit per SPARC galaxy against its speed; carried on to the speed of clusters
 3. does the unit change with the age of the world?  four points of Ciocan et al. 2026 as tabled by Alcock 2026 (arXiv 2609.38796): constant, following the growth rate H, or a power
usage: sky.py CLASH_FIG2a.pdf MassModels_Lelli2016c.mrt SPARC_Lelli2016c.mrt"""
import json
import re
import sys

import numpy as np

KPC = 3.0856775814913673e19


def clash(path):
    import fitz

    p = fitz.open(path)[0]
    lab = [(w[4], (w[0] + w[2]) / 2, (w[1] + w[3]) / 2) for w in p.get_text("words") if re.fullmatch(r"-?\d+\.\d", w[4])]
    big = [w for w in lab if -11.5 < float(w[0]) < -8.5]
    ys = {}
    for t, x, y in big:
        ys.setdefault(round(y / 4), []).append((float(t), x, y))
    row = max(ys.values(), key=len)
    xs = {}
    for t, x, y in big:
        xs.setdefault(round(x / 8), []).append((float(t), x, y))
    col = max(xs.values(), key=lambda v: len({a[2] for a in v}))
    fx, fy = np.polyfit([a[1] for a in row], [a[0] for a in row], 1), np.polyfit([a[2] for a in col], [a[0] for a in col], 1)
    names = {(0.0, 0.667, 0.0): "200", (1.0, 0.5, 0.0): "100", (0.0, 0.0, 1.0): "400", (0.5, 0.0, 0.5): "600", (1.0, 0.0, 0.0): "14"}
    P = []
    for d in p.get_drawings():
        if d["fill"] is None:
            continue
        c = tuple(round(v, 3) for v in d["fill"])
        r = d["rect"]
        if c in names and r.width < 22 and r.height < 22:
            x, y = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            P.append((names[c], float(np.polyval(fx, x)), float(np.polyval(fy, y))))
    # the legend repeats one marker of each kind in one column: take it out
    red = [round(q[1], 2) for q in P]
    leg = max(set(red), key=lambda v: len({q[0] for q in P if round(q[1], 2) == v}))
    P = [q for q in P if round(q[1], 2) != leg]
    return P, dict(x_ticks=len(row), y_ticks=len(col))


if __name__ == "__main__":
    out = {}
    P, info = clash(sys.argv[1])
    n = {k: sum(q[0] == k for q in P) for k in ("14", "100", "200", "400", "600")}
    P = [q for q in P if -12 < q[1] < -8 and -11.5 < q[2] < -7.5]
    b, o = np.array([q[1] for q in P]), np.array([q[2] for q in P])
    unit = 2 * o - b  # log10 of the unit if pull^2 = unit x Newton
    out["clusters"] = dict(points=n, ticks=info, slope=float(np.polyfit(b, o, 1)[0]), unit=float(10 ** np.median(unit)), scatter=float(np.std(o - 0.5 * b)), unit_by_radius={k: float(10 ** np.median(unit[[q[0] == k for q in P]])) for k in n if n[k]}, share_seen={k: float(np.median((10 ** (b - o))[[q[0] == k for q in P]])) for k in n if n[k]})
    f = lambda g, a: g / (1 - np.exp(-np.sqrt(g / a)))
    B = 10**b
    lit = f(B, 1.2e-10)
    out["clusters"]["pull_missing_with_galaxy_unit"] = {k: float(np.median((10**o / lit)[[q[0] == k for q in P]])) for k in n if n[k]}
    out["clusters"]["seen"] = [[q[1], q[2]] for q in P]
    print(out["clusters"])
    good = {}
    for l in open(sys.argv[3], encoding="latin1"):
        w = l.split()
        if len(w) >= 18:
            try:
                good[w[0]] = (float(w[5]), int(w[17]), float(w[15]))
            except ValueError:
                pass
    G = {}
    for l in open(sys.argv[2], encoding="latin1"):
        w = l.split()
        if len(w) != 10:
            continue
        try:
            D, R, V, e, gas, disk, bul = map(float, w[1:8])
        except ValueError:
            continue
        i, q, vf = good.get(w[0], (0, 9, 0))
        if i < 30 or q > 2 or V <= 0 or e / V > 0.1:
            continue
        c = (gas * abs(gas) + 0.5 * disk * abs(disk) + 0.7 * bul * abs(bul)) * 1e6 / R / KPC
        if 0 < c < 3e-11:
            G.setdefault(w[0], []).append((c, V * V * 1e6 / R / KPC, V))
    X = []
    for k, v in G.items():
        v = np.array(v)
        if len(v) < 3:
            continue
        grid = np.linspace(-12, -8, 401)
        miss = [np.median(np.log10(v[:, 1] / f(v[:, 0], 10**g))) for g in grid]
        X.append((np.log10(np.median(v[:, 2])), grid[np.argmin(np.abs(miss))]))
    X = np.array(X)
    r = np.random.default_rng(0)
    B = [np.polyfit(*X[r.integers(0, len(X), len(X))].T, 1) for _ in range(1000)]
    sl, c = np.polyfit(X[:, 0], X[:, 1], 1)
    at = np.array([np.polyval(q, 3.15) for q in B])  # clusters: stars move ~ 1400 km/s
    out["depth"] = dict(galaxies=len(X), unit_grows_as_speed_to_the=float(sl), error=float(np.std([q[0] for q in B])), median_unit=float(10 ** np.median(X[:, 1])), carried_to_cluster_speed=float(10 ** np.polyval([sl, c], 3.15)), range=[float(10 ** np.quantile(at, 0.16)), float(10 ** np.quantile(at, 0.84))], speeds=[float(10 ** X[:, 0].min()), float(10 ** X[:, 0].max())])
    print(out["depth"])
    z = np.array([0.503, 0.825, 1.047, 1.276])
    a, s = np.array([1.99, 2.2, 2.571, 2.71]), np.array([0.0855, 0.105, 0.112, 0.136])
    H = np.sqrt(0.315 * (1 + z) ** 3 + 0.685)
    fit = lambda m, a, s, z0: (lambda A: (float(A), float((((a - A * m) / s) ** 2).sum())))((a * m / s**2).sum() / (m * m / s**2).sum())
    age = dict(no_change=fit(np.ones(4), a, s, 0), follows_growth=fit(H, a, s, 0), matter=fit((1 + z) ** 1.5, a, s, 0), half_growth=fit(np.sqrt(H), a, s, 0))
    # carried back to today: what each says for z = 0, against the galaxies nearby
    out["age"] = {k: dict(today=v[0], chi2=v[1], free=3) for k, v in age.items()}
    out["age"]["nearby_measured"] = 1.2
    out["age"]["c_H0_over_2pi"] = 1.04
    print(out["age"])
    json.dump(out, open("../data/toe_pass13164_sky.json", "w"), indent=1)
