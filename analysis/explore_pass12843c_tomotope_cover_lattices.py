r"""Pass 12843c -- which period lattices give tomotope covers, and which does the fermion vacuum energy select?
The tomotope is a quotient of the tetrahedral-octahedral honeycomb (vertex set D3) through Q_1 = honeycomb / 2Z^3
(Monson-Pellicer-Williams Q_k use period 2kZ^3, cubic).  Any period lattice L inside 2Z^3 that is invariant under the
full point group B3 (signed permutations) gives a toroidal quotient with the same local flag structure covering Q_1.
(1) Enumerate ALL B3-invariant sublattices of Z^3 with index <= 4096 (Hermite normal forms) and classify them.
(2) Exact first Laplacian gap of the FCC-carrier quotients D3/L for L = 2kZ^3, 2kD3, 2kD3* (continuum-normalised),
    and the exact-Ewald Epstein energies per unit covolume from pass 12833 (FCC 15.9621 < BCC 15.9719 < SC 16.5323).
"""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
B3 = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        M = np.zeros((3, 3), int)
        for i in range(3): M[i, perm[i]] = sg[i]
        B3.append(M)
def in_lattice(H, v):  # H upper-triangular HNF rows basis; solve
    x = v.astype(float).copy()
    for i in range(3):
        c = x[i] / H[i, i]
        if abs(c - round(c)) > 1e-9: return False
        x = x - round(c) * H[i]
    return np.allclose(x, 0)
found = []
for a in range(1, 17):
    for b in range(1, 17):
        for c in range(1, 17):
            det = a * b * c
            if det > 4096: continue
            for h12 in range(b):
                for h13 in range(c):
                    for h23 in range(c):
                        H = np.array([[a, 0, 0], [0, b, 0], [0, 0, c]])  # rows: basis vectors (lower-triangular HNF)
                        H = np.array([[a, h12, h13], [0, b, h23], [0, 0, c]])
                        if all(in_lattice(H, M @ H[r]) for M in B3 for r in range(3)):
                            found.append((det, H.tolist()))
def classify(H):
    H = np.array(H); g = np.gcd.reduce(np.abs(H).flatten()[np.abs(H).flatten() > 0])
    K = H // g if np.all(H % g == 0) else H
    det = abs(round(np.linalg.det(K)))
    return {1: "cubic", 2: "FCC (D3)", 4: "BCC (D3*)"}.get(det, f"other det {det}"), int(g)
cls = {}
for det, H in found:
    t, g = classify(H); cls.setdefault(t, []).append((det, g))
summary = {t: sorted(set(v)) [:12] for t, v in cls.items()}
print("B3-invariant sublattices:", {t: len(v) for t, v in cls.items()})
# which lie inside 2Z^3 (tomotope covers through Q_1)
inside = {}
for det, H in found:
    if np.all(np.array(H) % 2 == 0):
        t, g = classify(H); inside.setdefault(t, []).append(det)
print("inside 2Z^3:", {t: sorted(v)[:8] for t, v in inside.items()})
# exact Laplacian gaps of D3/L, continuum-normalised (lambda/4 -> |p|^2), at equal covolume V
def gap(Lbasis):
    Lb = np.array(Lbasis, float); dual = 2 * np.pi * np.linalg.inv(Lb).T
    best = 1e9
    for n in itertools.product(range(-3, 4), repeat=3):
        if not any(n): continue
        p = np.array(n) @ dual
        lam = 12 - 4 * (np.cos(p[0]) * np.cos(p[1]) + np.cos(p[1]) * np.cos(p[2]) + np.cos(p[0]) * np.cos(p[2]))
        if lam > 1e-9: best = min(best, lam / 4)
    return best
rows = []
for k in (2, 4, 8, 16):
    for name, B in (("cubic 2kZ3", 2 * k * np.eye(3)), ("FCC 2kD3", 2 * k * np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]])),
                    ("BCC 2kD3*", 2 * k * np.array([[1, 0, 0], [0, 1, 0], [.5, .5, .5]]))):
        if name.startswith("BCC") and k % 2: continue
        V = abs(np.linalg.det(B)); rows.append(dict(k=k, lattice=name, vertices=int(round(V / 2)), gap_times_V23=float(gap(B) * V ** (2 / 3))))
for r in rows: print(r)
out = dict(B3_invariant_types={t: len(v) for t, v in cls.items()}, examples=summary, inside_2Z3={t: sorted(v)[:10] for t, v in inside.items()},
           gaps=rows, epstein_per_unit_covolume=dict(FCC=15.9621, BCC=15.9719, SC=16.5323))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12843c_tomotope_cover_lattices.json"), "w"), indent=1)
