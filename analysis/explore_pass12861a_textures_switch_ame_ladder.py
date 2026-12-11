r"""Pass 12861a.
(1) Z3 fixed-point Yukawa textures: generations g, h and Higgs H at fixed points of one torus (Z3); selection g+h+H = 0 mod 3:
    all equal (no suppression) or all distinct (instanton factor eps).  Y_gh = sum_H v_H c(g,h,H).  Singular values for Higgs
    vevs along the Delta(54)-symmetric directions and for generic vevs.
(2) Quantum-switch measurement of the Heisenberg commutator: control qubit in superposition of the orders U_x U_y and U_y U_x on
    a single photon (4 path modes); P(+i) = (1 + Im <psi|U_x^+ U_y^+ U_x U_y|psi>)/2.  Shots for 5 sigma against any real
    (orthogonal) 4-dim model, where the expectation is real (P = 1/2 for the Y quadrature).
(3) Tetracode quantum state |T> = (1/3) sum_{c in C}|c> on 4 qutrits: absolutely maximally entangled AME(4,3)?  Self-duality,
    stabiliser {X^a Z^b : a, b in C}; across 12|34 it is (1 x U_L)|Phi>, L in GL(2,3); the induced symplectic map on two-qutrit
    Paulis (= points of W(3,3)) and its fixed points.
(5) Code ladder: glue of E6 > A2^3 is the repetition code [3,1,3] (27 = a coset); the 4 shortenings of the tetracode are
    repetition codes (E6_i in E8); ternary Golay code [12,6,6] (glue of the complex Leech lattice over A2^12): weight enumerator,
    no tetracode by shortening (min weight 6), projections onto <= 5 coordinates are onto (dual distance 6), |M12| not divisible
    by |PSp(4,3)| -> the W(3,3) incidence does not continue naively to the Leech lattice."""
import json, os, io, contextlib, itertools
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
w = np.exp(2j * np.pi / 3)
# (1) textures
def Y(v, eps):
    M = np.zeros((3, 3), complex)
    for g in range(3):
        for h in range(3):
            H = (-g - h) % 3
            M[g, h] = v[H] * (1 if g == h == H else (eps if len({g, h, H}) == 3 else 0))
    return M
eps = 0.1
tex = {}
for name, v in (('(1,0,0)', [1, 0, 0]), ('(1,1,1)', [1, 1, 1]), ('(1,w,w^2)', [1, w, w * w])):
    s = np.linalg.svd(Y(np.array(v, complex), eps), compute_uv=False)
    tex[name] = [round(float(x), 5) for x in s]
res['texture_singular_values_eps0.1'] = tex
res['symmetric_alignments_give_degenerate_pair'] = all(abs(t[1] - t[2]) < 1e-9 for t in tex.values())
# generic vevs: can the observed up-type hierarchy (1 : 7e-3 : 1e-5) be reached and how tuned?
rng = np.random.default_rng(128611)
best = None
for _ in range(20000):
    v = rng.normal(size=3) + 1j * rng.normal(size=3)
    s = np.linalg.svd(Y(v, eps), compute_uv=False); s = s / s[0]
    d = (np.log10(s[1]) - np.log10(7e-3)) ** 2 + (np.log10(s[2]) - np.log10(1e-5)) ** 2
    if best is None or d < best[0]: best = (d, s, v)
res['random_vev_search_best_ratios'] = [float(f'{x:.3e}') for x in best[1]]
res['random_vev_search_log_distance'] = round(float(best[0]), 3)
# (2) quantum switch: reuse the lifted Heisenberg unitaries of pass 12860a
src = open(os.path.join(HERE, 'explore_pass12860a_tetracode_heisenberg_homology.py')).read().split('# (3) homology')[0]
_tex = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = _tex
cand = [a for a in range(40) if orth[a, rp]]              # Witting rays orthogonal to the ray of p (collinear points)
psi = Vr[cand[0]]
val = np.vdot(psi, Ux.conj().T @ Uy.conj().T @ Ux @ Uy @ psi)
res['switch_expectation'] = [round(float(val.real), 6), round(float(val.imag), 6)]
rows = []
for vis in (1.0, 0.9, 0.8):
    pY = (1 + vis * val.imag) / 2
    sep = abs(pY - 0.5)
    rows.append(dict(visibility=vis, P_Y=round(float(pY), 4), shots_5sigma=int(np.ceil((5 * 0.5 / sep) ** 2))))
res['switch_shots'] = rows
res['collinear_rays_available'] = len(cand)
# (3) AME(4,3) tetracode state
G = np.array([[1, 1, 1, 0], [0, 1, 2, 1]])
C = sorted({tuple((a * G[0] + b * G[1]) % 3) for a in range(3) for b in range(3)})
res['tetracode_selfdual'] = all(int(np.dot(c, d)) % 3 == 0 for c in C for d in C)
T = np.zeros([3] * 4, complex)
for c in C: T[c] = 1 / 3
def reduced(T, keepax):
    other = [i for i in range(4) if i not in keepax]
    M = np.transpose(T, list(keepax) + other).reshape(3 ** len(keepax), -1)
    return M @ M.conj().T
