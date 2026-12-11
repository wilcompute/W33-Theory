r"""Pass 12858a -- three follow-ups of the Bargmann/sign results (pass 12857).
(1) Is the Witting antiunitary handedness fermion chirality?  27 <-> 27bar is -1 on the weight lattice (= -w0 composed with
    w0); -1 acts trivially on PG(4,3) (projective), and w0 (longest element) has det (-1)^36 = +1, so the Dynkin flip -w0 acts
    on the Witting states unitarily.  Check numerically.
(2) Discrete Berry phase = symplectic triple product?  Map the 40 Witting rays to the points of the symplectic W(3,3) on F_3^4
    (graph isomorphism); chi(a,b,c) = B(a,b) B(b,c) B(c,a) in {+1,-1} (mod 3, projectively invariant, alternating).  Test
    sign Im Delta = +-chi on all 3240 triangles; and |arg Delta| = 90 deg <=> a,b,c lie on a hyperbolic line ({a,b}^perp^perp).
(3) The 160 non-point partitions of the 27 into tritangent planes: stabiliser order and the W33 point / line it fixes (flags?)."""
import json, os, io, contextlib, itertools
import numpy as np
import networkx as nxg
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
Vr = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
Gm = np.array([[np.vdot(Vr[a], Vr[b]) for b in range(40)] for a in range(40)])
orth = np.abs(Gm) < 1e-9
res = {}
# ---- (2) symplectic model
pts = []
for v in itertools.product(range(3), repeat=4):
    if any(v) and v[next(i for i in range(4) if v[i])] == 1: pts.append(np.array(v))
J = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])
Bs = lambda u, v: int(u @ J @ v) % 3
G1 = nxg.Graph(); G1.add_nodes_from(range(40)); G2 = nxg.Graph(); G2.add_nodes_from(range(40))
for a in range(40):
    for b in range(a + 1, 40):
        if orth[a, b]: G1.add_edge(a, b)
        if Bs(pts[a], pts[b]) == 0: G2.add_edge(a, b)
phi = next(nxg.algorithms.isomorphism.GraphMatcher(G1, G2).isomorphisms_iter())
sgn = lambda x: 1 if x == 1 else -1
agree = Counter(); mag = Counter()
for a, b, c in itertools.combinations(range(40), 3):
    if orth[a, b] or orth[b, c] or orth[a, c]: continue
    D = Gm[a, b] * Gm[b, c] * Gm[c, a]
    pa, pb, pc = pts[phi[a]], pts[phi[b]], pts[phi[c]]
    chi = sgn(Bs(pa, pb) * Bs(pb, pc) * Bs(pc, pa) % 3)
    agree[int(np.sign(D.imag)) * chi] += 1
    # hyperbolic line through a,b: points perpendicular to everything perpendicular to a and b
    perp_ab = [q for q in pts if Bs(q, pa) == 0 and Bs(q, pb) == 0]
    hyp = all(Bs(pc, q) == 0 for q in perp_ab)
    mag[(int(round(abs(np.degrees(np.angle(D))))), hyp)] += 1
res['sign(Im D) * chi'] = dict(agree)
res['berry_sign_is_symplectic_triple_product'] = len(agree) == 1
res['(|arg D|, on hyperbolic line)'] = {f'{k[0]},{k[1]}': v for k, v in sorted(mag.items())}
# ---- (1) and (3) in the E6 model
keep = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
res = keep
minus = -I6
res['minus1_in_WE6'] = any(np.array_equal(M, minus) for M, _ in W)
res['minus1_fixes_all_iso_points'] = all(ptkey(minus @ np.array(q)) == q for q in iso)
rho = np.ones(6, dtype=np.int64)        # weight-coordinate Weyl vector; w0 = element with N rho = -rho
w0 = next((M, N) for M, N in W if np.array_equal(N @ rho, -rho))
res['det_w0'] = int(round(np.linalg.det(w0[0])))
res['Dynkin_flip_acts_unitarily_on_Witting'] = res['det_w0'] == 1      # by pass 12857g: det +1 <=> unitary
# (3) partitions of 27 lines into 9 tritangent planes
Ainv_ = np.linalg.inv(A.astype(float))
meet = lambda i, j: i != j and abs(float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j])) + 2 / 3) < 1e-6
planes = [frozenset(t) for t in itertools.combinations(range(27), 3) if meet(t[0], t[1]) and meet(t[0], t[2]) and meet(t[1], t[2])]
covers = []
def search(rem, ch):
    if not rem: covers.append(frozenset(ch)); return
    x = min(rem)
    for p in planes:
        if x in p and p <= rem: search(rem - p, ch + [p])
search(frozenset(range(27)), [])
res['partitions'] = len(covers)
img = lambda N, i: widx[tuple(N @ np.array(wts[i]))]
def act_part(N, P): return frozenset(frozenset(img(N, i) for i in p) for p in P)
seen, orbs = set(), []
for P in covers:
    if P in seen: continue
    o = {act_part(N, P) for _, N in W}; seen |= o; orbs.append((P, len(o)))
res['orbit_sizes'] = sorted(o for _, o in orbs)
perp = lambda a, b: B(a, b) == 0
quads = set()
for a in iso:
    for b in iso:
        if a < b and perp(a, b):
            Sx = [c for c in iso if c not in (a, b) and perp(a, c) and perp(b, c)]
            for c in Sx:
                d = [x for x in Sx if x != c and perp(c, x)]
                if len(d) == 1: quads.add(frozenset([a, b, c, d[0]]))
quads = list(quads)
P160 = next(P for P, o in orbs if o == 160)
st = [(M, N) for M, N in W if act_part(N, P160) == P160]
fixed_iso = [q for q in iso if all(ptkey(M @ np.array(q)) == q for M, _ in st)]
fixed_quads = [Q for Q in quads if all(frozenset(ptkey(M @ np.array(q)) for q in Q) == Q for M, _ in st)]
res['stabiliser_order_160'] = len(st)
res['fixed_trinifications(W33 lines)'] = len(fixed_iso)
res['fixed_W33_points'] = len(fixed_quads)
res['is_flag'] = len(fixed_iso) == 1 and len(fixed_quads) == 1 and fixed_iso[0] in fixed_quads[0]
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12858a_chirality_cocycle_flags.json'), 'w'), indent=1)
