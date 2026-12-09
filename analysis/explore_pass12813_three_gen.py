r"""Pass 12813f -- an explicit three-generation SU(3)^3 trinification model in the heterotic Z3 orbifold with two Wilson lines:
locate a configuration with net (3,3b,1)+(1,3,3b)+(3b,1,3) index 3 and record where the families come from."""
import json, os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12813_z3orbifold as m
V = np.zeros(16); V[:3] = [1 / 3, 1 / 3, -2 / 3]; z = np.zeros(16)
g0, _, _ = m.spectrum(V, (z, z, z)); e6 = [c for c in m.components(g0) if len(c) == 72][0]
cand = m.E8[(m.N2 > 0) & (m.N2 <= 8)] / 3.0
found = [x for x in cand if m.isint(3 * (V[:8] @ x)) and len(e6[m.isint(e6[:, :8] @ x)]) == 18]
hid = sorted(m.E8[(m.N2 > 0) & (m.N2 <= 8)] / 3.0, key=lambda y: y @ y)[:300]
a1 = next(np.hstack([x, h]) for x in found for h in hid if m.modular_ok(V, [np.hstack([x, h])]))
keep = m.isint(e6[:, :8] @ a1[:8])
same = [x for x in found if np.array_equal(m.isint(e6[:, :8] @ x), keep) and not np.allclose(x, a1[:8])]
def frames_of(g):
    a2s = [c for c in m.components(g) if len(c) == 6 and np.linalg.norm(c[:, 8:]) < 1e-6]
    tri = [c for c in a2s if np.linalg.matrix_rank(np.vstack([e6[:, :8], c[:, :8]])) == 6]
    return [m.su3_frame(c) for c in tri] if len(tri) == 3 else None
def sector_counts(ws, fr, mult):
    c = {}
    for w in ws:
        lab = tuple(m.label(w, f) for f in fr); c[lab] = c.get(lab, 0) + mult
    return c
def bif(c):
    def l(i, x, j, y):
        t = ["1"] * 3; t[i] = x; t[j] = y; return tuple(t)
    out = []
    for i, j in [(0, 1), (1, 2), (2, 0)]:
        a = c.get(l(i, "3", j, "3b"), 0) - c.get(l(i, "3b", j, "3"), 0); b = c.get(l(i, "3", j, "3"), 0) - c.get(l(i, "3b", j, "3b"), 0)
        out.append((a, b))
    return out
res = None
for x in same:
    for h in hid:
        a3 = np.hstack([x, h])
        if not m.modular_ok(V, [a1, a3]): continue
        g, u, tw = m.spectrum(V, (a1, a3, z)); fr = frames_of(g)
        if fr is None: break
        tot = sector_counts(u, fr, 3)
        for n, (s0, s1) in tw.items():
            for k, v in sector_counts(s0, fr, 1).items(): tot[k] = tot.get(k, 0) + v
            for k, v in sector_counts(s1, fr, 3).items(): tot[k] = tot.get(k, 0) + v
        B = bif(tot)
        mags = [abs(a) if a else abs(b) for a, b in B]; mixed = any(a and b for a, b in B)
        if mags == [27, 27, 27] and not mixed:
            # per-sector breakdown
            br = {"untwisted": [abs(a) + abs(b) for a, b in bif(sector_counts(u, fr, 3))]}
            for n, (s0, s1) in tw.items():
                c = sector_counts(s0, fr, 1)
                for k, v in sector_counts(s1, fr, 3).items(): c[k] = c.get(k, 0) + v
                bb = [abs(a) + abs(b) for a, b in bif(c)]
                if any(bb): br[str(n)] = bb
            comps = sorted(len(c) for c in m.components(g))
            res = dict(V=V.tolist(), a1=a1.tolist(), a3=a3.tolist(), gauge_root_components=comps, gauge_rank=16,
                       net_bifundamentals=B, generations=3, sector_breakdown=br, modular=m.modular_ok(V, [a1, a3]))
            break
        break
    if res: break
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12813_three_gen.json"), "w"), indent=1)
