r"""Pass 12880a -- three new ideas.
(A) A CSS code from W(3,3): qubits on the 40 points (symplectic model F_3^4); X checks = the 40 totally isotropic lines (4 points),
    Z checks = the hyperbolic lines {a,b}^perp^perp (4 points each).  CSS requires every iso line and hyperbolic line to meet in
    an even number of points.  Parameters k = 40 - rank2(H_X) - rank2(H_Z); minimal weight of logical operators by search.
(B) Fermat cubic surface x^3+y^3+z^3+w^3 = 0: its 27 lines meet the plane w = 0 in the 9 flexes of the Fermat cubic curve,
    three lines through each flex, and the three lines through a flex span a tritangent plane.  Compare with the Witting
    complement (9 Hesse-SIC rays, three partners over each, forming tritangent planes; pass 12877a), and check that the SIC
    vectors, written in the qutrit stabiliser frame of p^perp (pass 12878a), are the 9 base points of the Hesse pencil
    x^3 + y^3 + z^3 + lambda x y z (i.e. the flexes of the Fermat curve).
(C) The 27 partners as a qutrit measurement: frame operator sum_a P|a><a|P on p^perp; if proportional to the identity, the 27
    rank-one operators (grouped 3 per SIC ray) realise the Hesse SIC-POVM on the qutrit."""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
# (A)
J = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])
Bs = lambda u, v: int(u @ J @ v) % 3
pts = [np.array(v) for v in itertools.product(range(3), repeat=4) if any(v) and v[next(i for i in range(4) if v[i])] == 1]
def norm(v):
    v = np.array(v) % 3; i = next(k for k in range(4) if v[k]); return tuple((v * (1 if v[i] == 1 else 2)) % 3)
pid = {tuple(p): i for i, p in enumerate(pts)}
def span(a, b): return frozenset(pid[norm((x * a + y * b) % 3)] for x in range(3) for y in range(3) if (x, y) != (0, 0))
iso = {span(a, b) for a in pts for b in pts if pid[tuple(a)] != pid[tuple(b)] and Bs(a, b) == 0}
hyp = {span(a, b) for a in pts for b in pts if pid[tuple(a)] != pid[tuple(b)] and Bs(a, b) != 0}
res['iso_lines'] = len(iso); res['hyperbolic_lines'] = len(hyp)
inter = sorted({len(L & h) for L in iso for h in hyp})
res['iso_hyp_intersection_sizes'] = inter
res['css_commutes'] = all(x % 2 == 0 for x in inter)
def rank2(rows):
    M = np.array(rows, dtype=np.uint8) % 2; r = 0
    for c in range(M.shape[1]):
        pv = next((i for i in range(r, M.shape[0]) if M[i, c]), None)
        if pv is None: continue
        M[[r, pv]] = M[[pv, r]]
        for i in range(M.shape[0]):
            if i != r and M[i, c]: M[i] ^= M[r]
        r += 1
    return r, M[:r]
HX = [[1 if i in L else 0 for i in range(40)] for L in iso]
HZ = [[1 if i in h else 0 for i in range(40)] for h in hyp]
rx, RX = rank2(HX); rz, RZ = rank2(HZ)
res['rank_HX'] = rx; res['rank_HZ'] = rz
res['logical_qubits_k'] = 40 - rx - rz
# minimal weight Z-logical: vectors in ker(HX) not in rowspace(HZ); search weights up to 6
def in_rowspace(v, R):
    M = np.vstack([R, v]) % 2
    return rank2(M.tolist())[0] == R.shape[0]
HXa = np.array(HX) % 2
def min_logical(Hcheck, Rstab, maxw=6):
    for wgt in range(1, maxw + 1):
        for S in itertools.combinations(range(40), wgt):
            v = np.zeros(40, dtype=np.uint8); v[list(S)] = 1
            if not ((Hcheck @ v) % 2).any() and not in_rowspace(v, Rstab): return wgt
    return None
if res['css_commutes'] and res['logical_qubits_k'] > 0:
    res['dZ_upper_search_<=6'] = min_logical(HXa, RZ, 5)
    res['dX_upper_search_<=6'] = min_logical(np.array(HZ) % 2, RX, 5)
