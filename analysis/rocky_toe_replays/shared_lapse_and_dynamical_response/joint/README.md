# A common lapse loop for an embedded surface and a Hamiltonian scalar
This is a reversible classical kinematic control with a supplied 2+1 Minkowski embedding; it is not gravity backreaction or quantum constraint closure. The scalar is solved from its own Hamilton equations, not defined by pulling back a known ambient solution or by applying the predicted shift. The continuum comparison is standard parametrized field theory; see [Barbero et al., Hamiltonian description of the parametrized scalar field](https://arxiv.org/abs/1507.05438) and [Teitelboim, constraint commutators](https://doi.org/10.1016/0003-4916(73)90096-1).

## One actual update
Use the preceding mesh's irregular chart, alternating triangles, area-averaged vertex stencils D_a, future normals n(X), and induced vertex metric g. Copy of the preceding basis replay is included unmodified as embedding.py. Let w be the fixed chart-area lumped vertex weights, b=sqrt(det g), z=(phi,p), and true canonical momentum w p. For lapse F use the scalar Hamiltonian
    H_F = (1/2) sum_i w_i F_i [p_i²/b_i + b_i g_i^{ab}(D_a phi)_i(D_b phi)_i + b_i m² phi_i²].
The scalar linear generator K_F has upper-right block A_F=diag(F/b) and lower-left block C_F equal to minus the weighted force Hessian. Its Cayley map at dt is a weighted symplectic midpoint step. For each half-cycle, solve the embedding implicit midpoint X'−X=dt F n((X+X')/2) and evolve z with K_F evaluated on the identical midpoint embedding. Reversing dt recovers both variables; scalar weighted symplecticity is conditional on the embedding path. There is no geometry momentum or feedback in this control. The sparse generators are local by stencil but their implicit inverse is not asserted to have strict finite range.

## Exact leading discrete commutator versus the geometric prediction
Take +M,+N,−M,−N and repeat with all step signs reversed, then divide net change by 2 dt². The leading matter bracket is
    B_z = [K_N,K_M]z + (delta_M K_N−delta_N K_M)z ,
where delta_F differentiates the embedding by F n. Its scalar component is
    (A_N C_M−A_M C_N)phi + p/b [ M delta_N log b−N delta_M log b ].
Compute delta_F log b directly by differentiating the edge-frame Gram matrix. The independent geometric predictor is beta^a D_a phi, where beta is extracted from the preceding exact finite-stencil geometric bracket (including its between-vertex normal overlaps). In the continuum on a smooth supplied surface delta_F log b is F times a common mean-curvature term, so that mixed contribution cancels; the ordinary product rule then gives the same common shift on the scalar. The corresponding finite-stencil equality is NOT assumed; it has a measurable mesh residual. The onsite diagonal mass drops out of the finite scalar-component bracket exactly for all fields, including on the curved patch; changing m from .5 to 4 is tested. Thus even a successful tested lapse bracket cannot select that mass, and in this externally driven model it certainly cannot certify gravitational sourcing.

Test three embeddings (flat, stretched flat, and curved) with nonzero momentum and smooth supported phi. Results relative to independently predicted geometric scalar action, in weighted interior RMS:

| Embedding | L=8 error | L=16 error | L=32 error | Metric-blind L=32 |
|---|---:|---:|---:|---:|
| Flat | .7432 | .3326 | .0990 | .0990 |
| Stretched | .8352 | .3342 | .0979 | .8218 |
| Curved | .7875 | .3414 | .1022 | .6346 |

Numbers are finite loops at step .001. At L=32 the finite loop versus the independently assembled exact semidiscrete bracket differs in relative RMS by 9.61e-5 (flat), 2.37e-4 (stretched), and 1.44e-4 (curved). Thus reducing the timestep does not close the finite-mesh algebra error: both refinements must be monitored. The benchmark reports the scalar field component only; it does not assert constraint closure for the momentum density, all states/modes, mixed brackets, or backreaction. The observed refinement of this smooth test is numerical, not a uniform convergence theorem.

Replay: cd joint; OPENBLAS_NUM_THREADS=1 python replay.py.
