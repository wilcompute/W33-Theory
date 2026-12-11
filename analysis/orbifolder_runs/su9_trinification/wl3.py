import numpy as np, itertools, random
from fractions import Fraction as F
def inE8(x):
    x = np.array(x)
    if np.allclose(x, np.round(x)): return int(round(x.sum())) % 2 == 0
    y = x - 0.5
    return np.allclose(y, np.round(y)) and int(round(x.sum())) % 2 == 0
isint = lambda x: abs(x - round(x)) < 1e-9
t = 1/3
V = np.array([t, t, -2*t] + [0]*13); A = np.array([0]*5 + [t, t, 2*t] + [0]*8)
B = np.array([0, 0, 0, t, 2*t, 2*t, 2*t, t, 2*t] + [0]*7)
vals = [0, t, -t, 2*t, -2*t]
random.seed(12860)
cands, seen = [], set()
while len(cands) < 160:
    a = [random.choice(vals) for _ in range(5)]
    h = [random.choice(vals) if random.random() < 0.4 else 0 for _ in range(8)]
    C = np.array([0, 0, 0] + a + h)
    if not C.any() or not (inE8(3 * C[:8]) and inE8(3 * C[8:])): continue
    if not (isint(3 * C @ C / 2) and isint(3 * V @ C) and isint(3 * A @ C) and isint(3 * B @ C)): continue
    k = tuple(np.round(C * 3).astype(int))
    if k in seen: continue
    seen.add(k); cands.append(C)
def row(v): return ' '.join(f'{F(x).limit_denominator(3).numerator}/{F(x).limit_denominator(3).denominator}' for x in v)
z = np.zeros(16); out = ''
for i, C in enumerate(cands):
    rows = [V, z, A, A, B, B, C, C]
    out += f"begin model\nLabel:W3_{i}\nSpaceGroup:Geometry/Geometry_Z3_SU3^3.txt\nLattice:E8xE8\nShifts and Wilsonlines:\n" + '\n'.join(row(r) for r in rows) + "\nend model\n\n"
open('models_wl3.txt', 'w').write(out); print(len(cands))
