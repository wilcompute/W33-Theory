r"""Pass 12794 (3): disclinations as colour holonomies under colour-spin locking (colours = helicity states of a colour spin-1).
A vertex (or face) of degree d in a lattice of ideal degree d0 is a wedge disclination of Frank angle theta = (d0 - d) * 360/d0 degrees; parallel
transport around it rotates frames by theta, and colour-spin locking turns that into U = diag(e^{i theta}, 1, e^{-i theta}), so
C_J = |A0 + A1 (1 + 2 cos 2 theta)| (Pass 12793).  Tabulate by lattice and degree.  Also the frame holonomy is checked by explicitly composing
link rotations around a discrete cone (a wedge of k sectors of angle 360/d0 glued: holonomy = rotation by (d0 - k) * 360/d0).
usage: py -3 analysis/explore_pass12794_disclination.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
A0, A1 = 247 / 240, 245 / 240
def CJ(th): return abs(A0 + A1 * (1 + 2 * np.cos(2 * th)))
def holonomy(d0, k):
    """compose the in-plane frame rotations of k wedge sectors (each of opening 2pi/d0) around a cone apex: parallel transport across each
    sector rotates the local frame by -2pi/d0 relative to the sector axes; closing the loop leaves R(2pi - k*2pi/d0)."""
    R = np.eye(2); a = 2 * np.pi / d0
    for _ in range(k): R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ R
    return float(np.mod(np.arctan2(R[1, 0], R[0, 0]) - 0.0, 2 * np.pi))         # total rotation k*a; holonomy = 2pi - k*a (mod 2pi)
out = {}
for name, d0 in (("triangular (d0 = 6)", 6), ("square (d0 = 4)", 4), ("honeycomb faces (6-rings, d0 = 6)", 6)):
    rows = []
    for d in range(3, 10):
        th_formula = np.radians((d0 - d) * 360 / d0)
        th_comp = 2 * np.pi - holonomy(d0, d)                                # composed: k = d sectors
        assert abs(np.cos(th_comp) - np.cos(th_formula)) < 1e-12
        c = CJ(th_formula); tag = "cage" if c < 0.01 else ("filter" if abs(c - A0) < 1e-9 else ("none" if abs(c - 4.0916667) < 1e-6 else "partial"))
        rows.append(dict(degree=d, frank_deg=(d0 - d) * 360 / d0, trU2=float(1 + 2 * np.cos(2 * th_formula)), C_J=float(c), effect=tag))
    out[name] = rows
    print(name, [(r["degree"], r["effect"]) for r in rows])
rules = {"triangular": "filter iff degree != 0 mod 3, else nothing", "square": "cage (C_J = 1/120) iff degree odd, else nothing"}
json.dump(dict(table=out, rules=rules), open(os.path.join(ROOT, "data", "explore_pass12794_disclination.json"), "w"), indent=1)
# (Pass 12795) winding number around a defect: a path winding n times picks up U^n, so the logical loop amplitude is |A0 + A1 tr(U^{2n})|
wind = {}
for name, th in (("90 deg (square, odd degree)", 90), ("60 deg (triangular, degree 5/7)", 60), ("120 deg (triangular, degree 4/8)", 120), ("45 deg (octagonal)", 45)):
    wind[name] = [dict(n=n, C_J=float(CJ(np.radians(n * th)))) for n in range(1, 7)]
    print(name, [(w["n"], round(w["C_J"], 4)) for w in wind[name]])
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12794_disclination.json"))); d["winding"] = wind
d["winding_rules"] = {"90": "odd windings cage (1/120), even windings free (4.09)", "60/120": "windings n != 0 mod 3 filter, n = 0 mod 3 free"}
json.dump(d, open(os.path.join(ROOT, "data", "explore_pass12794_disclination.json"), "w"), indent=1)
