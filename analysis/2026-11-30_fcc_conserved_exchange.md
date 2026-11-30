# Conserved-source exchange and the matter Ward test on the FCC Regge slab

The [curvature-kinetic FCC calculation](2026-11-30_fcc_regge_curvature_kinetic.md) stabilizes two vacuum branches using the spatial body-diagonal compatibility constraint and a gauge-invariant kinetic correction. Here the repaired slab gives the Einstein conserved-source exchange at long wavelength. Both finite-momentum poles have positive source residue on a tested generic direction. The simplest intrinsic lattice scalar fails to supply an exactly conserved source at finite wavelength, even when its two constituent scalar waves satisfy their lattice equations.

Throughout the replay the squared time step is $u=1/64$, the dimensionless correction is $a=1/20$, and the action uses the same overall Hessian normalization as the FCC vacuum calculation. In comparing with continuum sources, primitive-cell volume is divided out. Existing results on simplicial gravity establish the relation of edge variations to metric and vertex displacements and provide a weak-field comparison for the propagator. This calculation includes the FCC compatibility constraint, the curvature kinetic term, and an explicit source map. [Hamber and Williams, *Gauge Invariance in Simplicial Gravity*](https://arxiv.org/abs/hep-th/9607153) · [Dittrich, Freidel and Speziale, *Linearized dynamics from the 4-simplex Regge action*](https://doi.org/10.1103/PhysRevD.76.104020)

## Exact long-wavelength quadratic form

For reciprocal covector $p$, the map from a continuum polarization $h$ to squared-edge perturbations uses the line average along each edge $e$:

$$
(M(p)h)_e=(e^\mu e^\nu h_{\mu\nu})\int_0^1 e^{i\lambda p\cdot e}\,d\lambda.
$$

This map carries a continuum pure gauge tensor to the exact discrete vertex-displacement symbol by endpoint differencing. At zero momentum its image is the full ten-dimensional kernel of the translation-invariant Hessian. After imposing the single compatibility constraint, four independent shape variables remain in addition to the ten metric variables. Their zero-momentum quadratic block has full rank. The compatibility projection changes $M(p)$ only at second order, and its second-order adjustment makes no contribution to the metric action at that order because the homogeneous metric variables are killed by $H(0)$.

For the Hessian expansion in $ip$, the first-order mixed metric/shape coefficient vanishes on the constrained shape basis. Thus eliminating the shape variables leaves the order-$p^2$ metric symbol unchanged. Exact rational matrix tests check the four pure squares and six mixed coefficients by using the four coordinate covectors and their six pairwise sums. In the real momentum variable, the constrained metric quadratic form at this order equals

$$
-\left[p^2(h_{\mu\nu}h^{\mu\nu}-h^2)
      -2(p^\mu h_{\mu\nu})(p_\rho h^{\rho\nu})
      +2h\,p^\mu p^\nu h_{\mu\nu}\right].
$$

Indices are raised with the background metric and the unindexed $h$ denotes its trace. The added curvature kinetic symbol vanishes at this order on the metric sector. Its order-zero shape block is also zero, so it introduces no order-one metric/shape mixing. This identifies the full quadratic-order Fierz–Pauli form for generic covectors in the chosen normalization.

## Local conserved source and pole residues

In each 4-simplex, reconstruct a constant tensor $h_\sigma$ by solving its ten edge quadratics. Couple it to a continuum stress field $T$ using $\sum_\sigma\int_\sigma T^{\mu\nu}(h_\sigma)_{\mu\nu}$. This gives a local edge source whose support extends through only the adjacent simplices. The metric variation produced by a vertex displacement is the symmetrized derivative of the continuous piecewise-affine displacement inside each simplex. Thus integration by parts cancels every interior face term in pairs. If $\partial_\mu T^{\mu\nu}=0$ and external boundary terms vanish, the exact discrete source annihilates every displacement direction independently of wavelength. The replay uses simplex Fourier moments and checks this identity against the actual edge symbol.

For conserved sources $T,S$, the leading inverse exchange in the positive residue convention is

$$
\frac{T_{\mu\nu}S^{\mu\nu}-\frac12\operatorname{tr}(T)\operatorname{tr}(S)}{p^2}.
$$

On a null covector along direction 3, conservation reduces the numerator exactly to

$$
\tfrac12(T^{11}-T^{22})(S^{11}-S^{22})+2T^{12}S^{12}.
$$

Its rank is two on the six-dimensional conserved null-source space. For three finite off-shell momentum directions, the replay compares the six-by-six matrix of actual lattice exchanges to the continuum tensor formula, with separate static density and transverse pressure probes. The error decreases quadratically as the momentum scale is halved. It also finds both positive-frequency poles of the repaired slab for one generic spatial direction at three scales and computes each source residue using the derivative of the reduced kernel. At spatial momentum magnitude $0.09$, the two frequency-to-momentum ratios are $1.001745$ and $0.998842$. The two positive residue matrices converge in sum to the continuum rank-two form as momentum decreases. This calculation fixes the overall coupling for the supplied source prescription. Linear conservation permits species-dependent coupling strengths.

## A dynamical scalar exposes the remaining coupling problem

An intrinsically discretized massless scalar gives a separate test. Put the scalar on vertices, extend it affinely within each simplex, and use the integral of $\frac12g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi$. At fixed scalar vertex values its variation under a metric change supplies a piecewise-constant, simplex stress from the two field gradients. Choose two Fourier waves whose frequencies solve the actual discrete scalar equation. Their bilinear stress carries their summed covector. The exact scalar kinetic coefficients used to find their frequencies come from the same simplex gradients and metric as the source.

For the supplied pair of spatial directions, at momentum scale $0.4$ the scalar dispersion residual is below $2\times10^{-16}$, while the normalized lattice Ward residual is $5.59\times10^{-5}$. At scale $0.05$ it is $9.08\times10^{-7}$. The residual decreases quadratically but is resolved above roundoff at every tested scale. Across faces the simplex stress jumps, so the local continuum integration-by-parts proof no longer applies. This test concerns this kinetic action and its bare metric variation as the source. It motivates checking whether an improved local metric-dependent scalar action or additional transformations can enforce the on-shell Ward identity.

The result verifies the leading Einstein exchange and supplies a finite-wavelength obstruction for a natural matter discretization. A derivation of the source normalization, nonlinear matter and gravity Ward identities, and a common action for the observed matter sectors remain open.

Run the [Python replay](toe_20261130_fcc_conserved_exchange.py) to regenerate the [certificate](../data/toe_20261130_fcc_conserved_exchange.json).
