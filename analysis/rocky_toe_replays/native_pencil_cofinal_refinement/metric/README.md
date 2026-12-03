# A Regge edge-length profile sees hybrid poles, but their strength is not fixed by the static lift

This is a source-resolved replay of the curved six-hinge hierarchy
witness, not a new Lorentzian Regge action. The metric observable is the
amplitude of an explicitly normalized fine-edge profile (one collective
coordinate). It is not a full-mesh resolvent or a projection onto
transverse-traceless curvature. No graviton claim follows.

## Replay

Use Node.js and Python with NumPy/SciPy. The upstream geometry file is
[pinned](https://github.com/wilcompute/W33-Theory/blob/0b4a1f8a98dc3964187f42a76b6ea458f66d870c/analysis/rocky_toe_replays/conditional_photon_auxiliary_gravity/regge_hierarchy_aux.js).

```bash
node regge_port.js /path/to/regge_hierarchy_aux.js > regge_port.json
OPENBLAS_NUM_THREADS=1 python regge_pole_response.py regge_port.json
```

The JSON is generated data, not an input certificate. The text file
captures the replay. The independent dense check reconstructs the full
coupled SPD matrix at n=8 and agrees with the reduced resolvent poles
and weights to the stated numerical tolerance.

## What is from geometry, and what is supplied?

The midpoint edge of the m=2 triangulation is split into n links in
the m=2n triangulation. Set the perturbation of each squared length
to h times its background squared length times
sin(pi(i+1/2)/n), with other edge lengths fixed. Thus h is the same
dimensionless metric amplitude at all resolutions, not a unit absolute
squared length on a shrinking edge. This is a *line-supported* variation
with a smooth profile along the line, not a bulk smooth perturbation
in four dimensions. We do not infer continuum gauge invariance from it.

For each of six intermediate hinges, build both source arrays by
enumerating actual fine-simplex stars. U_i is the sum of live deficit
derivatives supported on that hinge from fine edge i; V_i is the
intermediate proxy-area derivative contribution on that edge. The
previous static correction represents the distributed cross term
2(sum U)(sum V), with the opposite sign needed to cancel the
route-specific bilinear. This calculation isolates only that bilinear,
not the remaining local part of the entire Regge Hessian. For
reproducibility fix the reciprocal factor scaling
U -> U/n^(3/2), V -> V*n^(3/2). Static response would also permit
other reciprocal choices. Across n=8..512 the two-auxiliary lift
cancels this isolated term within 4.9e-13 absolute. At n=512 its
coefficient is -0.00973542 and n times it approaches -4.98452.
There is substantial cancellation of the positive and negative
static pieces, which does *not* imply cancellation of dynamical
pole weights.

Next give the auxiliary chains and h canonical positive kinetic
terms. With auxiliary stiffness K>0 and actual port vector b coupled
to h, choose the supplied positive metric stiffness before elimination
to be 1+b^T K^-1 b. The unit static susceptibility is a comparison
condition, and the Schur complement makes the full stiffness SPD.
This construction uses a scalar profile restriction and does not
prescribe those contact or metric kinetic terms for the full mesh.

Writing z=omega^2 and grouping equivalent auxiliary eigenvalues,
the h response has inverse

  F(z) = 1-z - z sum_j w_j/[lambda_j(lambda_j-z)],
  w_j = ||P_j b||^2.

Bare bright auxiliary eigenvalues are *zeros* of the h response,
not poles. Between bright eigenvalues a hybrid pole has positive
spectral weight 1/(1+sum_j w_j/(lambda_j-z)^2). Orthogonal combinations
inside degenerate auxiliary eigenspaces are dark to h. This test
resolves true hybrid poles rather than reading them off the inverse
propagator.

## Result and time-scale falsifier

With (K,b) = (n^2 K_link,n b_link), the link clock is set so that the
auxiliary traversal speed over the fixed-length chain is O(1). At
n=512 the first three hybrid z and weights are respectively
(0.599744,0.554057), (3.224209,0.219861), (28.177950,0.223923).
The lowest inverse-kernel weight alone is 1.85519, approaching
1.83296 from a direct continuum mode integral: the exact mixed
chain port acts on the normalized low sine eigenmode as
sqrt(2/n)[sin(pi x/2)-x (pi/2)cos(pi x/2)] at leading order.
Together with U_i and V_i's measured constant geometric
coefficients times the imposed sine profile, its Riemann sum yields
the nonzero limiting value printed by the replay. Only the tested
profile and mediator construction are covered.

Keeping instead unit junction springs and the same static response,
the first two z values become 4.47e-6 and 2.40e-5; their weights are
2.73e-6 and 6.11e-6. This separation is expected: scaling
(K,b)->(c^2 K,c b) preserves the static subtraction exactly. At
fixed y=z/c^2 the low hybrid equation loses the direct -z term as
c goes to zero, while its pole weight is O(c^2) on a simple separated
branch. The two clocks differ in the actual h response despite their
identical static target. Deriving a physical kinetic normalization
and retaining only modes visible to full gauge-invariant curvature
or matter correlators remain necessary for a gravity claim.

Context: [Bahr and Dittrich, Improved and perfect actions in discrete
gravity](https://arxiv.org/abs/0907.4323) construct perfect Regge actions
in specific settings; the present static auxiliary realization and
choice of a time evolution are narrower and distinct.
