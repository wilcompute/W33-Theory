# Pass 13099: masses for the flux partners, two corrections, and computed normalisations

> **Correction (Pass 13105):** the singlet-only fits used here stopped integrating near 4e13 GeV because of a solver failure. Corrected numbers are in `PASS13105_ROUND.md`; the stored JSON files have been regenerated.

Scripts `analysis/toe_pass13099_{masses,long,select,norms}.py`, `research/flavour_check/u_only_profile.py`; test `tests/test_toe_pass13099.py`; paper v0.7.

## Corrections to Pass 13098
1. "The step is 6.16, not 2 pi" was an artefact of fixing x_u = 0.6. With x_u free: chi2 1.2, x_u = 0.459, first step 6.26 +- 0.03, second step not determined (when M_3 << x_u v' the top mass no longer depends on M_3). Equal steps of 2 pi give chi2 3.5 at x_u = 0.565. So 2 pi is allowed, but equality of the steps is an assumption in the singlet-only model, not a result.
2. "All 7 quark normalisations are independent" was wrong. I required symmetries to keep the Z3 charge; norms are computed on the covering space, where all permutations act. There are two values.

## 1. Where the partner masses can come from
- Parallel 62f55ca71 (matter.md, section 4) proves the obstruction on del Pezzo surfaces: the mass needs a neutral adjoint field in H^0(K_S) = 0.
- General surface with a.K = 0 and no other cohomology: N_U = 4 N_X + 3 chi(O_S). Families of U = 3 chi. With p_g = q = 1, chi = 1: still three, and one adjoint field exists.
- Elliptic surface over a torus, a = P - O (P a second section): U modes sit at the zeros of y_P, where 2P = O. Three points with b1 + b2 + b3 = 0. The adjoint field gives a diagonal mass matrix M_i = |Phi(b_i)|, up to the scale of Phi, not v'^2/M.
- Hierarchy: 1450 random surfaces (50 of 1500 lost by the root finder) give at most ln(M1/M3) = 2.0; needed 12.3. Long tori: 20% exceed 12.3 at Im t = 16, 67% at 32; two steps within 10% of 6.17 in 0.35%. Possible, not predicted.
- Small partner masses near the zero of Phi would come as two equal large ones and one small one; this shape is excluded by the data.
- Costs: q = p_g = 1 leaves two light adjoints of each gauge group; flat base metric and leading-order localisation assumed; no global model.

## 2. Up and down partners in one geometry
Down partners cannot come from the bulk the same way: in E7 the real 10 appears with b and -b, so N_D = -b^2 is even, never three. They must sit on a matter curve. A curve with trivial flux degree and three 10s gives a symmetric M_Delta and an unrestricted M_D, as the model needs. That both share the S of the up sector is not derived. **Open.**

## 3. Does E8 select a flux?
- Energy: flux energy is proportional to -a^2, so the cheapest nonzero flux is a root, and that is the case with exactly three U and no (3,2,2). Zero flux is cheaper still.
- Exchange: on the 120 root lines (degree 56, spectrum 56, 8, -4) an E8-symmetric rule has the uniform state as its lowest state. It selects no root. Only the shape of the surface (J.a = 0) can.

## 4. Step against x_u
Equal steps, best x_u: 6.05: 63, 6.10: 37, 6.15: 17, 6.20: 5.7, 6.25: 1.8, 6.283: 3.5 (sign -1); 6.283: 6.6 (sign +1).

## 5. Normalisations at the symmetric Tian-Yau point
Weil-Petersson norms by Monte Carlo (method as in Keller-Lukic and arXiv:2401.15078, which treats Tian-Yau too; not compared number by number). Control: quintic 0.1935 +- 0.0013, exact 0.1923. Q: 0.016 for x_a x_b x_c, 0.009 for x_a^2 x_b; ratio of couplings at most 1.8.
Couplings Q Q^c lambda: 53 nonzero, sizes 1 and 1/3. Random vacuum values of order one spread the seven masses by ln = 2.4 (median), 5.5 (99.9%). Needed 12.3. **The hierarchy is not in the couplings; it must be in the vacuum values.** First point where the geometry could have explained it and did not.

## Parallel commits
62f55ca71: complete spectrum of the polar exchange for all ranks; clock with blocks of bounded entanglement; mass obstruction (used above). 3456dd391: clock capacities 43 and 308.
