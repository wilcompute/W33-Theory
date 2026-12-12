# Type-2 Koszul lift: design note (pass 12899)

Goal: the 1_12 and 1_31 four-point couplings C(Q, L, R, 1) needed for the full first-order CKM test
(V_cb ~ eps^2, V_ub ~ eps^3) and for the parallel "common shear obstruction" check.

Status: **derivation only, not implemented.** The 1_23 channel (type-1 classes) is computed (12884c, 12897b).

## Setting
- A = Sx x Sy (product of Fermat cubic surfaces); X = {p = 0} with p bilinear of bidegree (1,1).
- Type-2 classes on X are images of H^2(A, L - N) under the Koszul connecting map (N = O(1,1)), not restrictions of H^1(A, L).

## Lift for the 1_31 channel
1. Represent the singlet class phi in H^1(X, L3) by phi_hat on A with dbar(phi_hat) = p * Psi0. Psi0 is a type-2 representative and omega1 is the family class.
2. Solve dbar(Psi1) = Psi0 = phi_hat*omega1 - omega_phi*nu_hat1. This is solvable because H^3(A, L3 - N) = 0.
3. Solve dbar(K) = omega_phi*omega1 - p*Psi1. This is solvable because H^2(A, L3) = 0.
4. Form F = K_Q omega2 omega1^R - omega1^Q omega2 K_R. The antisymmetric combination makes the non-p parts of dbar(F) cancel.
5. Set G = dbar(F)/p, then C31 = int_A mu ^ G (residue pairing; mu is the A-level holomorphic form).

## Engine requirements
- Kuenneth Cech cochains on Sx (x) Sy: cover U_i x V_j (16 opens). Store cochains as tensor products of the existing single-surface Cech data (explore_pass12883_common).
- Coboundary solves at A level. They separate into Sx and Sy blocks; the Sy factor needs minimal-model representatives.
- Division by p at cochain level is an exact linear solve mod P, as in the existing `divide`.
- Validation: run the same pipeline on the 1_23 channel and reproduce the 12884c tensor up to GL3^3.

## Estimated size
Roughly 600-900 lines. The main cost is the Kuenneth cup and the trace on A (a degree-4 residue).

## Update (pass 12900c): solvability verified
For the physical triple, Kuenneth on the del Pezzo factors gives H^3(A, L3 - N) = 0, H^2(A, L3) = 0, H^3(A, L2 - N) = 0 and H^2(A, L2) = 0.
So every coboundary solve in the lift is unobstructed.
A-level types: 1_12 lives in H^2(A, L1 - L2 - N) (dim 100, type 2), and 1_23 in H^1(A, L2 - L3) (dim 32, type 1).
