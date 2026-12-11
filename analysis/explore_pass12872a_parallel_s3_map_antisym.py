r"""Pass 12872a.
(2) The parallel S3 x block-phase action on the trinification cubic (commit a2d8daba8): cyclic block permutation and the
    reversal-transposition (A,B,C) -> (A^T, C^T, B^T); block phases (w^a, w^b, w^c), a+b+c = 0.  Both preserve N.  Phases act
    diagonally (fix every monomial partition); the S3 permutes the 27 entries and, preserving N with its signs, maps the 40
    sign-even partitions (W(3,3) points, pass 12857b) to themselves.  Orbits of this S3 on the 40 points and on the 200
    partitions; relation to the Heisenberg block cycle.
(3) The explicit non-zero S3-equivariant map U -> wedge^2 U over F_3 (pass 12871a), and why -1 need not be imposed: the centre
    of the trinification group acts on the 27 by cube roots of unity; -1 on (A2*/A2)^3 is charge conjugation 27 <-> 27bar,
    not a symmetry of a chiral E6 spectrum.
(4) Non-symmetric Yukawas (reported for Tian-Yau models): S3 acting on 3x3 matrices by conjugation, Sym^2 = 2 triv + 2 doublet,
    Lambda^2 = sign + doublet.  c_u with first-order corrections in the antisymmetric doublet, in the sign component, and
    generic non-symmetric; eps = 0.2."""
import json, os, itertools
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
# (2)
ents = [(X, i, j) for X in range(3) for i in range(3) for j in range(3)]
eid = {e: k for k, e in enumerate(ents)}
mons = []
for X in range(3):
    for perm in itertools.permutations(range(3)):
        sg = int(round(np.linalg.det(np.eye(3)[list(perm)])))
        mons.append((frozenset(eid[(X, i, perm[i])] for i in range(3)), sg))
for i in range(3):
    for j in range(3):
        for k in range(3):
            mons.append((frozenset([eid[(0, i, j)], eid[(1, j, k)], eid[(2, k, i)]]), -1))
sign = dict(mons); planes = list(sign)
covers = []
def search(rem, ch):
    if not rem: covers.append(frozenset(ch)); return
    x = min(rem)
    for p in planes:
        if x in p and p <= rem: search(rem - p, ch + [p])
search(frozenset(range(27)), [])
points = [P for P in covers if np.prod([sign[p] for p in P]) == 1]
res['partitions'] = len(covers); res['W33_points_sign_even'] = len(points)
cyc = {eid[e]: eid[((e[0] - 1) % 3, e[1], e[2])] for e in ents}                     # B -> slot A etc.
def rt(e):
    X, i, j = e
    return {0: (0, j, i), 1: (2, j, i), 2: (1, j, i)}[X]                            # (A,B,C) -> (A^T, C^T, B^T)
rev = {eid[e]: eid[rt(e)] for e in ents}
def maps_N(pm):
    return all(frozenset(pm[x] for x in p) in sign and sign[frozenset(pm[x] for x in p)] == s for p, s in sign.items())
res['cycle_preserves_signed_N'] = maps_N(cyc); res['reversal_preserves_signed_N'] = maps_N(rev)
act = lambda pm, P: frozenset(frozenset(pm[x] for x in p) for p in P)
Pset = set(points)
res['S3_preserves_W33_points'] = all(act(pm, P) in Pset for pm in (cyc, rev) for P in points)
# orbits of the generated S3 on points
def gen_group(gens):
    idp = {k: k for k in range(27)}; G = {tuple(idp[k] for k in range(27)): idp}; fr = [idp]
    while fr:
        nx_ = []
        for g in fr:
            for h in gens:
                c = {k: h[g[k]] for k in range(27)}; t = tuple(c[k] for k in range(27))
                if t not in G: G[t] = c; nx_.append(c)
        fr = nx_
    return list(G.values())
S3g = gen_group([cyc, rev]); res['generated_group_order'] = len(S3g)
seen, orbs = set(), []
for P in points:
    if P in seen: continue
    o = {act(g, P) for g in S3g}; seen |= o; orbs.append(len(o))
