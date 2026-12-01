# Continuum-matched cubic matter vertices on the protected FCC cone

The [hard scalar exchange](2026-12-01_fcc_hard_scalar_exchange.md) established that the previous FCC cubic obeys its Ward identity while leaving a finite-spacing collinear graviton residue and a rotation-dependent hard exchange. Here a momentum-dependent change of fields makes the scalar, Maxwell, and Fierz–Pauli quadratic forms simultaneously equal to their continuum forms inside the protected band. Pulling back the ordinary continuum matter vertices removes those two scalar defects. It also gives a photon–gravity cubic satisfying both linear electromagnetic and cubic gravitational Ward identities. A smooth patch connects to the previous scalar coupling outside the match region.

This is a supplied interaction construction on the existing free operators. It imports the continuum vertices and is not a derivation of Einstein–Maxwell theory from the substrate. The identity relevant here is a direct classical and tree-level change of variables on a momentum chart. No quantum equivalence theorem for the full nonlocal action is assumed. [Criado et al., *On-Shell Covariance of Quantum Field Theory Amplitudes*](https://doi.org/10.1103/PhysRevLett.130.041603)

## A congruence preserving the displacement direction

Use \(p=(\theta,p_s)\), the primitive continuous covector on the protected chart, and \(k_i=2\sin(p_i/2)\). Let \(d=\operatorname{diag}(\sin(p_i/2)/(p_i/2))\), so \(k=dp\). The smooth free operators of the [previous construction](2026-12-01_fcc_smooth_exact_cone.md) satisfy, throughout the unfolded bond band,

$$
K(p)=k^T\gamma^{-1}(p)k=F(p)\,p^Tg^{-1}p,
$$

where \(F\) is the product of the two sinc functions with arguments \((\sqrt{u\,q(p_s)}\pm\theta)/2\). The quotient is analytic across the cone, since the product follows directly from the difference of cosines. It is positive on the supplied chart.

Set \(B=d\gamma^{-1}d/F\), \(\Delta=B-g^{-1}\). This is real symmetric with \(p^T\Delta p=0\). The affine interpolation \(B_t=g^{-1}+t\Delta\) stays invertible, since both endpoint metrics are block diagonal with negative time and positive spatial blocks. Put \(a(p)=\Delta(p)p\), and define the skew matrix

$$
S_{ij}(p)=\int_0^1 t\big[\partial_j a_i(tp)-\partial_i a_j(tp)\big]\,dt .
$$

Differentiating \(p\cdot a=0\) gives \(S(p)p=a(p)\). Solve

$$
\dot L_t=\tfrac12 B_t^{-1}(S-\Delta)L_t,\qquad L_0=I.
$$

The coefficient kills \(p\), so \(L_t p=p\). Direct differentiation also gives \(L_t^TB_tL_t=g^{-1}\). Thus \(T=dL_1\) obeys both \(Tp=k\) and \(T^T\gamma^{-1}T=F g^{-1}\). The construction is analytic on the chart and regular at the origin. The numerical producer integrates the matrix ODE and verifies both identities. It works with the original 15-edge gauge map, retaining the five algebraic shape variables.

For the continuum scalar \(\Phi\), photon \(A\), and graviton \(H\), the corresponding lattice fields are

$$
\phi=F^{-1/2}\Phi,\qquad A^c=F^{-1}T A,\qquad h^c=F^{-3/2}T H T^T .
$$

The superscript \(c\) denotes the centered variables. The Maxwell curvature map uses \(\wedge^2T\) because \(Tp=k\). The Fierz–Pauli form contains three inverse metrics per contraction after transporting both tensors and derivatives. The displayed powers of \(F\) therefore give exact canonical continuum quadratic forms for all three fields. The gauge transformations intertwine for the same reason.

## Scalar exchange and the physical three-point residue

Transport the ordinary \(H_{\mu\nu}T^{\mu\nu}(\Phi)/2\) vertex to the edge fields, using the continuum stress numerator and the inverse field maps. The resulting off-shell gravitational Ward identity is the continuum scalar Noether identity transformed by the scalar factors and the displacement map. It does not require using the earlier finite-wavelength scalar transformation inside the chart.

To define a periodic cubic vertex, use a smooth symmetric multiplier given by one cutoff for each of the three Fourier legs. It equals one when every spatial bond argument has magnitude at most \(0.84\) and each temporal phase has magnitude at most \(0.28\). It vanishes before the edge of the analytic chart. Average the transported vertex and the previous cubic vertex with complementary weights, and use the same weights on their linear-in-scalar gravitational transformations. At cubic order the Ward identity is linear in these objects, so the blend satisfies it. This cutoff preserves spatial and temporal smoothness. Unlike the previous cubic, the patched interaction need not have finite temporal support. The **free** update is still nearest-neighbor in time.

The original collinear source was \(5.26\times10^{-4}\) in the largest test. The transported physical tensor projection is now below \(1.2\times10^{-15}\). The exact reason is that on the chart the transport maps the physical tensor screen into the continuum screen, which is orthogonal to the common collinear momentum. For the original cyclic collision, the canonically normalized tree exchange is \(-0.239850555091\ldots\), the Einstein value in the same overall convention. A nearby collision and its rotated copy give equal amplitudes within \(2\times10^{-13}\). The nonzero rotation derivative that obstructed the earlier external soft test is absent for scalar exchange when all external and internal momenta are in the unit-weight patch. No global hard-scattering Ward theorem follows from this bandwise construction.

## Simultaneous electromagnetic and gravitational cubic identities

For photons, take the pullback of the continuum Maxwell stress term with the same three-leg cutoff, and set the cubic coupling to zero outside its support. In the chart a primitive electromagnetic pure gauge photon becomes a continuum pure gauge photon by \(Tp=k\); hence its curvature and cubic source vanish. The gravitational contraction of the continuum Maxwell stress equals the sum of the two free Maxwell equations contracted with the partner's curvature. The same identity holds after applying the gravity displacement map and the cutoff. The replay checks both on-shell and off-shell contractions, with residuals below \(2\times10^{-16}\) in its samples. The choice to use only this supported photon coupling supplies an ultraviolet boundary condition for the model. It does not identify a naturally selected photon interaction throughout the zone.

The congruence allows a similar chart pullback of the continuum graviton self-interaction. Establishing nonlinear closure for the periodic patched interaction requires checking momentum sums that leave the chart, higher Ward identities, and the corresponding constraints and transfer measure.

The [replay](toe_20261201_fcc_continuum_vertex_pullback.py) regenerates the [certificate](../data/toe_20261201_fcc_continuum_vertex_pullback.json).