# (B) Fermat cubic surface lines
w = np.exp(2j * np.pi / 3)
lines = []
for pairing in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
    (i, j), (k, l) = pairing
    for a in range(3):
        for b in range(3):
            # x_i = -w^a x_j, x_k = -w^b x_l  : spanned by e_j - w^a e_i ... two points
            p1 = np.zeros(4, complex); p1[j] = 1; p1[i] = -w ** a
            p2 = np.zeros(4, complex); p2[l] = 1; p2[k] = -w ** b
            lines.append((p1, p2, (pairing, a, b)))
F = lambda x: x[0] ** 3 + x[1] ** 3 + x[2] ** 3 + x[3] ** 3
res['fermat_27_lines_on_surface'] = all(abs(F(s * p1 + t * p2)) < 1e-9 for p1, p2, _ in lines for s, t in ((1, 0), (0, 1), (1, 1), (1, w), (2, 1j)))
# intersection with w = 0 (coordinate 3)
def meet_plane(p1, p2):
    if abs(p1[3]) < 1e-12 and abs(p2[3]) < 1e-12: return None          # line inside the plane
    x = p2[3] * p1 - p1[3] * p2
    x = x / x[np.argmax(np.abs(x) > 1e-9)]
    return tuple(np.round(x, 6))
pts_w0 = [meet_plane(p1, p2) for p1, p2, _ in lines]
from collections import Counter
cnt = Counter(pts_w0)
res['plane_w0_meeting_points'] = len(cnt)
res['lines_through_each_point'] = sorted(set(cnt.values()))
flex = [np.array(k[:3]) for k in cnt]
res["points_on_fermat_curve"] = all(abs(f[0] ** 3 + f[1] ** 3 + f[2] ** 3) < 1e-4 for f in flex)
# flexes: Hessian also vanishes -> base points of the Hesse pencil: also xyz = 0
res['points_are_hesse_base_points'] = all(abs(f[0] * f[1] * f[2]) < 1e-9 for f in flex)
# the three lines through a flex lie in one plane (tritangent)
def coplanar(ls):
    M = np.array([v for p1, p2, _ in ls for v in (p1, p2)]); return np.linalg.matrix_rank(M, tol=1e-9) == 3
groups = {}
for (p1, p2, lab), q in zip(lines, pts_w0): groups.setdefault(q, []).append((p1, p2, lab))
res['three_lines_through_flex_coplanar'] = all(coplanar(g) for g in groups.values())
# SIC in the qutrit frame = flexes?
src = open(os.path.join(HERE, 'explore_pass12878a_qutrit_frame_magic.py')).read().split('# Gross Wigner function')[0]
_k = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = _k
Ss = [matched @ (ph * np.array([np.vdot(b, s) for b in B0])) for s in S]
def on_pencil_base(v):
    v = v / np.linalg.norm(v)
    return abs(v[0] ** 3 + v[1] ** 3 + v[2] ** 3) < 1e-8 and abs(v[0] * v[1] * v[2]) < 1e-8
res['SIC_in_stabiliser_frame_are_flexes'] = all(on_pencil_base(v) for v in Ss)
# allow the frame's residual Clifford freedom: try the Fourier image as well
Fq = np.array([[w ** (i * k) for k in range(3)] for i in range(3)]) / np.sqrt(3)
res['SIC_flexes_after_fourier'] = all(on_pencil_base(Fq @ v) for v in Ss)
# (C) frame operator of the 27 partners on p^perp
p = 0
nb = [a for a in range(40) if a != p and not orth[p, a]]
Pp = np.eye(4) - np.outer(V[p], V[p].conj())
Fop = sum(Pp @ np.outer(V[a], V[a].conj()) @ Pp for a in nb)
ev = np.linalg.eigvalsh(Fop)
res['frame_operator_eigs_on_p_perp'] = sorted(round(float(x), 6) for x in ev if x > 1e-9)
res['partners_form_tight_frame_on_qutrit'] = len(set(res['frame_operator_eigs_on_p_perp'])) == 1
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12880a_css_fermat_sicpovm.json'), 'w'), indent=1, default=str)
