# Genuine fixed-coupling collective lower bound in pure compact Villain, with an exponential crossover length

This extends the preceding Poisson/closed-surface program without treating orientations as independent or introducing redundant plaquette coefficients. It is an actual volume-uniform lower bound on every nonzero Fourier mode at fixed beta in the pure compact Villain twist-response kernel. It does not give a positive constant as momentum tends to zero, nor does it identify the exchange Hamiltonian's real-time photon.

## Conditional covariance lemma from primary literature

Use the exact dual integer surface law n in Gamma=ker d1* intersect Z^plaquettes, weight exp(-||n||²/(2 beta)); K=Cov(n). Regev and Stephens-Davidowitz, [An Inequality for Gaussians on Lattices](https://arxiv.org/abs/1502.04796), Corollary 3.2, prove that the centered discrete Gaussian on any lattice has covariance no greater (as a quadratic form) than the Gaussian on any affine coset of that lattice. The basic argument differentiates their theta-function inequality twice. The result applies under rescaling to any beta and to lower-rank lattices in their real linear spans; an orthogonal affine offset is constant for covariance purposes. This is the new rigorous bridge from open microblocks to the full interacting compact measure.

Tile the global four-torus by disjoint open node blocks [0,R]^4 with translations of step R+1. Leave all inter-block plaquettes and links in the complement. Given n outside the blocks, each block's remaining constraints d1* n=0 are affine integer constraints with homogeneous lattice exactly the closed integer surfaces supported in the block. No block shares a touched link with another, so the conditional branch factors exactly. The above covariance inequality and the law of total covariance give

    K >= direct sum of centered open-block covariance matrices,

each embedded in the full plaquette space. This inequality does not assume the global defect currents or their orientations are independent. For L a multiple of R+1 all tiles fit exactly; otherwise use floor(L/(R+1)) tiles along each axis, giving the coverage factor [floor(L/(R+1))(R+1)/L]^4 in the bound below.

## Nonperturbative near-Gaussian open block

Inside an open contractible block the previous Poisson theorem applies unchanged:

    K_B= beta P_B - 4 pi² beta² Cov(q_B),
    q_B in P_B Z^faces,
    probability proportional exp(-2 pi² beta ||q_B||²).

Here P_B projects onto ker d1* inside that block and the lattice Gaussian is subGaussian with parameter sigma²=1/(4 pi² beta) per unit direction, by shifted theta domination. Every cube magnetic defect d2 q_B is integer and has tail Pr(nonzero)<=2 exp(-pi² beta/3), because its elementary boundary norm is sqrt(6). There are 4 R³(R+1) cubes, so the chance of any cube defect is at most

    D_R=8(R+1)^4 exp(-pi² beta/3)

(clamp at one if necessary). Unlike the periodic case, a defect-free q_B is zero: the open box has vanishing second real cohomology and q_B is also co-closed. For any unit direction in span P_B the fourth moment is <=16 sigma^4 by integration of the Gaussian tail. Cauchy-Schwarz gives E X²<=4 sigma² sqrt(D_R). Substitution gives the block matrix inequality

    K_B >= beta kappa_R P_B,
    kappa_R=max(0,1-4 sqrt(min(1,D_R))).

All statements are finite-volume and nonperturbative in the block. Gauge harmonics or monopoles are not silently dropped in the full torus; the open-block topology is used specifically for this conditional lower comparison.

## Explicit lower projection for every coexact momentum

Write lambda(k)=4 sum sin²(k_i/2), and let f(x)=exp(i k·x)u/sqrt(V) be a normalized nonzero Fourier vector with d1(k)*u=0 and ||u||=1. On the full lattice d2(k)*d2(k)u=lambda u. Define t=d2(k)u/sqrt(lambda), normalized on cubes. In each translated open block use a smooth integer-grid real window w(x)=product_i sin(pi x_i/(R−1)) for coordinates 1<=x_i<=R−2, zero elsewhere. Its derivative norm in every coordinate satisfies exactly

    ||delta_i w||²=delta_w ||w||²,
    delta_w=4 sin²(pi/(2(R−1))).

The block test v=d2* g with g(x)=w(x) exp(i k·x)t belongs to span P_B since boundary of boundary is zero. Its overlap with the restricted f is sqrt(lambda) sum(w)/sqrt(V). For its norm, split the adjoint derivative into w times the momentum derivative of the plane wave and the product-rule error. The former has norm sqrt(lambda)||w||. Each output plaquette sums at most two shifted-window errors; Cauchy-Schwarz costs factor two, and each triple has three such contributions, so squared error <=6 delta_w ||w||². Minkowski yields

    ||v|| <= [sqrt(lambda)+sqrt(6 delta_w)] ||w||.

Cauchy-Schwarz on P_B f and v, then sum over tiles, proves the explicit bound

    <f,K f>/beta >= coverage * kappa_R * A_R * lambda/(sqrt(lambda)+sqrt(6 delta_w))²,
    A_R=(sum w)^2/[(R+1)^4 ||w||²].

This holds for every coexact polarization (not just most of the band); PSD quadratic forms also apply to complex momentum states. In one dimension sum of the sine window is cot(pi/[2(R−1)]) and its squared norm is (R−1)/2, so A_R is given exactly by the fourth power of their 1D ratio divided by R+1. A_R tends to (8/pi²)^4, approximately .43168, as R grows. There is no normalization depending on V other than the small tile coverage factor.

At fixed beta choose R+1<=exp(pi² beta/12)/512^(1/4), ensuring kappa_R>=1/2. This is an exponentially large controllable real-space crossover scale. As lambda decreases below 1/R² the proven lower bound is quadratic, with coefficient kappa_R A_R/(6 delta_w), growing as R². But for momenta larger than order 1/R, the lower bound is an order-one fraction of beta. In particular taking beta larger than (12/pi²) log(1/|k|) by a suitable constant gives a positive simultaneous lower even if the full lattice is arbitrarily larger than the scale 1/|k|. This localizes the mesoscopic estimate; it no longer requires the coupling to grow with the *entire* universe size.

Examples at the chosen maximum R (full coverage, normalized K/beta):
- beta=8: R=150, derivative coefficient 77.13657, guaranteed >=.065325 at sqrt(lambda)=10/R.
- beta=12: R=4063, coefficient 60033.2, guaranteed >=.068795 at sqrt(lambda)=10/R.
- beta=16: R=109084, coefficient 4.3368e7, guaranteed >=.068927 at sqrt(lambda)=10/R.

These are analytical bounds, not simulations at those enormous volumes. At every finite beta the lower bound is still zero in the strict k→0 limit; it cannot establish the desired pointwise infrared constant. Any conclusion about a normalized acoustic real-time pole needs that further limit and operator/transfer matching to the native exchange dynamics. One possible next step is a scale-renormalized conditional stiffness theorem that permits the *effective* beta of successive larger blocks to remain above the necessary block threshold. Such a theorem is not supplied by the affine covariance inequality alone.

## Verified controls and literature

photon.py constructs open cubical incidence matrices exactly, checks d2 d1=0 and d1* v=0, evaluates the product-rule norm bound, and uses sparse least squares to compute actual P_B plane-wave projections on R=3,4,5; four momenta with three coexact polarizations each, all 36 checks passed. It evaluates analytic collective radii and bounds at six beta values; photon.json contains actual restricted projector strengths, constructive overlaps and their conservative bound. Scoped live repo searches for Regev+Stephens, Villain+block+Gaussian and affine+coset+covariance found no matching commits. Primary context: the combinatorial/analytic discrete Gaussian inequality above, [Guth's nonconfinement theorem](https://doi.org/10.1103/PhysRevD.21.2291), and [Garban–Sepulveda's defect-sensitive spin-wave estimate](https://arxiv.org/abs/2107.04021). Those phase results are distinct from the explicit response matrix lower derived here. Driver's theorem is restricted to current-sector test forms and does not supply the missing transverse kernel. The present theorem is pure Villain, not Wilson or the matter-dressed/native model.
