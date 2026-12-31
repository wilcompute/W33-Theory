# Oriented monopole dipoles: cancellation of the second virial term and an extensive gauge-multiplicity obstruction

Keep the previous compact Villain Poisson representation q in P Z^plaquettes, P the orthogonal projector onto closed integer surfaces' real span, with weight exp(-g ||q||²/2), g=4 pi² beta. The response K is beta P minus 4 pi² beta² Cov(q). A single elementary dual magnetic-current loop is q=P e_p, since d2 q=d2 e_p contains four oriented dual edges. Its interaction with another such loop is g times the signed projection kernel J_pq=P_pq. A sign-blind estimate discards the essential orientation information.

## Marginal absolute interaction; exact signed square-summability

On four-dimensional periodic tori with V=L^4, translation/cubic symmetry gives h=P_pp=(1+1/V)/2. Projection gives exact row identity

    sum_(q!=p) J_pq² = h-h² <= 1/4,
    ||J_off|| = ||P-h I|| <= 1.

The absolute first-power row sum does not have a volume-uniform limit. Indeed in infinite volume the Fourier multiplier P(k)=I-D(k)D(k)^*/lambda(k) (D is the antisymmetric one-form forward derivative) is directionally discontinuous as momentum goes to zero. An absolutely summable real-space matrix row would have a continuous Fourier transform; for the fixed plaq orientation e.g. 12 the (12,12) symbol alone tends to different values as k approaches along a parallel or orthogonal direction. Thus the corresponding infinite kernel is not absolutely summable. Pointwise finite-volume kernels converge to it by Riemann sums (bounded multiplier is continuous off one point), so the finite-volume absolute row norms are unbounded by Fatou. Continuum derivative asymptotics of the four-dimensional Green function give a signed dipolar tail of order r^-4; finite-volume numerical values are consistent with a logarithm, without using that asymptotic as a proven error bound. L=4,6,8,12,16,24 give absolute row sums 5.522,7.054,8.118,9.578,10.605,12.047, while squared off-diagonal row norms stay near .25. A naive absolute Dobrushin sum on all possible elementary loop placements misses the directional cancellation.

## Exact cancellation in a supplied dilute oriented dipole gas

Introduce an independently tunable activity z and spin variables s_p=-1,0,1, with law z^(#occupied) exp[-g sum_(p<q) J_pq s_p s_q]. Define its projected field Q=P s. This explicitly supplied model is an elementary-loop comparator, not an identity with the full compact quotient law. In this finite-volume law global sign reversal makes the mean vanish. Direct enumeration of the one- and two-occupied labels yields

    Cov(s) = 2 z I + z² B + O_V(z³),
    B_pp = -4 + 4 sum_(q!=p)(cosh(g J_pq)-1),
    B_pq = -4 sinh(g J_pq), p!=q,
    Cov(Q) = 2 z P + z² P B P + O_V(z³).

The denominator Z contributes the -4 term and cancels every noninteracting two-loop disconnected term. The long-distance offdiagonal sign sum has a linear contribution -4g J_off with uniformly bounded operator norm, and remainder -4(sinh(g J_off)-g J_off) applied entrywise. For |x|<=a<=1/2, the ratios (cosh(g x)-1)/x² and |sinh(g x)-g x|/x² are bounded by their endpoint values. The exact row-square identity therefore proves

    ||P B P|| <= 4 + 4g ||J_off|| 
      + 4(h-h²)[cosh(g a)-1+sinh(g a)-g a]/a².

Taking a=1/2 gives a finite bound at every fixed beta independent of volume. This is a controlled signed second-Taylor-coefficient result, avoiding the infrared absolute-norm divergence. It does NOT control the O_V(z³) remainder uniformly. At beta=4, L=24, maximum computed offdiagonal magnitude is .1077813 (not a certified all-volume sharp bound). For the numerical physical-scale activity z=e^(-g h/2), the computed norm of the second term relative to the first is 2.8251e-9. This quantitative smallness is suggestive, not an all-orders theorem.

## Why substituting the physical activity into the gas is not yet a proof

At the physical z=e^(-g h/2), the comparator weight becomes exactly exp(-g ||P s||²/2). But the coefficient representation s is redundant: P annihilates d1 a. For any elementary oriented link e, d1 e has six nonzero plaquettes, each ±1, and P d1 e=0. Its weight is exactly one at every beta, not a dilute suppression. Choose disjoint link stars along coordinate zero on a lattice subgrid of separation three (L a multiple of three >=6). They have disjoint plaquette supports so the three choices 0,+,- for each are legal coefficient vectors, all yielding the SAME q=0. There are at least 3^((L/3)^4) such representations. The true discrete Gaussian on the projected lattice counts q only once. An unquotiented elementary-loop gas at its physical activity has extensive gauge multiplicity; small z is not sufficient to justify a dilute expansion there.

At order zero, one, or two with at most one occupancy per distinct plaquette, the q images are distinct: the difference between two such s vectors has support <=4, whereas any nonzero vector in ker P is closed d2 s=0 and needs at least five faces. To see this, one nonzero plaquette belongs to four distinct incident cubes. Each needs another nonzero face for closure, and no second face belongs to two of those four cubes, for L>=4. These low-order distinctness observations still do not enumerate every connected monopole excitation (extended/composite/wrapping loops remain). A genuine fixed-coupling proof requires quotienting the redundant surfaces and controlling joint oriented-loop cumulants, retaining signed dipole cancellations to all orders.

## Verification and primary context

photon.py checks the Fourier projection kernel, exact row squares, second coefficient operator-norm bound, and the low-activity covariance formula by explicit three-spin sum. It evaluates the periodic grids listed above with beta=1,4,8. It also constructs 16 independent pure-gauge stars at L=6 and verifies their Fourier images vanish and their supports are disjoint. All controls passed. Fourier finite-volume Fourier spectra in photon.json are numerical evaluations; the row-square and coefficient bound are exact algebraic results. Scoped repository commit searches for oriented+monopole+loops, dipole+virial and gauge+multiplicity+Villain yielded no matches, not exhaustive literature/repository novelty proof.

See the primary duality/dilute-gas work [Banks, Myerson and Kogut](https://doi.org/10.1016/0550-3213(77)90129-8), [Ukawa, Windey and Guth](https://doi.org/10.1103/PhysRevD.21.1013), [Guth's Villain nonconfinement theorem](https://doi.org/10.1103/PhysRevD.21.2291) and [Garban–Sepulveda's defect-sensitive spin-wave bounds](https://arxiv.org/abs/2107.04021). This is a signed orientation cancellation and explicit redundancy obstruction for a particular comparator, not a pointwise fixed-beta acoustic pole proof in the compact native exchange system. Previous band-density and derivative lower results remain as controls.
