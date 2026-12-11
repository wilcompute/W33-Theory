r"""Pass 12854f -- all inequivalent Z6 hidden shifts V (6V in E8) breaking E8 -> SU(3) x SO(10) x U(1).
Class invariant: the sorted multiset {V.alpha mod 1 : alpha in the 240 roots} (W(E8)- and lattice-invariant).  Unbroken roots
= those with V.alpha in Z; keep V with exactly 46 unbroken roots forming A2 + D5.  Random sampling of 6V over E8 vectors with
small entries; report the classes with a representative, V^2 mod 1/3 (modular-invariance budget) and the resulting
constraint on the visible shift."""
import json, os, itertools, random
from fractions import Fraction as F
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
R2 = []
for i, j in itertools.combinations(range(8), 2):
    for s1 in (1, -1):
        for s2 in (1, -1):
            v = [0] * 8; v[i] = 2 * s1; v[j] = 2 * s2; R2.append(v)
for signs in itertools.product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0: R2.append(list(signs))
R2 = np.array(R2)
def classify(a2):   # a2 = 12 V as integer vector (12V; since V = a/6 with a possibly half-integer -> 12V integer)
    d = R2 @ a2                     # = 24 V.alpha
    m = np.mod(d, 24)
    key = tuple(sorted(int(x) for x in m))
    unbroken = R2[m == 0]
    return key, unbroken
def rank_type(U):
    if len(U) == 0: return ()
    f = np.array([1e3, 1.3e2, 17.1, 2.33, 0.311, 0.0417, 0.00523, 0.000711])
    pos = [r for r in U if r @ f > 0]; S = set(map(tuple, pos))
    simple = [r for r in pos if not any(tuple(r - p) in S for p in pos if tuple(p) != tuple(r))]
    Sm = np.array(simple); C = (Sm @ Sm.T) // 4; n = len(simple)
    seen = set(); comps = []
    for i in range(n):
        if i in seen: continue
        st = [i]; comp = []
        while st:
            x = st.pop()
            if x in seen: continue
            seen.add(x); comp.append(x); st += [y for y in range(n) if C[x][y] == -1]
        comps.append(len(comp))
    return tuple(sorted(comps)), len(pos)
rng = random.Random(4); classes = {}
for t in range(400000):
    half = rng.random() < 0.5
    if half: a = [2 * rng.randint(-6, 5) + 1 for _ in range(8)]    # 2*(6V) entries odd
    else: a = [2 * rng.randint(-6, 6) for _ in range(8)]
    if (sum(a) // 2) % 2: continue                                     # 6V in E8: sum even
    key, U = classify(np.array(a))
    if len(U) != 46: continue
    typ = rank_type(U)
    if typ != ((2, 5), 23): continue
    if key not in classes:
        V = [F(x, 12) for x in a]
        classes[key] = dict(V=[str(x) for x in V], V2_mod_third=str(sum(x * x for x in V) % F(1, 3)), count=0)
    classes[key]['count'] += 1
res = {'samples': 400000, 'n_classes_SU3xSO10xU1': len(classes), 'classes': list(classes.values())}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854f_hidden_shift_classes.json'), 'w'), indent=1)