res['S3_orbits_on_40_points'] = sorted(orbs)
# the 4 points on the trinification line (even det partitions with parity product +1)
even = lambda pattern: frozenset(frozenset(eid[(X, i, (pattern[X] * i + s) % 3)] for i in range(3)) for X in range(3) for s in range(3))
line_points = [even(pt) for pt in ((1, 1, 1), (1, 2, 2), (2, 2, 1), (2, 1, 2))]
res['line_points_are_W33_points'] = all(P in Pset for P in line_points)
res['S3_action_on_line_points'] = sorted(len({act(g, P) for g in S3g}) for P in line_points)
# (3) explicit map
pairs = [(0, 1), (0, 2), (1, 2)]
def wedge_action(M):
    W2 = np.zeros((3, 3), int)
    for c, (i, j) in enumerate(pairs):
        for r, (k, l) in enumerate(pairs):
            W2[r, c] = (M[k, i] * M[l, j] - M[l, i] * M[k, j]) % 3
    return W2
perms = [np.eye(3, dtype=int)[list(p)] for p in itertools.permutations(range(3))]
maps = []
for entries in itertools.product(range(3), repeat=9):
    F = np.array(entries).reshape(3, 3)
    if F.any() and all(np.array_equal((wedge_action(g) @ F) % 3, (F @ g) % 3) for g in perms): maps.append(F)
F0 = maps[0]
desc = []
for i in range(3):
    terms = [f"{int(F0[r, i])}*e{pairs[r][0]}^e{pairs[r][1]}" for r in range(3) if F0[r, i]]
    desc.append(f"e{i} -> " + ' + '.join(terms))
res['explicit_equivariant_map'] = desc
res['map_kernel_dim'] = 3 - int(np.linalg.matrix_rank(F0 % 3))
# (4) antisymmetric corrections
rng = np.random.default_rng(128721)
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
def cval(Y):
    s = np.linalg.svd(Y, compute_uv=False); return s[2] * s[0] / s[1] ** 2
u = np.ones(3) / np.sqrt(3)
Asym = lambda a, b, c: np.array([[0, c, -b], [-c, 0, a], [b, -a, 0]], float)
Sgn = Asym(1, 1, 1) / np.sqrt(6)                        # sign rep: invariant under cyclic, odd under transpositions
AD1, AD2 = Asym(1, -1, 0) / 2, Asym(1, 1, -2) / np.sqrt(12)
D1, D2 = np.diag([1, -1, 0]) / np.sqrt(2), np.diag([1, 1, -2]) / np.sqrt(6)
O = lambda a, b, c: np.array([[0, c, b], [c, 0, a], [b, a, 0]], float)
O1, O2 = O(1, -1, 0) / 2, O(1, 1, -2) / np.sqrt(12)
models = {
    'symmetric doublet': lambda: sum(x * M for x, M in zip(cg(4) / np.sqrt(2), (D1, D2, O1, O2))),
    'antisymmetric doublet': lambda: sum(x * M for x, M in zip(cg(2) / np.sqrt(2), (AD1, AD2))),
    'sign': lambda: (cg(1)[0] / np.sqrt(2)) * Sgn,
    'sym doublet + antisym doublet': lambda: sum(x * M for x, M in zip(cg(6) / np.sqrt(2), (D1, D2, O1, O2, AD1, AD2))),
    'generic non-symmetric': lambda: cg(3, 3) / np.sqrt(2),
}
out = {}
for name, f in models.items():
    cs = [cval(np.outer(u, u) + 0.2 * f() + 0.04 * cg(3, 3) / np.sqrt(2)) for _ in range(8000)]
    lc = np.log10(cs)
    out[name] = dict(median=round(float(10 ** np.median(lc)), 3), pct_cu=round(float(np.mean(lc < np.log10(0.569))), 3),
                     pct_cd=round(float(np.mean(lc < np.log10(2.771))), 3), pct_27cl=round(float(np.mean(lc < np.log10(27 * 0.0806))), 3))
res['corrections_by_S3_rep'] = out
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12872a_parallel_s3_map_antisym.json'), 'w'), indent=1, default=str)
