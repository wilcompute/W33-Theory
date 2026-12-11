r"""Pass 12862a.
(1) Higgs alignments that break Delta(54): Y(v) = [[v0, e v2, e v1],[e v2, v1, e v0],[e v1, e v0, v2]] (fixed-point selection
    rule, pass 12861a).  det Y = v0 v1 v2 (1 + 2 e^3) - e^2 (v0^3 + v1^3 + v2^3).  Grid over v = (1, e^k1 e^{i t1}, e^k2 e^{i t2}),
    k in {0,..,3}, t in multiples of 30 deg: which alignments give singular values ~ (1, e, e^2) (and which give the
    up-quark pattern for some e)?
(2) The fixed-point-free involution of W(3,3) induced by AME(4,3) (pass 12861a): projective centraliser in GSp(4,3)/+-1,
    class size in W(E6) (A1: 36, A1^2: 270, A1^3: 540, A1^4: 45), invariant lines, and the structure of its 20 point pairs.
(3) Qutrit secret sharing / holographic seed: the 4-leg perfect tensor with one bulk leg is the [[3,1,2]]_3 code; concatenated
    on a tree it gives [[9,1,4]]_3 -- check erasure correctability of all sets of 3 (and failure for some sets of 4).
(4) Time budget of the complete single-photon programme (rank witness, switch, Bargmann triangle, full reconstruction)."""
import json, os, itertools
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
def Y(v, e):
    v0, v1, v2 = v
    return np.array([[v0, e * v2, e * v1], [e * v2, v1, e * v0], [e * v1, e * v0, v2]], complex)
e = 0.1
hits = []
for k1, k2 in itertools.product(range(4), repeat=2):
    for t1, t2 in itertools.product(range(0, 360, 30), repeat=2):
        v = (1, e ** k1 * np.exp(1j * np.radians(t1)), e ** k2 * np.exp(1j * np.radians(t2)))
        s = np.linalg.svd(Y(v, e), compute_uv=False); s = s / s[0]
        d = abs(np.log10(s[1] / e)) + abs(np.log10(s[2] / e ** 2))
        hits.append((round(d, 3), k1, k2, t1, t2, [round(float(x), 4) for x in s]))
hits.sort()
res['best_alignments_for_1_e_e2'] = [dict(log_err=h[0], k=(h[1], h[2]), phases=(h[3], h[4]), sv=h[5]) for h in hits[:6]]
res['n_alignments_within_0.1_dex'] = sum(1 for h in hits if h[0] < 0.1)
# analytic: v = (1, e, e^2)?  and phase-independence
res['sv_for_v=(1,e,e^2)'] = [round(float(x), 5) for x in np.linalg.svd(Y((1, e, e * e), e), compute_uv=False)]
# up-quark pattern 1 : 7e-3 : 1.2e-5 with eps free
best = None
for eps in np.linspace(0.02, 0.3, 57):
    for k1, k2 in itertools.product(range(5), repeat=2):
        for t1, t2 in itertools.product(range(0, 360, 30), repeat=2):
            v = (1, eps ** k1 * np.exp(1j * np.radians(t1)), eps ** k2 * np.exp(1j * np.radians(t2)))
            s = np.linalg.svd(Y(v, eps), compute_uv=False); s = s / s[0]
            d = abs(np.log10(s[1] / 7e-3)) + abs(np.log10(s[2] / 1.2e-5))
            if best is None or d < best[0]: best = (d, eps, k1, k2, t1, t2, s)
res['up_quark_best'] = dict(log_err=round(best[0], 3), eps=round(best[1], 3), k=(best[2], best[3]), phases=(best[4], best[5]),
                            sv=[float(f'{x:.3e}') for x in best[6]])
# (2) involution class
J = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [2, 0, 0, 0], [0, 2, 0, 0]])
def tv(v):
    M = np.zeros((4, 4), dtype=int)
    for i in range(4):
        ei = np.eye(4, dtype=int)[i]; M[:, i] = (ei + (int(ei @ J @ v) % 3) * v) % 3
    return M
pts = [np.array(v) for v in itertools.product(range(3), repeat=4) if any(v) and v[next(i for i in range(4) if v[i])] == 1]
G = {np.eye(4, dtype=int).tobytes(): np.eye(4, dtype=int)}; fr = [np.eye(4, dtype=int)]
gens = [tv(v) for v in pts]
while fr:
    nx_ = []
    for X in fr:
        for g in gens:
            Z = (g @ X) % 3; k = Z.tobytes()
            if k not in G: G[k] = Z; nx_.append(Z)
    fr = nx_
