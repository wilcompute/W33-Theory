# Can opposite volumes give one handedness and one arrow?

This extends [the family-erasure and opposite-volume result](../action_response_20261231/README.md) and [the spinor volume construction](../reciprocal_volume_witness_20270101/volumecode.md). Run `python -B verify.py` with NumPy and SymPy. Results are regenerated in results.json. The construction is an explicit conditional model. No identification of an internal family operator with a physical Weyl fermion is assumed as a theorem.

**Main result.** In a model where opposite three-cycle phases control clock motion and the normal hopping of a Wilson slab, flipping the phase reverses both the signed clock velocity and the boundary Weyl velocity. There is an exact bulk unitary equivalence at fixed signed tick. It extends beyond the cone and survives a class of spatial disorder. Two costs are easy to overlook. Single-temperature populations invert in tick coordinates and the opposite surface still exists.

## Input audit

GitHub master at the opening check was 7d2565b46, the previous analysis. The last parallel inputs were 5011d5aaa and f435ca815 (Life 0.166). We checked the repo history for domain walls, chirality and mirror fermions and used the following constraints.

* [Uniform mirror chain](../local_causal_phase_seams_20261231/chiral.md) warns against interpreting a gapped dimer as a uniform symmetric ground state.
* [All-momentum slab](../volume_mass_response_20261231/chiral.md) and [Green inertia](../winding_causal_response_20261231/chiral.md) require tracking unwanted modes outside a low-energy projector.
* [Dispersive auxiliaries](../shape_reciprocal_growth_20261231/chiral.md) and [wavelet filters](../protected_exchange_forces_20261231/mirror.md) motivate testing the gauge charge and all corners explicitly. We do not assume successful mirror removal.
* [Earlier angular flip](../reflection_constraint_records_20270101/coxeter.md) and the previous scalar patch motivate a separate test of nonlinear Regge action and first variation.

## How to read the results

| Check | Result and scope |
|---|---|
| matter | Per family orientation, signed bulk degree, two face signs and tuples (number of pi components, total zero modes, first nonzero absolute energy) at slab corners |
| clock | Direction mean, spin and family correlations, then (forward probability, reversal probability, naive KL, parity-aware KL) |
| relational | Maximum signed-tick propagator mismatch in 45 tests, plus minimum gap bound with explicit mixing |
| vacuum | Clock sign, lab, tick and canonical cone signs, canonical charge, then thermal energies at opposite signs |
| selector | Dimensions of the operator span and subspace annihilating both codewords, in exact arithmetic |
| encoded | Paired logical selector gap and trace of its orientation |
| tape | Initial error, mutual information, forward versus freshly initialized reverse path KL in nats |
| regge | Nonlinear finite refinements, derivatives and Hessian probes detailed below |
| returns | Signed log determinant, finite positive-mark void odds, and truncation residuals |

See [orientation and clock](orientation.md), [the selector proof](selector.md) and [gravity](gravity.md). All named physical inputs and failure cases are part of the result.
