# The normal force of a vacuum transition marks a double-six

This calculation uses the normalized variable X=H/72 on the affine Gram family from TOE_20261218_RANK_FIVE_27.md. Restrict X to be positive semidefinite. Use the dimensionless Euclidean action with kinetic term ||X'||^2/2 and potential ||X^2-X||^2/2. Both use the Frobenius norm. These choices define a candidate model and fix its units. Scripts use prefix toe_20261218_.

## Exact constrained trajectories

For endpoints A and B among the 27 projectors set X=A+s(B-A). Write Delta=B-A. Then X^2-X=-s(1-s) Delta^2. The zero-energy trajectory within this segment satisfies

    s' = r s(1-s),   r = ||Delta^2|| / ||Delta||.

Its action is ||Delta|| ||Delta^2|| / 6. A time translation is free. The full stationarity question depends on the cone. For feasible variations the residual (2X-I)(X^2-X)-X'' must have nonnegative pairing with inward directions, modulo the affine normals.

| relation | count | r | segment action | least top-five gap |
|---|---:|---:|---:|---:|
| skew (Schlaefli) | 216 | sqrt(3)/2 | 5 sqrt(3)/8 | 1/2 |
| intersecting | 135 | 1 | 1 | 0 |

For intersecting lines the residual vanishes. For each skew pair let K be the projector onto the shared kernel within the incidence 15-space. It has rank five. For ovoid o write t_o for the unit vector proportional to 1 minus four times its indicator, normalized by sqrt(120). The exact residual restricted to the 20 affine directions is the restriction of

    s(1-s) N,    N = (3/8) K + (15/16) t_o t_o^T.

Here o is a *particular* common ovoid chosen by the equations. N is positive semidefinite and supported in ker X. Therefore tr(N(Y-X)) >= 0 for all feasible Y. This establishes first-order constrained stationarity. It does not prove global least action or fix semiclassical fluctuation prefactors. transition checks all 351 endpoint pairs with integer arithmetic. Both sides are cubic polynomials in s vanishing at 0 and 1, so the additional evaluations at 1/3 and 2/3 suffice.

Each skew pair has six common ovoid candidates. Exactly one matches the stated normal formula. The distinguished eigenvalue is 21/16 versus 3/8 on four other directions. Every one of the 36 ovoid labels occurs six times. For each label the six edges pair twelve configurations in two groups of six mutually skew lines, with only opposite pairs skew across groups. These are the 36 double-sixes of the marked cubic surface. The map emerges here from a constrained equation of motion. This count alone is classical.

## Why positivity matters

dynamics discretizes time on [-12,12] with 80,160,320 intervals. A free affine optimization lowers the skew action to .94184 and reaches minimum eigenvalue -.15612. These matrices cannot be Gram matrices. For intersecting lines it approaches .99995. cone_instanton checks two local tangent programs with CVXPY and a quadratic Bezier trial in the hull of the 27 endpoints. The trial returns the straight skew path. The exact normal calculation supersedes the numerical stationarity test.

An intersecting transition has smaller straight action but closes the internal band gap. Projected adiabatic hopping is therefore singular on the lower-action segment. For the gapped edges negative unit polar hopping has ground multiplicity 15 on the vector sector. A scalar with nonnegative hopping strengths a and b on the two relations has the unique uniform ground state of energy -16a-10b if at least one is positive, by connectedness. The vector overlap blocks without polar rescaling commute and have joint eigenvalues (-2,1), (1,-2), (4,4) with multiplicities 60,60,15. The dynamics code checks commutation via integer blocks and diagonalizes numerically. See TOE_20261218_SPIN_AND_OPTICS.md for the lift and the exact one-relation spectra.

## Conditional Lorentzian construction and obstruction

causal checks every skew edge. Its six ovoid axes can be oriented as a regular simplex in the common kernel. Taking the distinguished unit vector t as the time direction, the five remaining vectors have time projection -1/5. Their spatial projections form a regular four-simplex. If all five are required to be null for an isotropic spatial metric, the form is proportional to I-25 t t^T with eigenvalues (-24,1,1,1,1). The null requirement is an additional postulate. The positive action alone selects an axis, without a Lorentzian sign.

Each vacuum is incident to 16 different selected axes. There is no single axis in the ambient frame shared by those transitions. A symmetry permuting the normalized five rays fixes their sum and cannot realize unrestricted boosts. This leaves a dynamical compensator, a four-dimensional spacetime and an Einstein limit to derive. Compare the separate dynamical symmetry breaking assumption in [Cartan gravity](https://arxiv.org/abs/1311.4481).
