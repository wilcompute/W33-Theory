# Aligned walls in the graph spinor model

December 20, 2026. Follows [the vacuum and wall bound](VACUUM_AND_WALK.md) at 0438c498f and [the graph reconstruction](GRAPH_RECONSTRUCTION.md). All energies use that dimensionless scalar functional. These are conditional mathematical results. The choice of kinetic energy, potential, gauge dynamics and probe couplings is physical input. The graph supplies the tensors.

## An invariant wall observable

Let l and r be unit rank-one vacua of opposite chirality. Write t=tanh x, a=(1−t)/2, b=(1+t)/2 and z=a l+b r. In the two chiral 2 by 4 arrays the common SU(4) acts in conjugate representations. Use the conjugate identification when comparing their four-component lines. Let s be the squared absolute inner product of the unit lines. It lies between zero and one.

The graph already supplies the complex four-vector h_j=zᵀ C_j z. Only cross terms survive. In chiral bases the four off-diagonal Clifford blocks use a Hilbert–Schmidt orthogonal basis of 2 by 2 spin matrices of squared norm two, tensored with the color pairing. Parseval applied to the 2 by 2 contraction of the two arrays gives

    ||h||² = 8 ||Z_L Z_Rᵀ||²_F ≤ 8 ||Z_L||²_F ||Z_R||²_F.

For the rank-one path this becomes 8 a² b² s. Consequently

    h(x) = h(0) sech² x,       ||h(0)||² = s/2.

This is exactly the translation eigenfunction's spatial shape. The composite vector and the displacement have different internal meaning. The earlier graph walk measures this same quadratic through Hᵀ(Sz)²=4h with entrywise squaring.

### Which walls retain color?

[wall_color.py](wall_color.py) uses the 21 graph-derived infinitesimal matrices. It solves their stabilizer and derived algebra by integer elimination on every oriented sparse pair. It also tests generic continuous rotations. Both chiralities are preserved by the action, so fixing a nonzero mixture is equivalent to fixing each summand.

| s | Sparse pairs | Dimension | Derived dimension | Lie algebra |
|---|---:|---:|---:|---|
| 1 | 48 | 9 | 8 | su(3) + u(1) |
| 0 | 336 | 5 | 3 | su(2) + u(1)² |
| 1/2 | 192 | 4 | 3 | su(2) + u(1) |

The common SU(4) must preserve two lines. Coincident lines leave U(3), orthogonal lines leave S(U(1)×U(1)×U(2)), and distinct nonorthogonal lines require the same phase on their span. The two spin SU(2) factors cancel the line phases. This explains the counts of generators, including dimension four throughout 0<s<1. The 48 are discrete representatives in a chosen sparse frame. No probability measure on the full orbit is implied.

For an aligned representative the central generator normalized to unit maximum absolute charge on H gives (−1,0,0,1) there. On S it gives ±1 once each, ±2/3 and ±1/3 three times each and two zeros. The computed h is neutral and complex null. These are one-family charge multiplicities. They alone do not identify the gauge dynamics or matter content. An unbroken generator throughout an infinite extra direction has a constant, non-normalizable gauge profile for ordinary uniform kinetic energy.

Grouping equal rows of the overlap matrix leaves twelve lines. Their half-overlap graph is two disjoint octahedra. Each component has six vertices, four neighbors per vertex and a unique opposite. Its transition probabilities match three mutually unbiased qubit bases. This does not establish a gate model.

### An interaction that selects alignment

Add κ times (||Z_L||² ||Z_R||² − ||h||²/8), with κ positive. This is an extra invariant quartic. It vanishes in either vacuum and is nonnegative on all fields. The previous global lower bound 4/3 therefore survives. Aligned paths attain it exactly. The old straight path at fixed s has extra energy κ(1−s)/12 since the integral of a²b² is 1/12. This does not imply a strict gap between infima for fixed asymptotic orientations on the infinite line. Slow rotation far out along a connected vacuum orbit can cost arbitrarily little.

## Fluctuations in all 32 real directions

[wall_modes.py](wall_modes.py) differentiates half the real gradient by cubic-exact centered extrapolation. A constant basis diagonalizes the unmodified potential Hessian divided by two. The operator in each row is −d²/dx² plus the entry below.

| Sector | Real copies | Potential | Localized eigenvalues |
|---|---:|---|---|
| Radial sum | 1 | 4 | none |
| Radial difference | 1 | 6t²−2 | 0, 3 |
| Orbit tangents | 9 per sign | 2t²±2t | none |
| Rank-one normal directions | 6 per sign | 2+4t²±2t | 3.151455762… |

