# Sourced 4D Regge stationarity with calculable gauge lifting

The previous two-star calculations used nonzero curvature off shell. Here the actual five inner squared lengths and four scalar values at the new vertex satisfy the coupled variational equations, with no imposed curvature target. A massless four-scalar comparator is chosen because its stress respects the full S5 symmetry of the regular boundary. It uses the same simplex Gram geometry as gravity, rather than an independent force ansatz.

For the regular unit-edge 4-simplex and 5–1 refinement, put s_i=|x−v_i|²+c as before. The four real scalar boundary values at vertex i form the vector v_i∈R⁴, the centered actual boundary coordinate. Each child's P1 scalar gradient energy is

 M_T=(Vol_T/2) tr[(F−φ)^T G_T^-1(F−φ)],

where F is the 4×4 matrix of its boundary values, φ the common interior nodal value, with row broadcasting, and G_T its actual edge Gram. Minimize over φ, a strictly quadratic Dirichlet problem; this exactly eliminates the scalar interior degrees for each geometry. The total effective action is S_tot=σ S_Regge+k M with k>0 and σ=±1. σ=−1 is the conventional sign for Euclidean Einstein gravity with a positive matter action in our deficit convention; σ=+1 is the earlier positive transverse regulator/control. All coefficients and boundary conditions here are supplied, not inferred from W33 or quantum record dynamics. See [scalar coupling to simplicial spacetime](https://arxiv.org/abs/1002.5001).

At flat c=0, the unique scalar minimizer is φ=x: the scalar field is affine in Cartesian geometry and its gradients form the identity per simplex. M=2V0 is exactly independent of subdivision position. Thus even with nonzero matter, the would-be displacement directions remain unforced on the exactly flat submanifold. The transverse derivative is not zero. Each Gram changes by 11ᵀ under dc; by differentiating inverse and volume, ∂_c M_T=Vol_T |∇N_center|²/2 at c=0. In a child omitting vertex i, N_center=λ_i(y)/λ_i(x), so |∇N_center|²=(8/5)/λ_i² and Vol_T=λ_i V0. Hence

 M_c(x,0)=(4/5)V0 Σ_i 1/λ_i,   M_c(0,0)=20V0=5√5/24.

With Hcc(0,0)=125√5, at x=0 the unique small-k stationary solution exists by IFT and has

 c(k)=−σ k/600+O(k²).

It is a stationary point of *all* original inner edges, not only a one-dimensional ansatz: S5 invariance with simultaneously rotated four scalar fields forces each of the five metric derivatives at centered geometry equal, so vanishing sum implies each vanishes. The interior scalar value is exactly zero by the same symmetry, or by its explicit solution. A nonzero curvature solution is thereby obtained variationally, not by specifying a target curvature or adding a linear source directly to c.

## Exact leading Ward defect after eliminating the sourced radial response
For any interior x near 0, eliminate c by its nondegenerate stationary equation. Taylor expansion of the actual action gives

 S_eff(x)=σ S0+k·2V0−σ k² M_c(x,0)²/(2 Hcc(x,0))+O(k³).

Write λ_i=1/5+δ_i, Σδ_i=0, Σδ_i²=2|x|². The reciprocal sum expansion yields M_c(x,0)=M_c(0,0)(1+10|x|²+O(|x|³)). The previous exact regular Hessian gives Hcc(x,0)=Hcc(0,0)(1+(45/2)|x|²+O(|x|³)). Thus

 ∂²_x S_eff(0)=σ k² [5 M_c(0,0)²/(2 Hcc(0,0))] I₄+O(k³),
 coefficient = 0.001941031230468568.

This is an exact leading breaking of the four displacement nulls, with no O(k) term. At centered sourced geometry, cross Hessian between x (the standard 4D S5 representation) and c (trivial representation) vanishes, so this is also the small eigenvalue block of the full matter-eliminated metric Hessian in x,c coordinates. The scalar block itself is invertible for k>0; eliminating it preserves the stationarity and correctly tests the metric Hessian after scalar relaxation. A true gauge symmetry with four displacement generators at this stationary point would require four exact nulls of the reduced Hessian. They are instead lifted quadratically in coupling; the curvature is of order k. This is quantitative perturbative symmetry breaking, not an emergent exact first-class gauge algebra. A stationary point with σ=−1 has negative metric radial Hessian (and four weak negative shape eigenvalues), so this is not a stable positive Euclidean minimum, much less a Lorentzian graviton.

## Verified action and boundary momenta
At fixed scalar boundary values, a common scale of all squared geometric edge lengths multiplies both S_Regge and M by that scale: areas scale as b, volumes as b², stiffness inverse as 1/b. Euler homogeneity and exact interior stationarity imply Σ b_ij p_(b,ij)=S_tot. At regular b_ij=1 symmetry forces all ten momenta equal to S_tot/10. Independent Schläfli boundary momentum and complex-step matter derivatives verify this equality to <1e−12, not merely the reduced normalized action. At k=1, σ=−1, action −7.848902712637973, each squared-edge boundary momentum −.7848902712637975, c=.0017287575519127892, maximum deficit .07246705634608475. The σ=+1 control gives c=−.00160377588602985, deficit magnitude .07165823594031018. In both cases all inner equations solved numerically to <1e−10. At k=.01, scaled x Hessian eigenvalue λ/k²=+.0019448974 (σ=+1), −.0019371864 (σ=−1), matching analytic limit. No cosmological term, no global spacetime constraints, boundary field labels fixed. The symmetry of the supplied four fields is a controlled source, not predicted particle content; no adjustment of geometry-only target was made. The exact second-order breaking agrees qualitatively with the general curved Regge obstruction in [Bahr–Dittrich](https://arxiv.org/abs/0905.1670), while this calculation identifies its coefficient in this explicit sourced star.

Run OPENBLAS_NUM_THREADS=1 python gravity.py. Actual Gram inverses, area/angle derivatives, solved scalar field/metric equations, perturbative formula controls, and canonical boundary response. Numerical integration of S−S0 uses its exact Schläfli gradient; estimates are not interval certified.
