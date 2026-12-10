r"""Pass 12828b -- (2) is the spin-40 rotor the Steinberg module?  (3) a C2 (W33-type) residue principle selecting d = 3.
(2) Rotor = 40 spin-1 carriers on W33 points, isotropic ferromagnetic exchange on the 240 collinear pairs.  Its protected
    S = 40 multiplet is the fully symmetric ground space; one-magnon gap = J * (smallest nonzero Laplacian eigenvalue).
    Automorphisms permute carriers and therefore act trivially on fully symmetric states: 81 x trivial (x spin 40),
    whereas Steinberg is an irreducible nontrivial 81-dimensional representation (traces 9, -3, 0, ... on other classes).
(3) W(3,3) is a thick building of type C2; its apartments are ordinary quadrangles (4 points, 4 lines).  In the cubical
    honeycomb Z^d the link of an edge is the boundary of the (d-1)-dimensional cross-polytope (2(d-1) vertices = squares at
    the edge); it is a C2 apartment (a 4-cycle) iff d = 3.  Count apartments of W33 as a check.
"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
pts = []
for v in itertools.product(range(3), repeat=4):
    if any(v):
        f = next(x for x in v if x); inv = 1 if f == 1 else 2
        w = tuple((x * inv) % 3 for x in v)
        if w not in pts: pts.append(w)
om = lambda x, y: (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % 3
A = np.array([[1 if (i != j and om(pts[i], pts[j]) == 0) else 0 for j in range(40)] for i in range(40)])
Lap = np.diag(A.sum(1)) - A
ev = np.round(np.linalg.eigvalsh(Lap), 6)
spec = {float(x): int(c) for x, c in zip(*np.unique(ev, return_counts=True))}
res = dict(laplacian_spectrum=spec, magnon_gap_over_J=float(sorted(set(ev))[1]),
           rotor_dimension=2 * 40 + 1, rotor_group_action="trivial (fully symmetric S=40 multiplet)",
           steinberg_dimension=81, steinberg_trace_on_involution_class=[9, -3],
           conclusion="rotor and Steinberg share dimension 81 only numerically (q = 3); as representations they differ")
# apartments: ordinary quadrangles x1~x2~x3~x4~x1 with x1,x3 non-collinear and x2,x4 non-collinear
quads = set()
for a in range(40):
    for b in range(40):
        if not A[a, b]: continue
        for c in range(40):
            if c in (a,) or not A[b, c] or A[a, c]: continue
            for d in range(40):
                if d in (a, b, c) or not A[c, d] or not A[d, a] or A[b, d]: continue
                quads.add(frozenset([(a, b), (b, c), (c, d), (d, a)]) if False else tuple(sorted([a, b, c, d])) + (min(a, c), min(b, d)))
cyc = set()
for a in range(40):
    for b in np.nonzero(A[a])[0]:
        for c in np.nonzero(A[b])[0]:
            if c == a or A[a, c]: continue
            for d in np.nonzero(A[c])[0]:
                if d in (a, b) or not A[d, a] or A[b, d]: continue
                cyc.add(frozenset([frozenset((a, c)), frozenset((b, d))]))
res["W33_apartments_ordinary_quadrangles"] = len(cyc)
res["expected_apartments_formula"] = "(s+1)(t+1)... check: number = |points| * |opposite structure|"
res["cubic_honeycomb_edge_link_vertices"] = {d: 2 * (d - 1) for d in range(2, 7)}
res["edge_link_is_C2_apartment_only_for_d"] = [d for d in range(2, 7) if 2 * (d - 1) == 4]
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12828_rotor_and_c2.json"), "w"), indent=1)
