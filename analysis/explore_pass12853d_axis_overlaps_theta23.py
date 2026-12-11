r"""Pass 12853d -- which icosahedral axis overlaps can give |U_tau3|^2?  If the heaviest charged lepton and the heaviest neutrino
are fixed along icosahedral rotation axes (orders 2, 3, 5: 15, 10, 6 axes), |U_tau3|^2 = cos^2(angle between the axes) and
sin^2 th23 = 1 - |U_tau3|^2 / cos^2 th13.  Enumerate all distinct cos^2 values for every pair of axis types and evaluate the
NuFIT 6.1 one-dimensional Delta chi^2(sin^2 th23) (NO, with/without atmospheric tables; data: www.nu-fit.org)."""
import json, os, sys, lzma, itertools, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
phi = (1 + 5 ** 0.5) / 2
verts = []
for s1 in (1, -1):
    for s2 in (1, -1):
        for v in ((0, s1, s2 * phi), (s1, s2 * phi, 0), (s2 * phi, 0, s1)): verts.append(np.array(v, float))
V = [v / np.linalg.norm(v) for v in verts]
def uniq_axes(vs):
    out = []
    for v in vs:
        v = v / np.linalg.norm(v)
        if not any(abs(abs(v @ u) - 1) < 1e-9 for u in out): out.append(v)
    return out
ax5 = uniq_axes(V)
edges = [(i, j) for i, j in itertools.combinations(range(12), 2) if abs(np.linalg.norm(verts[i] - verts[j]) - 2) < 1e-9]
ax2 = uniq_axes([verts[i] + verts[j] for i, j in edges])
faces = [t for t in itertools.combinations(range(12), 3) if all((i, j) in edges or (j, i) in edges for i, j in itertools.combinations(t, 2))]
ax3 = uniq_axes([verts[a] + verts[b] + verts[c] for a, b, c in faces])
axes = {'2': ax2, '3': ax3, '5': ax5}
assert (len(ax2), len(ax3), len(ax5)) == (15, 10, 6)
vals = {}
for (na, A), (nb, B) in itertools.combinations_with_replacement(axes.items(), 2):
    s = sorted({round(float((a @ b) ** 2), 6) for a in A for b in B if not (na == nb and abs(abs(a @ b) - 1) < 1e-9)})
    vals['%s-%s' % (na, nb)] = s
def section(fn, header):
    out = []; on = False
    for l in lzma.open(fn, 'rt'):
        if l.startswith('#'): on = l.startswith('# ' + header); continue
        if on and l.strip(): out.append([float(x) for x in l.split()])
    return np.array(out)
res = {'cos2_values': vals}
s13 = 0.0225
for tag, fn in (('TBoff', sys.argv[1]), ('TByes', sys.argv[2])):
    t = section(fn, 'T23 projection'); f = lambda x: float(np.interp(x, t[:, 0], t[:, 1]))
    best = []
    for k, ss in vals.items():
        for c2 in ss:
            s23 = 1 - c2 / (1 - s13)
            if 0.25 <= s23 <= 0.75: best.append((round(f(s23), 3), k, c2, round(s23, 4)))
    best.sort(); res[tag] = dict(ranked=[dict(dchi2=b[0], axes=b[1], Utau3_sq=b[2], s23=b[3]) for b in best[:6]])
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12853d_axis_overlaps_theta23.json'), 'w'), indent=1)
