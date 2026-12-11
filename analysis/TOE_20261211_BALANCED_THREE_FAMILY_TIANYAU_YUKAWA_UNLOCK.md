# 2026-12-11 — Balanced three-family Tian-Yau line-bundle sums: the U(1)^2 Yukawa obstruction lifted

Pass 12882 (Claude). Built on parallel commits 8816b29, f2d73db, a5ceefb, 02d88ad, 435257d, 401ded5. New files only.

## Problem
The explicit mirror-free bundle V=(L1+L2+L3)^* (8816b29) takes all three families from L1, so the E6 cubic 27^3 has U(1)^2 charge
3 m1 != 0 and vanishes; balanced triples (one family per L_i) were excluded at hyperplane classes J = t Hx + s Hy (f2d73db), and a
scan over integral product ample classes found none (02d88ad, "not an exact infeasibility certificate").

## Result
Real Kaehler classes suffice: there are balanced split SU(3) bundles V = L1 + L2 + L3 on the free Tian-Yau quotient with
 - each L_i of cover cohomology h^* = (0,3,0,0): a regular Z3 representation (free action, Lefschetz), so on the quotient
   h^1(L_i) = 1 and h^1(L_i^*) = 0 -> exactly one 27 from each L_i, no bulk 27bar;
 - L1.J^2 = L2.J^2 = L3.J^2 = 0 exactly (relative residual ~1e-16) at J strictly inside the product ample cone (relative margin
   0.004), an open 4-dimensional family of non-hyperplane Kaehler classes -> polystable with zero slopes;
 - c2(X) - c2(V) a non-negative INTEGER combination of 36 line curves (MILP) -> topological Bianchi with fivebranes;
 - the three families carry the three SU(3) weights m1, m2, m3 (m1+m2+m3 = 0): 27_1 27_2 27_3 is U(1)^2-neutral.
Example (invariant coordinates (Sx | Sy), basis of pass 12882a; H = (-1,-1,-1) on each side):
 L1 = (-2,-3,-2 | 1,1,1), L2 = (1,0,1 | -1,-1,-1), L3 = (1,3,1 | 0,0,0).  Nine such triples, one class under the symmetries.

## Certificates
- Invariant lattices built from scratch (27 Fermat lines, meeting graph -> standard Z^{1,6}, integral Z3 matrix, integer kernel);
  validated: Hx^2 Hy = 9, c2.Hx = 36, parallel L1 = (-H,U) has quotient index 3.
- Cohomology: surface (del Pezzo) algorithm + Kuenneth + Koszul (X = (1,1) in Sx x Sy).  Two L_i forced; the third is forced iff
  the Fermat-surface multiplication H^0(a-H) (x) H^0(H) -> H^0(a) (12 -> 9, a = 3H - 3 lines) is onto: rank 9 numerically.
- Scripts: analysis/explore_pass12882a..f_*.py; data/explore_pass12882*.json.

## Yukawa status
Not forced to vanish: the Blesneag-Buchbinder-Lukas vanishing theorem (arXiv:1607.03461, eq. 4.12) needs tau1+tau2+tau3 < dim A;
here types (2,2,1) sum to 5 >= dim(Sx x Sy) = 4 (the theorem is stated for products of projective spaces; extension to S x S
assumed), and a Kuenneth bidegree count leaves a (2,2) term.  The actual value (ambient integral of mu ^ nu1 ^ nu2 ^ nu3) is not
computed.  Not addressed: HYM metric, singlets, brane matter, instantons, kinetic normalisation.
