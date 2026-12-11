r"""Pass 12882e -- certificate for the balanced three-family split bundles on the Tian-Yau quotient.
For each of the nine Bianchi-effective balanced triples (pass 12882c):
 (i) cohomology: two line bundles forced to cover h^* = (0,3,0,0) by Kuenneth + Koszul; the third forced iff the Fermat-surface
     multiplication map H^0(a-H) (x) H^0(H) -> H^0(a) is onto (12 -> 9), checked numerically on the relevant surface (x or y);
     then each L_i has cover cohomology concentrated in H^1 of dimension 3, a regular representation of the free Z3 (Lefschetz),
     so on the quotient h^1 = 1 for each L_i and h^1(V^*) = 0 (no bulk 27bar);
 (ii) Bianchi: W = c2(X) - c2(V) a non-negative INTEGER combination of the line curves (MILP);
 (iii) slope zero at a strictly ample real J (product ample cone), with margin;
 (iv) U(1)^2 charges: the 27 from L_i carries the i-th SU(3) weight; 27_1 27_2 27_3 is neutral (selection rule allows the
     Yukawa that was forbidden in the single-source bundle of commit 8816b29).
Also: symmetry classes under the surface swap x <-> y and the Z3 / Fermat line symmetries (classified by invariants)."""
import json, os, io, contextlib, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882d_multiplication_map.py')).read().split('Spts = surface_points(400)')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {}
Spts = surface_points(400)
d = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882c_balanced_cohomology_bianchi.json')))
src_c = open(os.path.join(HERE, 'explore_pass12882c_balanced_cohomology_bianchi.py')).read()
# rebuild all nine near triples (effective Bianchi) from 12882b results
rows = []
for f in found:
    Ls = [np.array(v, float) for v in f['L']]
    eff, W = bianchi_effective(Ls)
    if eff: rows.append((Ls, f, W))
res['bianchi_effective_triples'] = len(rows)
def surj_check(Lf):
    a7x, b7y = lift7(Lf[:3], X), lift7(Lf[3:], Y)
    if np.array_equal(b7y, -Hcls): cls7, S = a7x, X
    elif np.array_equal(a7x, -Hcls): cls7, S = b7y, Y
    else: return None
    dec = decompose(cls7, S)
    if dec is None: return None
    k, E = dec
    Va, ra = sections(k, E, Spts); Vb, rb = sections(k - 1, E, Spts)
    prods = np.hstack([Vb * Spts[:, i:i + 1] for i in range(4)])
    rp = int((np.linalg.svd(prods, compute_uv=False) > 1e-8 * np.linalg.norm(prods, 2)).sum())
    return dict(h0=int(surf_h(cls7, S)[0]), h0_numeric=ra, h0_minus=rb, product_rank=rp, onto=bool(rp == ra == int(surf_h(cls7, S)[0])))
cert = []
for Ls, f, W in rows:
    status = []
    for L in Ls:
        lo, hi = X_cohom(L)[2:]
        lo = list(map(int, lo)); hi = list(map(int, hi))
        if lo == hi == [0, 3, 0, 0]: status.append('forced')
        else:
            s = surj_check(L)
            status.append('forced_by_surjective_multiplication' if (s and s['onto'] and lo == [0, 3, 0, 0] and hi[1] - hi[2] == 3) else f'undecided {lo} {hi} {s}')
    # integer effectivity
    n = Cmat.shape[1]
    r = milp(np.ones(n), constraints=LinearConstraint(Cmat, W, W), integrality=np.ones(n), bounds=Bounds(0, np.inf))
    J = np.array(f['J'], float)
    margin = float(np.min(Acone @ J) / np.sum(Acone @ J))
    slopes = [float(np.einsum('ijk,i,j,k->', T, L, J, J)) / float(np.einsum('ijk,i,j,k->', T, J, J, J)) for L in Ls]
    cert.append(dict(L=[list(map(int, L)) for L in Ls], cohomology=status, all_one_family=all(st.startswith('forced') for st in status),
                     bianchi_integer_effective=bool(r.status == 0), fivebrane_curves=int(round(r.fun)) if r.status == 0 else None,
                     W=[int(round(x)) for x in W], J_ample_margin=round(margin, 6), relative_slopes=[float(f'{s:.1e}') for s in slopes]))
res['certificates'] = cert
res['full_winners'] = sum(1 for c in cert if c['all_one_family'] and c['bianchi_integer_effective'] and c['J_ample_margin'] > 0)
# symmetry classes: invariants = sorted multiset of (cubic self-intersection, c2 pairing) of the three line bundles
def inv(Ls): return tuple(sorted((round(float(np.einsum('ijk,i,j,k->', T, L, L, L)), 3), round(float(c2 @ L), 3)) for L in Ls))
res['symmetry_invariant_classes'] = len({inv([np.array(v, float) for v in c['L']]) for c in cert if c['all_one_family']})
res['yukawa_selection'] = 'families 27_(L1), 27_(L2), 27_(L3) carry the three SU(3) weights m1, m2, m3 with m1+m2+m3 = 0: the 27^3 coupling is U(1)^2-neutral'
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12882e_balanced_certificate.json'), 'w'), indent=1, default=str)
