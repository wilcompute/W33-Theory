"""Pass 13176 B: the six special relative phases of 13175 (meet6) and the six vacuum rays of the parallel packet vacuum_flags_20261231, h_j = w^(p j^2 + k j).  Same set?
 Our phases: copy order (0,1,2) gets (1, e^{i pi a/3}, e^{i pi b/3}).  And: sea of matter for each of the 36, equal heights in arrow N of every copy, all allowed meetings of equal strength."""
import json
from itertools import product
import numpy as np
from toe_pass13174_meet import A, order, kind, N
R = json.load(open("../data/toe_pass13175_meet6.json")); w = np.exp(2j * np.pi / 3)
ours = {(r["a"], r["b"]) for r in R if r["three_kinds"] == 27}; same = {(r["a"], r["b"]) for r in R if r["total"] == 45}
norm = lambda v: tuple(np.round(np.angle(v / v[0]) * 3 / np.pi).astype(int) % 6)[1:]
rays = {norm(np.array([w ** (p * j * j + k * j) for j in range(3)])) for p in (1, 2) for k in range(3)}; free = {norm(np.array([w ** (k * j) for j in range(3)])) for k in range(3)}
print("six special", sorted(ours), "\nsix rays   ", sorted(rays), "\nthree max  ", sorted(same), "\nfourier    ", sorted(free))
shift = [s for s in product(range(6), repeat=2) if {((a + s[0]) % 6, (b + s[1]) % 6) for a, b in rays} == ours]; print("equal after a fixed shift of the reference:", shift, "same shift sends fourier to the three:", [s for s in shift if {((a + s[0]) % 6, (b + s[1]) % 6) for a, b in free} == same])
k = np.linspace(0, 1, 801); f = lambda m: np.trapezoid(k ** 2 * (np.sqrt(k ** 2 + m * m) - k), k); rows = []
for a, b in product(range(6), repeat=2):
    B = [A[order[0]], np.exp(1j * np.pi * a / 3) * A[order[1]], np.exp(1j * np.pi * b / 3) * A[order[2]]]; Z = np.concatenate(B); M = np.zeros((81, 81))
    for p in range(3): M += np.abs(Z[:, None] + Z[None] + B[p][N]).max(-1) < 1e-6
    s = np.linalg.svd(M, compute_uv=False); rows.append(dict(a=a, b=b, set="six" if (a, b) in ours else "three" if (a, b) in same else "rest", heavy=int((s > 1e-6).sum()), values=sorted({round(float(x), 3) for x in s}), energy=-float(sum(f(x * .5 / np.sqrt(1)) for x in s)), energy_fixed=-float(sum(f(x * .5) for x in s * np.sqrt(30 / (s ** 2).sum())))))
for t in ("six", "three", "rest"): x = [r for r in rows if r["set"] == t]; print(t, len(x), {(r["heavy"], tuple(r["values"]), round(r["energy"], 4)) for r in x})
json.dump(dict(six=sorted(map(list, ours)), rays=sorted([int(y) for y in x] for x in rays), shift=shift, rows=rows), open("../data/toe_pass13176_six.json", "w"), indent=1)
