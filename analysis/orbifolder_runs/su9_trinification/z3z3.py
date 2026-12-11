import numpy as np, random
from fractions import Fraction as F
def inE8(x):
    x = np.array(x)
    if np.allclose(x, np.round(x)): return int(round(x.sum())) % 2 == 0
    y = x - 0.5
    return np.allclose(y, np.round(y)) and int(round(x.sum())) % 2 == 0
isint = lambda x: abs(x - round(x)) < 1e-9
v1 = np.array([1/3, 0, -1/3]); v2 = np.array([1/3, -1/3, 0])
vals = [0, 1/3, -1/3, 2/3, -2/3]
random.seed(128601)
def rnd(): return np.array([random.choice(vals) if random.random() < 0.5 else 0 for _ in range(16)])
cands, seen = [], set()
tries = 0
while len(cands) < 300 and tries < 3_000_000:
    tries += 1
    V1, V2 = rnd(), rnd()
    if not (inE8(3 * V1[:8]) and inE8(3 * V1[8:]) and inE8(3 * V2[:8]) and inE8(3 * V2[8:])): continue
    if not (isint(3 * (V1 @ V1 - v1 @ v1) / 2) and isint(3 * (V2 @ V2 - v2 @ v2) / 2) and isint(3 * (V1 @ V2 - v1 @ v2))): continue
    k = (tuple(np.round(V1 * 3).astype(int)), tuple(np.round(V2 * 3).astype(int)))
    if k in seen: continue
    seen.add(k); cands.append((V1, V2))
print(len(cands), tries)
def row(v): return ' '.join(f'{F(x).limit_denominator(3).numerator}/{F(x).limit_denominator(3).denominator}' for x in v)
z = np.zeros(16); out = ''
for i, (V1, V2) in enumerate(cands):
    rows = [V1, V2] + [z] * 6
    out += f"begin model\nLabel:ZZ_{i}\nSpaceGroup:Geometry/Geometry_Z3xZ3_SU3^3.txt\nLattice:E8xE8\nShifts and Wilsonlines:\n" + '\n'.join(row(r) for r in rows) + "\nend model\n\n"
open('models_z3z3.txt', 'w').write(out)
