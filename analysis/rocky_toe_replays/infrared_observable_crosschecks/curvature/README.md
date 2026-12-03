# Multi-observable Regge response without readout-specific retuning

This is a replay of the six-hinge route-specific Regge discrepancy under more than one geometric readout. The model has four line-supported squared-edge perturbation profiles. It is not a full-mesh gauge-invariant curvature calculation: deficits are intrinsic to the fixed triangulation, but this replay does not construct the quantum-gravity gauge quotient or a Lorentzian Regge dynamics.

## Shared four-profile system

The fine subedges of the selected intermediate edge carry fractional perturbations sin(j pi x), j=1,2,3,4, with centers x=(k+1/2)/n. The first profile is unchanged from the earlier one-profile test. Keep the same fine-star and proxy-area derivatives and the reciprocal n^(3/2) scaling of each pair of factors. Reconstruct all matrix entries by polarization of the auxiliary source formulas. The targeted static route discrepancy is numerically rank one, with departures below 5e-17, and the static auxiliary correction cancels the entire four-profile matrix to 4.4e-14 or better.

The model is constructed only once per resolution: kinetic matrix identity, link clock block K, port matrix B, and supplied bare metric stiffness I+B^T K^-1 B. Compare (K,B) and (n²K,nB) with exactly the same metric block. They have identical static susceptibility I and both full stiffnesses are positive definite by the Schur criterion. The contact and clock choices are supplied, not derived. No parameter is independently fitted to any readout or frequency.

For each actual fine hinge in the six intermediate parents, compute the linearized deficit from its adjacent simplices and weight it by the unperturbed fine area. Sum the resulting readouts against the four smooth weights 1, 2x-1, 6x²-6x+1, and exp(-32(x-1/4)²). Here x is the coarse barycentric edge coordinate of the triangle centroid. The area-weighted sums have a common 4n factor to compensate line refinement. These are weights on the **deficit variation**, not derivatives of area times deficit. For reporting the directional response, row-normalize each readout by its Euclidean norm in the common metric coordinates, identically for both clocks. Raw gains are also recorded. We retain the six individual-hinge contributions for the SVD check of whether the readouts resolve the four-profile space.

## Proof of an observable-independent ordering

Use squared Euclidean frequency t=nu² and auxiliary link eigenvalues lambda_j>0. Let b_j be the rows of B in an orthonormal auxiliary eigenbasis, with repeated eigenvalues retained. Under clock rescaling c, the projected inverse metric response is exactly

```
F_c(t) = (1+t) I + t sum_j b_j^T b_j / [lambda_j (c² lambda_j + t)].
```

For any t>0 every coefficient decreases under increasing c, so F_c decreases in positive-semidefinite order and F_c^-1 increases. The inequality is strict in the full supplied metric space if B has full column rank. Congruence by the readout matrix preserves the positive-semidefinite ordering, so it cannot be avoided by choosing another linear combination. This is an exact property of this class of positive quadratic completions, not a numerical extrapolation or a claim for a different kinetic term.

The real-frequency poles are found from the coupled SPD system, not from poles of the inverse response. Rotations inside each degenerate auxiliary eigenspace discard directions with negligible numeric coupling (<5e-13) and retain the bright directions. At n=8 the unreduced direct dense diagonalization reproduces positions and projected residues to absolute 4e-12; its Euclidean response agrees to 4e-13. Canonical metric kinetic terms give unweighted total modal residue I (completeness), while the static match imposes the same inverse-eigenvalue moment I. Thus even these two match conditions leave the observable pole distribution underdetermined.

## Observed result

At n=256 and Euclidean nu=1, the two clock responses in the four normalized readouts are:

| Readout | Unit link | Fixed length | Fraction of unit-link residue at omega² <= 1 | Fraction for fixed length |
|---|---:|---:|---:|---:|
| Mean | .172613 | .406922 | .000124 | .646930 |
| Odd dipole | .191054 | .426131 | .000270 | .702287 |
| Even quadrupole | .143534 | .468323 | .000172 | .872746 |
| Left window | .294563 | .490295 | .000315 | .959255 |

The fixed-length Euclidean response is at least 50.58% larger than the unit-link one at nu=1 in **every** nonzero linear combination of the four readouts, not just those tabulated. The extrema of the low-band residue fraction over their span are [.38516796,.98774576] for fixed length and [.00002686,.00059078] for unit link. These ranges are eigenvalues in the canonical metric coordinates (or generalized eigenvalues with the readout Gram matrix). The strongest discrimination is therefore not owned by a single profile or a favorable curvature readout. This is a finite refinement calculation; low-residue decay at a fixed threshold has not been analytically bounded as n goes to infinity.

## Replay

Use Node.js and Python/NumPy/SciPy. The geometry source is [pinned here](https://github.com/wilcompute/W33-Theory/blob/0b4a1f8a98dc3964187f42a76b6ea458f66d870c/analysis/rocky_toe_replays/conditional_photon_auxiliary_gravity/regge_hierarchy_aux.js).

```sh
node curvature_ports.js /path/to/regge_hierarchy_aux.js > curvature_ports.json
OPENBLAS_NUM_THREADS=1 python curvature_response.py curvature_ports.json
```

The temporary JSON is generated by the replay. The archived text records n=8,16,32,64,128,256.

Comparators: [Bahr, Dittrich and Steinhaus, perfect discretization of reparametrization-invariant path integrals](https://doi.org/10.1103/PhysRevD.83.105026) use propagator matching rather than static matching; [Dittrich and Steinhaus, path-integral measure and triangulation independence](https://doi.org/10.1103/PhysRevD.85.044032) treat the linearized Regge moves. Neither derives the particular auxiliary clocks here.
