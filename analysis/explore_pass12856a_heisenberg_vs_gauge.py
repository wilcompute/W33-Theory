r"""Pass 12856a -- where do the generations live?  The line side of W(3,3) (trinification t, stabiliser W(A2)^3:S3) carries
the gauge translations T(t) = Z3^3 (pass 12855b).  The point side (W33 point P = totally singular line of Q(4,3) = 4 mutually
perpendicular trinifications) carries the Heisenberg group H(P) = O_3(Stab P) = 3^{1+2}.  Test whether H(P) and the gauge
group of a trinification factorise: intersection orders |H(P) & T(t)|, |H(P) & W(A2)^3(t)|, elementwise commutation and the
order of the generated group, for the two possible relations (t through P, t not through P)."""
import json, os, io, contextlib, itertools
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
key = lambda M: M.tobytes()
def morder(M):
    k, C = 1, M.copy()
    while not np.array_equal(C, I6): C = C @ M; k += 1
    return k
def act(M, q): return ptkey(M @ np.array(q))
def closure(gs):
    S = {key(I6): I6}; fr = [I6]
    while fr:
        nx_ = []
        for X in fr:
            for g in gs:
                Y = g @ X; k = key(Y)
                if k not in S: S[k] = Y; nx_.append(Y)
        fr = nx_
    return S
# --- totally singular lines of Q(4,3): 4 mutually perpendicular iso points
perp = {(a, b) for a in iso for b in iso if a != b and B(a, b) == 0}
quads = set()
for a in iso:
    for b in iso:
        if (a, b) in perp:
            S = [c for c in iso if c not in (a, b) and (a, c) in perp and (b, c) in perp]
            # the totally singular line through a,b: points in span; its 4 points are mutually perpendicular
            for c in S:
                cl = frozenset([a, b, c] + [d for d in S if d != c and (c, d) in perp])
                if len(cl) == 4 and all((x, y) in perp for x in cl for y in cl if x != y): quads.add(cl)
quads = sorted(quads, key=lambda s: sorted(s)); res = {'W33_points_as_totally_singular_lines': len(quads)}
P0 = quads[0]
stabP = [M for M, _ in W if frozenset(act(M, q) for q in P0) == P0]
res['point_stabiliser_order'] = len(stabP)
Pl = sorted(P0)
kern = [M for M in stabP if all(act(M, q) == q for q in Pl)]
res['kernel_on_4_trinifications_order'] = len(kern)
H = {key(M): M for M in kern if morder(M) in (1, 3)}
res['Heisenberg_order'] = len(H)
# extraspecial check: centre and exponent
Hl = list(H.values())
Z = [M for M in Hl if all(np.array_equal(M @ N, N @ M) for N in Hl)]
res['Heisenberg_centre_order'] = len(Z)
res['Heisenberg_is_group'] = all(key(M @ N) in H for M in Hl for N in Hl)
# Heisenberg orbits on the 27 lines (weights)
def worb(G):
    seen, orbs = set(), []
    for w in wts:
        if w in seen: continue
        o = {tuple(N @ np.array(w)) for N in G}; seen |= o; orbs.append(len(o))
    return sorted(orbs)
Nof = {key(M): N for M, N in W}
res['Heisenberg_orbits_on_27'] = worb([Nof[k] for k in H])
res['centre_orbits_on_27'] = worb([Nof[key(M)] for M in Z])
# --- line side for each trinification t
def reflm(r):
    r = np.array(r); return I6 - np.outer(r, (A @ r))
def line_side(t):
    stabL = [M for M, _ in W if act(M, t) == t]
    Ss = {key(M) for M in stabL}
    gens = [reflm(r) for r in roots if key(reflm(r)) in Ss]
    WA = closure(gens)
    opp = [q for q in iso if B(q, t) != 0]; oi = {q: i for i, q in enumerate(opp)}
    perm = lambda M: tuple(oi[act(M, q)] for q in opp)
    cand = [M for M in stabL if morder(M) == 3 and all(perm(M)[i] != i for i in range(27))]
    Pm = {key(M): perm(M) for M in cand}
    comp = lambda a, b: tuple(a[b[i]] for i in range(27))
    T = {key(M): M for M in cand if all(comp(Pm[key(M)], Pm[key(N)]) == comp(Pm[key(N)], Pm[key(M)]) for N in cand)}
    T[key(I6)] = I6
    return stabL, WA, T
rel = {}
for name, t in (('t_through_P', Pl[0]), ('t_not_through_P', next(q for q in iso if q not in P0))):
    stabL, WA, T = line_side(t)
    HT = set(H) & set(T); HW = set(H) & set(WA); HS = set(H) & {key(M) for M in stabL}
    commute = sum(1 for a in H.values() for b in T.values() if np.array_equal(a @ b, b @ a))
    gen = closure(list(H.values()) + list(T.values()))
    ent = {'|T|': len(T), '|W(A2)^3|': len(WA), '|H&T|': len(HT), '|H&W(A2)^3|': len(HW), '|H&Stab(t)|': len(HS),
           'commuting_pairs_out_of_729': commute, '|<H,T>|': len(gen)}
    # does the intersection contain the Heisenberg centre?
    ent['H_centre_in_T'] = all(key(M) in T for M in Z)
    ent['H_centre_in_W(A2)^3'] = all(key(M) in WA for M in Z)
    # how t relates: perpendicular (collinear) to how many of the 4 points of P
    ent['t_perp_to_points_of_P'] = sum(1 for q in Pl if q != t and B(q, t) == 0)
    rel[name] = ent
res['relations'] = rel
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12856a_heisenberg_vs_gauge.json'), 'w'), indent=1)