The tangent channels factor through the positive zero solutions a or b, which approach a constant at one end. Hence no negative energy or square-integrable zero. The normal multiplicity comes from a complex 1 by 3 complementary block in each rank-one matrix. It transforms as a triplet or conjugate under the aligned SU(3). These are scalar fluctuations. The massive bound states lie inside the continuum of other channels, so survival of such states under channel mixing needs a separate check.

[alignment_modes.py](alignment_modes.py) checks the complete gradient and both six-dimensional normal subspaces after adding κ. For sign ε=±1 the normal potential gains κ(1−εt)²/4. Thus it is Rosen–Morse II with

    A=(√(17+κ)−1)/2,   B=ε(1−κ/4),    c=6+κ/2,
    U=c−A(A+1) sech² x + 2B tanh x.
    E_j=c−(A−j)²−B²/(A−j)²,   A−j>√|B|,   j=0,1,...

Factor with W=A tanh x+B/A. The partner replaces A by A−1 with the same B. Decay at both ends gives the strict inequality. See [Rosen–Morse factorization](https://arxiv.org/abs/math-ph/0004027). For 0≤κ≤8 the second normal level exists precisely for

    (3√33−13)/2 < κ < 8.

At κ=4 the asymmetry vanishes. Each of the twelve channels has levels 4.791287847 and 7.373863542 below threshold 8. At κ=8 the second reaches threshold. Finite-box checks use nine couplings. The original full spectrum table applies at κ=0. The deformed calculation only claims the normal blocks and the preserved wall.

## Intrinsic geometry and a defect test

[orbit_geometry.py](orbit_geometry.py) checks the following results. The unit rank-one locus is a principal circle over CP¹ × CP³ with Euler class ±(x+y), where x,y are the positive hyperplane classes. The generators satisfy x²=y⁴=0. The Gysin maps are multiplication by x+y, with maximal nonzero minors of absolute value one in monomial bases. Integral cohomology is free in degrees 0,2,7,9 and zero otherwise. The homotopy sequence gives π₁=0, π₂=Z generated by degrees (1,−1). Also π₃=Z from the S³ factor of the original S³ × S⁷ circle presentation. Thus the two components permit walls, and a component permits sphere textures but supplies no protected winding of an ordinary loop. Finite-energy gauge defects need additional boundary and gauge information.

In fact each component is diffeomorphic to S² × S⁷. Projection onto CP¹ exhibits the unit sphere bundle of four copies of its tautological complex line. The underlying oriented real rank-eight bundle has w₂=−4x mod 2=0, hence trivial by clutching over S². The metric need not split.

The induced metric is η²+g₁+g₃, with Fubini–Study holomorphic sectional curvature four, η the sum of the two Hopf connections and dη twice the sum of their Kähler forms up to orientation. The ambient Gauss check gives Ricci eigenvalues 8 once, 2 twice and 6 six times. Scalar curvature is 48. It is not Einstein. For g₁+r g₃+t η² the horizontal Ricci eigenvalues are 4−2t and 8/r−2t/r², the vertical one 2t(1+3/r²), by the circle submersion curvature formula. Equating them gives

    r³−4r²+4r−6=0,   t=2r²/(2r²+3).

The positive solution (3.34025083,0.88149108) is Einstein, with Ricci constant 2.23701783. The scale-normalized scalar curvature has opposite Hessian signs in the two log ratios. This is a saddle in the stated metric family, with no claim of dynamical stability.

The representative sphere is the normalized rank-one projector u⊗conjugate(u), padded into two by four. On it the complex normal three-plane in the ambient spinor block is the tensor product of the perpendicular line to u and the perpendicular three-plane to conjugate(u). The latter splits as the conjugate perpendicular line plus two fixed lines. The transition degrees are therefore (0,1,1), confirmed by following orthonormal frames around the equator. The two-dimensional spin Dirac index twisted by this bundle would be two, up to orientation. Adding its conjugate gives zero. This is a conditional probe calculation, with no derived fermion coupling to this bundle.

[wall_probe.py](wall_probe.py) separately takes H=−iσ₂∂ₓ+σ₁ tanh x+g σ₃ sech² x and a reflected energy copy −H. The last profile is motivated by h. The localized probability density at g=0 is sech² x/2, so the first-order absolute energy shift is 2|g|/3. Squaring H and extrapolating three meshes gives 0.019999 at g=0.03 and 0.066627 at g=0.1. A winding-three complex mass loop survives an additive 0.3 displacement, loses winding at 1.2 and cancels against a conjugate mirror. This control inserts the winding by hand. [Callan and Harvey](https://doi.org/10.1016/0550-3213(85)90489-4) discuss the underlying defect and anomaly problem.

## A shorter optical test

[wall_readout.py](wall_readout.py) checks the three polynomial coefficients of (S(al+br))² for each of the 48 aligned sparse pairs. For any complex a,b the only possible adjacency bands are −2,2,14. This is stronger than the earlier general two-spinor restriction. With U(t)=exp(it(A−14I)), take three paths at 0,π/14,π/7 in the weight ratio 1 : 2cos(π/7) : 1. Centering the delays gives the two unwanted cosines cos(6π/7)=cos(8π/7)=−cos(π/7). Two paths cannot cancel both because the required odd multiples of π at frequencies 12 and 16 are incompatible. Minimality is for positive phase-referenced weights.

Use a splitter whose first column is the square root of normalized weights and its inverse for recombination. For known field transmissions r_j replace the input weights by normalized w_j/r_j, preserving the cancellations. At the representative core the ideal target weight is only 1/256 relative to a normalized two-copy input, including the equal-site projection. For 1 dB power loss per π/4 delay and independent Gaussian errors of scale 0.01 in fractional delays, relative weights, reference radians and loss dB, 4096 simulated draws gave

| Passes | Mean target weight | Mean unwanted fraction at output |
|---|---:|---:|
| 1 | 0.003652 | 0.000581 |
| 2 | 0.003414 | 9.80 × 10⁻⁸ |

The second pass reuses the same errors. The four-path control uses a different two-stage splitter model. These calculations assume coherent equal-site preparation, ideal walk generators and no extra detection loss. They are simulations.

## What the wall can carry gravitationally

The normalized wall tension density is 3 sech⁴(x)/4. Its transverse form factor is (1+p²/4)(πp/2)/sinh(πp/2), by substituting (1+tanh x)/2 in the integral. Its variance is π²/12−1/2. For a Lorentz-invariant parent the translation collective coordinate X has leading area action with tension 4/3. A single flat-wall embedding gives induced metric η_ab+∂_a X ∂_b X. There is no independent linear spin-two perturbation there.

[wall_gravity.py](wall_gravity.py) supplies an independent free-field control on a staggered cubic lattice. Put diagonal components at sites, off-diagonal ones at face centers and shifts on links. Differences then have symbols i q_j with q_j=2sin(k_j/2) in offset Fourier bases. In orthonormal symmetric coordinates use Fh=hq, C h=q² tr h−qᵀhq, Kp=p−I tr p/2. The free Hamiltonian is (p·Kp+h·Gh)/2 plus arbitrary multipliers for Fp and Ch. G is twice the spatial linearized Einstein tensor, implemented in the code. The checks FCᵀ=0, FG=0, CK=−qᵀF establish first-class linear constraints and their preservation. Three independent momentum constraints and one scalar constraint reduce six canonical pairs to two for q≠0. In transverse traceless gauge KG=q²I on these polarizations. The test covers 6457 nonzero grid momenta. This construction imports the free kinetic law. Nonlinear closure and universal coupling remain open.

## Protecting the five-partner inverse

[holomorphic_pencil.py](holomorphic_pencil.py) changes the previous symmetry assumptions. Use the two sums and differences of the paired positive and negative directions and the remaining spectator. Assign charges (+1,+1,−1,−1,0) to both sets of independent heavy Weyl fields and +2 to a single analytic spurion s. With no negative powers or conjugates, the only mass blocks are the neutral off-diagonal doublet pairings, neutral spectator and the negative-negative block linear in s. This contains the earlier D and Y. For arbitrary invertible neutral A and allowed B one gets

    BA⁻¹B=0,    (A+sB)⁻¹=A⁻¹−sA⁻¹BA⁻¹.

This protects affine dependence even for general allowed coefficients. Heavy kinetic basis changes cancel exactly in the zero-momentum contraction if the external vertices transform consistently. Across 128 complex trials and three spurion values the largest relative mismatch was below 10⁻¹². Allowing a 1% conjugate spurion block gave median normalized second difference 0.0503. An ordinary charge alone permits this block. Holomorphy is extra input, and this test leaves the light charges, the reason for analytic dependence, radiative matching and universal flavor coefficients open.

## Replay

Use Python with NumPy and SciPy in this directory, with assertions enabled. Each linked script prints the corresponding JSON to stdout. The graph experiments read shell_edges.json through vacuum_landscape.py and graph_flavor.py. Fixed random seeds are in the source. Last digits and tiny finite-grid zero shifts can vary. The data here describe mathematical models, with no physical calibration of tension or mass.
