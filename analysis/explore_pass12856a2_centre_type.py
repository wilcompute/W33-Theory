r"""Pass 12856a2 -- type of the Heisenberg centre inside the gauge translations of a trinification t through P: split T(t)
into the three SU(3) axes (T & W(A2)_i) and give the axis-support of every element of H(P) & T(t)."""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12856a_heisenberg_vs_gauge.py')).read().split("rel = {}")[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
t = Pl[0]
stabL, WA, T = line_side(t)
Ss = {key(M) for M in stabL}
R = [r for r in roots if key(reflm(r)) in Ss]
# split the 18 roots into three A2 systems (connected components of non-orthogonality)
comps = []
for r in R:
    for c in comps:
        if any(int(np.array(r) @ A @ np.array(s)) != 0 for s in c): c.append(r); break
    else: comps.append([r])
# merge (in case)
merged = True
while merged:
    merged = False
    for i in range(len(comps)):
        for j in range(i + 1, len(comps)):
            if any(int(np.array(r) @ A @ np.array(s)) != 0 for r in comps[i] for s in comps[j]):
                comps[i] += comps.pop(j); merged = True; break
        if merged: break
out = {'A2_components': [len(c) for c in comps]}
WAi = [closure([reflm(r) for r in c]) for c in comps]
axes = [set(T) & set(Wi) for Wi in WAi]
out['axis_subgroup_orders'] = [len(a) for a in axes]
# coordinates of a translation: decompose g = g1 g2 g3 with gi in axis i
ax = [[WAi[i][k] for k in axes[i]] for i in range(3)]
coord = {}
for i1, a in enumerate(ax[0]):
    for i2, b in enumerate(ax[1]):
        for i3, c in enumerate(ax[2]):
            coord[key(a @ b @ c)] = (key(a) != key(I6), key(b) != key(I6), key(c) != key(I6))
HT = [k for k in H if k in T]
out['support_sizes_of_H_and_T'] = sorted(sum(coord[k]) for k in HT)
out['centre_support'] = [sum(coord[key(M)]) for M in Z if key(M) != key(I6)]
out['centre_axes'] = [list(map(int, coord[key(M)])) for M in Z if key(M) != key(I6)]
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12856a2_centre_type.json'), 'w'), indent=1)