G = list(G.values()); res['Sp43_order'] = len(G)
L = np.array([[2, 2], [2, 1]]); Linv = np.round(np.linalg.inv(L)).astype(int) % 3
Linv = next(np.array(m).reshape(2, 2) for m in itertools.product(range(3), repeat=4) if np.array_equal((np.array(m).reshape(2, 2) @ L) % 3, np.eye(2, dtype=int)))
M = np.zeros((4, 4), int); M[:2, :2] = L; M[2:, 2:] = Linv.T % 3
assert np.array_equal((M.T @ J @ M) % 3, J % 3)
neg = lambda X: (2 * X) % 3
Cent = sum(1 for g in G if np.array_equal((g @ M) % 3, (M @ g) % 3) or np.array_equal((g @ M) % 3, neg(M @ g)))
proj_cent = Cent // 2; res['projective_centraliser_order'] = proj_cent
res['class_size_in_PSp43'] = 25920 // proj_cent
res['class_size_in_W(E6)_if_centraliser_doubles'] = 51840 // (2 * proj_cent)
res['W(E6)_involution_class'] = {36: 'A1 (reflection)', 270: 'A1^2', 540: 'A1^3', 45: 'A1^4'}.get(51840 // (2 * proj_cent), 'other')
def nrm(v):
    v = v % 3; i = next(k for k in range(4) if v[k]); return tuple((v * (1 if v[i] == 1 else 2)) % 3)
perp = lambda a, b: int(a @ J @ b) % 3 == 0
lines = set()
for a in pts:
    for b in pts:
        if nrm(a) < nrm(b) and perp(a, b):
            L_ = frozenset(nrm((x * a + y * b) % 3) for x in range(3) for y in range(3) if (x, y) != (0, 0))
            lines.add(L_)
res['W33_lines'] = len(lines)
inv_lines = [L_ for L_ in lines if frozenset(nrm(M @ np.array(q)) for q in L_) == L_]
res['invariant_lines'] = len(inv_lines)
res['invariant_lines_pairwise_disjoint'] = all(not (a & b) for a, b in itertools.combinations(inv_lines, 2))
res['invariant_lines_cover_points'] = len(set().union(*inv_lines)) if inv_lines else 0
# (3) [[3,1,2]]_3 from AME(4,3) and the concatenated [[9,1,4]]_3
Cw = sorted({tuple((a * np.array([1, 1, 1, 0]) + b * np.array([0, 1, 2, 1])) % 3) for a in range(3) for b in range(3)})
T = np.zeros([3] * 4)
for c in Cw: T[c] = 1
enc3 = [T[j] for j in range(3)]                     # leg 0 = bulk: logical |j> -> sum over codewords with c0 = j
enc3 = [x.reshape(27) / np.linalg.norm(x) for x in enc3]
def correctable(codewords, n, E):
    """erasure of set E correctable iff rho_E is the same for every logical state (Knill-Laflamme for erasures)."""
    rest = [i for i in range(n) if i not in E]
    def rho(psi):
        A = np.transpose(psi.reshape([3] * n), list(E) + rest).reshape(3 ** len(E), -1)
        return A @ A.conj().T
    basis = codewords + [(codewords[0] + codewords[1]) / np.sqrt(2), (codewords[0] + 1j * codewords[1]) / np.sqrt(2),
                         (codewords[1] + codewords[2]) / np.sqrt(2), (codewords[1] + 1j * codewords[2]) / np.sqrt(2)]
    r0 = rho(basis[0])
    return all(np.allclose(rho(b), r0, atol=1e-9) for b in basis[1:])
res['[[3,1,2]]_3_single_erasures_correctable'] = all(correctable(enc3, 3, [i]) for i in range(3))
res['[[3,1,2]]_3_two_erasures_correctable'] = any(correctable(enc3, 3, list(E)) for E in itertools.combinations(range(3), 2))
E3 = np.array(enc3).T                                # 27 x 3 isometry
enc9 = []
for c in enc3:
    psi = np.einsum('abc,ia,jb,kc->ijk', c.reshape(3, 3, 3), E3, E3, E3).reshape(-1)
    enc9.append(psi / np.linalg.norm(psi))
res['[[9,1,4]]_3_all_3_erasures_correctable'] = all(correctable(enc9, 9, list(E)) for E in itertools.combinations(range(9), 3))
res['[[9,1,4]]_3_some_4_erasure_fails'] = not all(correctable(enc9, 9, list(E)) for E in itertools.combinations(range(9), 4))
# (4) budget
b = dict(rank_witness_photons=60000, switch_shots=34, triangle_90deg_shots=675)
z = 5.8                                               # per-triangle sign error < 1e-6/501
n30, n90 = int(np.ceil((z / 0.09623) ** 2)), int(np.ceil((z / 0.19245) ** 2))
hyp_frac = 360 / 3240
per = (1 - hyp_frac) * n30 + hyp_frac * n90
b['reconstruction_shots_501_triangles'] = int(501 * per)
b['reconstruction_note'] = 'cycle test needs three-photon interference; at 1 Hz threefold rate this is the bottleneck'
for rate in (1, 100, 1000):
    b[f'reconstruction_hours_at_{rate}Hz'] = round(501 * per / rate / 3600, 2)
res['budget'] = b
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12862a_alignment_involution_codes_budget.json'), 'w'), indent=1, default=str)
