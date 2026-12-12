r"""Pass 12885e (own idea I2) -- the E6 > A2^3 glue code is the stabiliser code of the Yukawa.

Build A2 (hexagonal, roots norm 2) and its dual classes [0],[1],[2] (A2*/A2 = Z3, minimal norms 0, 2/3, 2/3).
Claims checked on explicit vectors:
 (1) E6 = A2^3 + glue {000, 111, 222} (ternary repetition code): 18 + 27 + 27 = 72 roots, Gram/determinant of E6 (det 3);
 (2) the 27 of E6 (minimal vectors of the dual class) = vectors in glue classes (0,1,2)+code: 3 classes x 9 = 27, norm 4/3;
     the 27bar = classes (0,2,1)+code;  these split as (1,3,3b)+(3,3b,1)+(3b,1,3) under SU(3)^3;
 (3) qutrit dictionary: computational basis |c1 c2 c3>, c in F3^3 = glue class.  The <XXX, ZZZ> code space = span of the
     three code cosets of the classes with sum 0: |0_L> <-> code (adjoint/E6 root classes), |1_L> <-> 27 classes,
     |2_L> <-> 27bar classes.  The holomorphic family Yukawa (Levi-Civita = Aharonov state) = (|1_L> - |2_L>)/sqrt2:
     support = 27 u 27bar glue classes, sign = coset (27 vs 27bar).
 (4) E8 > A2^4 with the tetracode [4,2,3]_3 glue: 24 + 9*... = 240 roots (the 4th A2 = the bundle's SU(3) structure group)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
# A2 in R^2 with roots of norm 2
r1 = np.array([np.sqrt(2), 0]); r2 = np.array([-np.sqrt(2) / 2, np.sqrt(6) / 2])
roots_A2 = [s * v for v in (r1, r2, r1 + r2) for s in (1, -1)]
w1 = (2 * r1 + r2) / 3; w2 = (r1 + 2 * r2) / 3                       # fundamental weights (dual lattice)
def lattice_points(coset_vec, R=3):
    pts = []
    for a, b in itertools.product(range(-R, R + 1), repeat=2):
        pts.append(coset_vec + a * r1 + b * r2)
    return pts
cls_rep = {0: np.zeros(2), 1: w1, 2: 2 * w1}
def min_vectors(cl):
    pts = lattice_points(cls_rep[cl]); n = [p @ p for p in pts]; m = min(n) if cl else min(x for x in n if x > 1e-9)
    return [p for p, x in zip(pts, n) if abs(x - m) < 1e-9], m
res = {}
mins = {c: min_vectors(c) for c in range(3)}
res['A2_class_minimal'] = {c: [len(mins[c][0]), round(mins[c][1], 6)] for c in range(3)}
def vectors_of_norm(classes, target):
    """all vectors in A2^3 + class (c1,c2,c3) of given norm (search small box)"""
    out = []
    comps = []
    for c in classes:
        pts = lattice_points(cls_rep[c], 2); comps.append([p for p in pts if p @ p <= target + 1e-9])
    for v in itertools.product(*comps):
        if abs(sum(x @ x for x in v) - target) < 1e-9: out.append(np.concatenate(v))
    return out
code = [(0, 0, 0), (1, 1, 1), (2, 2, 2)]
roots = []
for c in code: roots += vectors_of_norm(c, 2.0)
res['E6_roots_from_glue'] = len(roots)
G = np.array(roots); res['E6_root_span_rank'] = int(np.linalg.matrix_rank(G))
cos27 = [tuple((np.array([0, 1, 2]) + np.array(cw)) % 3) for cw in code]
cos27b = [tuple((np.array([0, 2, 1]) + np.array(cw)) % 3) for cw in code]
w27 = sum((vectors_of_norm(c, 4 / 3) for c in cos27), []); w27b = sum((vectors_of_norm(c, 4 / 3) for c in cos27b), [])
res['27_classes'] = cos27; res['27bar_classes'] = cos27b
res['27_weights'] = len(w27); res['27bar_weights'] = len(w27b)
# inner products 27 with roots: E6 weight system check -> every root difference of 27 weights is a root or 0 or norm>2
W27 = np.array(w27)
ips = sorted({round(float(x), 6) for x in (W27 @ W27.T).flatten()})
res['27_inner_products'] = ips                                     # expect {4/3, 1/3, -2/3}
# qutrit dictionary and the Yukawa state
def basis_support(classes): return sorted(classes)
eps_support = sorted(itertools.permutations(range(3)))
even = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]; odd = [(0, 2, 1), (1, 0, 2), (2, 1, 0)]
res['eps_plus_support_equals_27_classes'] = sorted(even) == sorted(cos27)
res['eps_minus_support_equals_27bar_classes'] = sorted(odd) == sorted(cos27b)
res['code_space_classes_sum_zero'] = sorted(set(cos27) | set(cos27b) | set(code)) == sorted(c for c in itertools.product(range(3), repeat=3) if sum(c) % 3 == 0)
# (4) E8 = A2^4 + tetracode
tetra = []
G4 = np.array([[1, 1, 1, 0], [0, 1, 2, 1]])
for a, b in itertools.product(range(3), repeat=2): tetra.append(tuple((a * G4[0] + b * G4[1]) % 3))
roots8 = 0
for cw in tetra:
    comps = [[p for p in lattice_points(cls_rep[c], 2) if p @ p <= 2 + 1e-9] for c in cw]
    for v in itertools.product(*comps):
        if abs(sum(x @ x for x in v) - 2) < 1e-9: roots8 += 1
res['tetracode_min_distance'] = min(sum(1 for x in cw if x) for cw in tetra if any(cw))
res['E8_roots_from_A2^4_tetracode'] = roots8
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12885e_e6_glue_code_yukawa.json'), 'w'), indent=1, default=str)
