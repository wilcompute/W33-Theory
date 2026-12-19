# CP² after Passes 12994 through 12999

The comparison uses master cac0150c4. Six scientific commits (03fc6369, 3e7b6642, 5c147da3, b0813477, 73f6e2ae, cac0150c) and six empty reservation commits followed 59be9f544. Pass 12994 relaxes the qubit conic to general projective qutrits. Pass 12995 uses real sizes in a chosen phase convention. Pass 12996 introduces an axion and charge assignments. Pass 12997 adds running and a flux-decay calculation. Pass 12998 separates equal sizes from the right angle. Pass 12999 finds tension in held-out quark angles. This audit tests the geometry and effective flavor calculation. It assumes the numerical input table of Pass 12999 and does not independently validate the vacuum, anomaly cancellation, axion, lifetime, current experimental inputs or the running prescription.

## Why a choice of phase reference changes a prediction

Each Hermitian term w w* is a function of a ray. A Majorana term w w^T with real weight is sensitive to its phase. A covariant completion is to choose a center j and transport each w_i into phase with w_j by multiplying by (w_i* w_j)/|w_i* w_j|. Nonzero link overlaps are required. Under independent rephasings of the original input all columns now change by just the central phase. Thus the resulting Majorana matrix only gains an overall phase and observables are unchanged. Transport along different trees differs by the triangle holonomy. With complex independent weights it could be absorbed, but the real-weight restriction makes the tree physical.

The published parametrization already realizes center 2, since its links to 1 and 3 are real positive. No implementation bug is implied. We test whether its physical choice is identified by this fit. We repeat the Pass 12999 free down-ratio fit with the same running and six CKM inputs. For each branch freeze the charged fit, scan four relative neutrino signs and four ratio starts for each tree, then locally refit all continuous parameters in the best fixed-geometry sign branch. These are local minima, without a global search over disconnected branches. The column delta is the triplet convention in degrees.

| Branch | Center | Joint chi squared | delta | Sum of masses (meV) | Effective Majorana mass (meV) |
|---|---:|---:|---:|---:|---:|
| 12 | 2 | 11.586 | 14.56 | 59.46 | 2.750 |
| 12 | 1 | 11.917 | 10.19 | 59.39 | 2.743 |
| 12 | 3 | 21.671 | 9.97 | 59.53 | 2.634 |
| 4 | 2 | 15.762 | 14.69 | 59.45 | 2.764 |
| 4 | 1 | 16.025 | 10.41 | 59.38 | 2.757 |
| 4 | 3 | 25.480 | 10.07 | 59.52 | 2.646 |

The mass sum barely changes. The earlier narrow delta estimate is conditional on the phase convention being selected physically. The new fit does not eliminate the earlier quark tension. No Gaussian significance is assigned to the discrete tree comparison. The Leech exclusion in LOGICAL_SIGN.md uses different assumptions, particularly real ray Gram matrices, bounded overlaps and a positive charged inverse matrix. The unrestricted complex CP² model evades those assumptions.

## A mechanism for a right angle, with a failure test

At the distinguished center project the transported outer states to its orthogonal complement and normalize. Let u,v be these unit tangent vectors. Their real inner product in the underlying four-dimensional real tangent space is c=f cos(phi), with f the overlap coefficient used by the parallel fit. Form the rectangular exchange matrix J with these two real columns. The symmetric Hamiltonian with off-diagonal blocks J and its transpose has nonzero eigenvalues plus and minus sqrt(1+c) and plus and minus sqrt(1-c), with degeneracies understood by continuity.

Filling both negative levels gives energy

    E = -sqrt(1+c) - sqrt(1-c).

For nonzero f this is minimized exactly at a right angle modulo pi. The second derivative there is f²/2. The energy gain relative to aligned phase is about 0.137 and 0.135 in unit exchange energies. This is a three-point interaction through the shared real tangent space. It needs neither a separately inserted CP-odd energy term nor a chosen value of the angle. It still assumes two occupied levels, the use of the real tangent metric, fixed shape parameters and a distinguished center. With one occupied level the preferred phase runs to the endpoints. With the complex Hermitian Gram the spectrum loses all angular dependence. Both controls are computed in tangent.py.

Add epsilon times the outer pair overlap squared. The absolute coefficients shifting the optimum by three degrees are about 0.130 and 0.126 in this normalization. No physical value of epsilon has been derived. At a right angle the outer pair has squared overlap p13=p12 p23 + (1-p12)(1-p23) f², where pij are transition probabilities. The two central links happen to be the strongest at both fitted shapes. In centers.py we therefore weight tangent columns by their link magnitudes and allow the central assignment to change. Although center 2 wins at the fitted angle, varying the phase along the original family produces a lower energy for center 3, near 40.9 degrees (branch 12) or 141.0 degrees (branch 4). This counterexample prevents the fixed-center construction from being read as a full vacuum-selection result. The charge-asymmetric center in Pass 12999 is one possible additional input.

## Reproduce

Run trees.py, then refit_trees.py, then redirect tangent.py and centers.py standard output to tangent.json and centers.json. The first two use existing analysis scripts and data at cac0150c4. Their JSON records retain fitted settings and residuals. The control exchange matrices are dimensionless and make no claim about a physical energy scale.
