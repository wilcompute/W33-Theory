r"""Pass 12882c -- cohomology and Bianchi effectivity for the balanced slope-zero triples of pass 12882b.
Surface cohomology on a cubic surface (del Pezzo degree 3, -K = H): for a divisor D (in the 7-dim standard lattice):
  repeat: if D.H < 0 -> h0 = 0; if D.l < 0 for some line l -> D := D - l (l is a fixed component); else D nef -> h0 = chi
  (nef on del Pezzo has no higher cohomology), with chi(D) = 1 + (D^2 + D.H)/2.  h2(D) = h0(-H - D) (Serre), h1 = h0 + h2 - chi.
S x S: Kuenneth.  X = (1,1) divisor in Sx x Sy: 0 -> O(D - Hx - Hy) -> O(D) -> O_X(D) -> 0.  The long exact sequence gives
exact h^q(X) when the connecting pattern is forced by vanishing; otherwise intervals.  Target per L_i on the cover:
h^*(X, L_i) = (0, 3, 0, 0) forced  =>  regular representation of the free Z3 (Lefschetz), so on the quotient exactly one 27
from each L_i and no 27bar.
Bianchi: W = c2(X) - c2(V) (as pairings with the 6 invariant divisors) must be effective; sufficient test by LP: W a nonnegative
combination of the pairing vectors of the curves l x {pt} and {pt} x l (l a line on either surface; these curves lie on X,
parallel commit 401ded5)."""
import json, os, io, contextlib, itertools
import numpy as np
from scipy.optimize import linprog
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882b_balanced_fast.py')).read().split('res[\'balanced_slope_zero_found\']')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {'balanced_slope_zero_input': len(found)}
def surf_h(Dfull, S):
    D = Dfull.copy().astype(int); lines = S['line_cls']; Hc = Hcls
    def chi(D): return 1 + (int(D @ Q @ D) + int(D @ Q @ Hc)) // 2
    def h0(D):
        D = D.copy()
        for _ in range(200):
            if int(D @ Q @ Hc) < 0: return 0
            neg = [l for l in lines if int(D @ Q @ l) < 0]
            if not neg: break
            D = D - neg[0]
        if not D.any(): return 1
        return chi(D)
    a = h0(D); c = h0(-Hc - D); x = chi(D)
    return np.array([a, a + c - x, c])
def lift7(coords, S): return np.rint(S['K'] @ coords).astype(int)
def kunneth(ha, hb):
    out = np.zeros(5, int)
    for i in range(3):
        for j in range(3): out[i + j] += ha[i] * hb[j]
    return out
def X_cohom(L):
    a7, b7 = lift7(L[:3], X), lift7(L[3:], Y)
    hD = kunneth(surf_h(a7, X), surf_h(b7, Y))
    hDm = kunneth(surf_h(a7 - Hcls, X), surf_h(b7 - Hcls, Y))
    # long exact sequence: ... -> H^q(D-h) -> H^q(D) -> H^q_X -> H^{q+1}(D-h) -> H^{q+1}(D) -> ...
    # bounds: h^q_X in [max(0, h^q(D) - h^q(D-h)) ... , h^q(D) + h^{q+1}(D-h)]; exact when both maps forced
    lo = [max(0, hD[q] - hDm[q]) + max(0, hDm[q + 1] - hD[q + 1]) for q in range(4)]
    hi = [hD[q] + hDm[q + 1] for q in range(4)]
    return hD.tolist(), hDm.tolist(), lo, hi
def forced_target(L):
    hD, hDm, lo, hi = X_cohom(L)
    exact = all(l == h for l, h in zip(lo, hi))
    return exact and lo == [0, 3, 0, 0], (lo, hi)
# Bianchi effectivity LP
curves = []
for S, off in ((X, 0), (Y, 3)):
    for l in S['line_cls']:
        v = np.zeros(6); v[off:off + 3] = S['K'].T @ Q @ l; curves.append(v)
Cmat = np.array(curves).T                                   # 6 x 54 pairing vectors of curve classes (cover)
def bianchi_effective(Ls):
    W = c2 + 0.5 * sum(np.einsum('ijk,i,j->k', T, L, L) for L in Ls)      # (c2(X) - c2(V)).E_k with c2(V) = -(1/2) sum L^2
    r = linprog(np.zeros(Cmat.shape[1]), A_eq=Cmat, b_eq=W, bounds=[(0, None)] * Cmat.shape[1], method='highs')
    return r.status == 0, W
rows = []
for f in found:
    Ls = [np.array(v, float) for v in f['L']]
    coh = [forced_target(L) for L in Ls]
    # also the duals: h^*(L^*) should be (0,0,3,0) by Serre (K_X trivial) -- automatic
    eff, W = bianchi_effective(Ls)
    rows.append(dict(L=f['L'], all_three_forced_0300=all(c[0] for c in coh), cohom_bounds=[c[1] for c in coh],
                     bianchi_necessary=f['bianchi_necessary'], bianchi_effective_by_lines=bool(eff),
                     W=[round(float(x), 3) for x in W], J=f['J']))
res['forced_one_family_each'] = sum(1 for r in rows if r['all_three_forced_0300'])
res['effective_bianchi'] = sum(1 for r in rows if r['bianchi_effective_by_lines'])
res['both'] = sum(1 for r in rows if r['all_three_forced_0300'] and r['bianchi_effective_by_lines'])
res['both_and_J_check'] = sum(1 for r in rows if r['all_three_forced_0300'] and r['bianchi_effective_by_lines'] and r['bianchi_necessary'])
res['winners'] = [r for r in rows if r['all_three_forced_0300'] and r['bianchi_effective_by_lines']][:8]
res['near'] = [dict(L=r['L'], bounds=r['cohom_bounds'], eff=r['bianchi_effective_by_lines']) for r in rows if r['bianchi_effective_by_lines']][:5]
# validation on the parallel bundle: L1 = (-H, U) should give cover cohomology (0,0,9,0)-type? record bounds
res['parallel_L1_bounds'] = X_cohom(np.concatenate([-X['H'], Uy]))[2:]
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12882c_balanced_cohomology_bianchi.json'), 'w'), indent=1, default=str)