red = {str(k): bool(np.allclose(reduced(T, k), np.eye(9) / 9)) for k in itertools.combinations(range(4), 2)}
res['AME(4,3)_two_site_marginals_maximally_mixed'] = red
res['is_AME'] = all(red.values()) and all(np.allclose(reduced(T, (i,)), np.eye(3) / 3) for i in range(4))
# L: codeword (x1,x2,y1,y2) -> y = L x
L = np.zeros((2, 2), int)
for c in C:
    if c[:2] == (1, 0): L[:, 0] = c[2:]
    if c[:2] == (0, 1): L[:, 1] = c[2:]
res['L'] = L.tolist()
Linv = np.round(np.linalg.inv(L) * np.linalg.det(L)).astype(int) * int(round(np.linalg.det(L))) % 3
M = np.zeros((4, 4), int); M[:2, :2] = L; M[2:, 2:] = np.linalg.matrix_power(Linv.T, 1) % 3
Jp = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])     # Pauli symplectic form on (a | b)
res['pauli_map_symplectic'] = bool(np.array_equal((M.T @ Jp @ M) % 3, Jp % 3))
def mord(M):
    k, X = 1, M % 3
    while not (np.array_equal(X, np.eye(4, dtype=int)) or np.array_equal(X, 2 * np.eye(4, dtype=int))): X = (X @ M) % 3; k += 1
    return k
res['pauli_map_projective_order'] = mord(M)
P40 = [np.array(v) for v in itertools.product(range(3), repeat=4) if any(v) and v[next(i for i in range(4) if v[i])] == 1]
def nrm(v):
    v = v % 3; i = next(k for k in range(4) if v[k]); return tuple((v * (1 if v[i] == 1 else 2)) % 3)
res['pauli_map_fixed_W33_points'] = sum(1 for p in P40 if nrm(M @ p) == tuple(p))
res['pauli_map_pairs_collinear'] = Counter(bool(int(p @ Jp @ ((M @ p) % 3)) % 3 == 0) for p in P40)
res['pauli_map_pairs_collinear'] = {str(k): v for k, v in res['pauli_map_pairs_collinear'].items()}
# (5) ladder
def words_shortened(C, i):
    return sorted({tuple(x for k, x in enumerate(c) if k != i) for c in C if c[i] == 0})
rep = [(0, 0, 0), (1, 1, 1), (2, 2, 2)]
short = {i: words_shortened(C, i) for i in range(4)}
res['tetracode_shortenings_are_[3,1,3]_repetition_up_to_signs'] = all(len(v) == 3 and all(sum(1 for x in c if x) in (0, 3) for c in v) for v in short.values())
cos = {i: sorted({tuple(x for k, x in enumerate(c) if k != i) for c in C if c[i] == 1}) for i in range(4)}
res['27_blocks_form_coset_of_shortened_code'] = all({tuple((np.array(a) - np.array(b)) % 3) for a in v for b in v} <= set(short[i]) for i, v in cos.items())
# ternary Golay: extended QR code length 12
g = np.array([2, 0, 1, 2, 1, 1])       # x^5 + x^4 + 2x^3 + x^2 + 2  (coeffs low->high), a QR generator over F3 for n = 11
def cyc_code(g, n=11):
    rows = []
    for s in range(n - len(g) + 1):
        r = np.zeros(n, int); r[s:s + len(g)] = g; rows.append(r)
    return np.array(rows)
Gq = cyc_code(g)
ok_poly = True
# check g divides x^11 - 1 over F3
def polydiv_rem(a, b):
    a = list(a); b = list(b)
    while len(a) >= len(b):
        coef = (int(a[-1]) * pow(int(b[-1]), -1, 3)) % 3
        for i in range(len(b)): a[len(a) - len(b) + i] = (a[len(a) - len(b) + i] - coef * b[i]) % 3
        a.pop()
        while a and a[-1] == 0 and len(a) >= len(b): a.pop()
    return [x % 3 for x in a]
xn1 = [2] + [0] * 10 + [1]
res['golay_generator_divides_x11-1'] = not any(polydiv_rem(xn1, g))
words = set()
for coeffs in itertools.product(range(3), repeat=Gq.shape[0]):
    c = (np.array(coeffs) @ Gq) % 3
    words.add(tuple(c) + (int((-c.sum()) % 3),))
we = Counter(sum(1 for x in c if x) for c in words)
res['golay'] = dict(n_words=len(words), weight_enumerator={int(k): v for k, v in sorted(we.items())},
                    selfdual=all(int(np.dot(a, b)) % 3 == 0 for a, b in itertools.islice(itertools.combinations(list(words), 2), 20000)))
Wl = np.array(sorted(words))
res['golay_projection_onto_5_coords_full'] = all(len({tuple(r) for r in Wl[:, list(S)]}) == 3 ** 5 for S in itertools.islice(itertools.combinations(range(12), 5), 60))
res['golay_words_supported_in_4_coords'] = int(sum(1 for c in words if 0 < sum(1 for x in c if x) <= 4))
res['M12_order_divisible_by_PSp43'] = 95040 % 25920 == 0
res['2M12_order_divisible_by_PSp43'] = 190080 % 25920 == 0
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12861a_textures_switch_ame_ladder.json'), 'w'), indent=1, default=str)
