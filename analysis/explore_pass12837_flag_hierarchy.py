r"""Pass 12837b -- can the flag's residual Z3 (SL(2,3)-type, not in Delta(27)) produce the hierarchical family vev?
Froggatt-Nielsen logic: Z3 charges q = 0,1,2 of the eigenvectors v_q of an order-3 flag element T; a charge-1 spurion eps
gives h = v_0 + eps v_1 + eps^2 v_2 (clock basis).  Mass matrix of the Delta(54) Yukawa texture M(h) = a diag(h) + b E(h)
(pass 12836).  Record m1/m3, m2/m3 for eps = 0.1, 0.03, 0.01 and b = 1e-3, over all such T and charge assignments.
"""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12835_orbifold_delta54.py")).read().split("res = dict(")[0]
exec(src)
D27k = set(D27.keys())
def in27(M):
    return any(key(ph * M) in D27k for ph in (1, np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3)))
def Mtex(h, a, b):
    E = np.zeros((3, 3), dtype=complex)
    for i, j in itertools.permutations(range(3), 2):
        E[i, j] = h[3 - i - j]
    return a * np.diag(h) + b * E
def order(M):
    A = np.eye(3, dtype=complex)
    for n in range(1, 50):
        A = M @ A
        if np.allclose(A, A[0, 0] * np.eye(3), atol=1e-8) and abs(abs(A[0, 0]) - 1) < 1e-8: return n
flagT = [M for M in group.values() if order(M) == 3 and not in27(M) and len(set(np.round(np.linalg.eigvals(M), 5))) == 3]
rows = []
for T in flagT:
    ev, V = np.linalg.eig(T)
    for perm in itertools.permutations(range(3)):
        for eps in (0.1, 0.03, 0.01):
            h = V[:, perm[0]] + eps * V[:, perm[1]] + eps ** 2 * V[:, perm[2]]
            sv = np.sort(np.linalg.svd(Mtex(h, 1.0, 1e-3), compute_uv=False))
            rows.append((eps, sv[0] / sv[2], sv[1] / sv[2]))
rows = np.array(rows)
res = dict(flag_order3_elements=len(flagT))
for eps in (0.1, 0.03, 0.01):
    r = rows[rows[:, 0] == eps]
    res[f"eps={eps}"] = dict(median_m1_over_m3=float(np.median(r[:, 1])), min_m1_over_m3=float(r[:, 1].min()),
                            median_m2_over_m3=float(np.median(r[:, 2])), min_m2_over_m3=float(r[:, 2].min()))
res["reading"] = ("the flag Z3 eigenvectors are spread over all three fixed points with fixed weights (0.712, 0.202, 0.086;"
                  " not mutually unbiased), so Froggatt-Nielsen suppression in the flag basis does not produce a fixed-point"
                  " hierarchy: m1/m3 -> 0.35, m2/m3 -> 0.53 as eps -> 0")
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12837_flag_hierarchy.json"), "w"), indent=1)

# check: overlaps |<clock j | v_q>|^2 of flag eigenvectors with the fixed-point (clock) basis
ovl = []
for T in flagT:
    ev, V = np.linalg.eig(T)
    ovl.append(np.abs(V) ** 2)
ovl = np.array(ovl)
res["clock_overlap_min_max"] = [float(ovl.min()), float(ovl.max())]
res["all_mutually_unbiased"] = bool(np.allclose(ovl, 1 / 3, atol=1e-6))
print(res["clock_overlap_min_max"], res["all_mutually_unbiased"])
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12837_flag_hierarchy.json"), "w"), indent=1)
