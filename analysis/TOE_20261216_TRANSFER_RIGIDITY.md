# When perfect transfer forces a spin clock

16 December 2026. A continuation of [the two-control calculation](TOE_20261216_CYCLE_HOLONOMY.md). The results concern finite-dimensional Hamiltonians. The spectral bound below is exact for perfect transfer. It does not limit the first nonzero tail of a continuous walk.

## 1. A speed limit and its rigidity

Let H be any fixed finite Hermitian Hamiltonian, including complex and block couplings. Let S be an input space of dimension k. Suppose evolution for T sends all of S into a target orthogonal to H^j S for j=0,...,d-1. Graph distance at least d suffices. Let W be the width of the spectrum on the cyclic space of S. Then

\[
             WT\ \ge\ \pi\hbar d .
\]

**Proof.** For a unit vector in S its positive spectral probability measure annihilates every polynomial of degree below d times exp(-iET/hbar). This follows by taking the inner product of the output with each H^j applied to the input. Put x=(E-Emin)T/hbar. If the support interval is shorter than d pi, place it strictly inside an interval of length d pi with left endpoint a. Multiply sin(x-a) by the polynomial with simple roots a+j pi for 1 through d-1. After choosing the overall sign, the product is nonnegative throughout and strictly positive except at those internal nodes. Its integral is zero by the complex moments. This would force support on at most d-1 nodes, impossible since a Vandermonde matrix on at most d distinct nodes has full column rank. The argument also covers d=1 with the empty product.

At equality take a=0. Only the d+1 equally spaced nodes remain. The signed moments through degree d-1 vanish, so the unique normalized weights are binomial(d,j)/2^d by the finite-difference identity. Polarization gives the stronger matrix statement for the spectral projections

\[
 P_S \Pi_j P_S=2^{-d}{d\choose j}P_S .
\]

Thus each energy needs multiplicity at least k. The cyclic space has exactly k(d+1) dimensions since each projected image has rank k. Its normalized projections identify it unitarily with k copies of the same clock. After removing the midpoint energy, the unique positive-off-diagonal Lanczos chain has couplings

\[
 J_j=\frac{W}{2d}\sqrt{(j+1)(d-j)} .
\]

Indeed the sum of d Pauli X operators on the symmetric subspace has this chain before scaling, spectrum -d,-d+2,...,d and the binomial law at one end. Orthogonalizing the scalar spectral polynomials is unique, giving the asserted chain. Equivalently the survival amplitude is a carrier phase times cos(Wt/(2d hbar))^d. This fixes the evolution on the occupied cyclic space only. It does not single out a microscopic graph. A hypercube and its radial chain give different realizations.

[Integer replay](toe_20261216_bandwidth.py) checks the signed moments, first surviving moment, polynomial norms and terminal signs for 68 lengths through 601. [Output](toe_20261216_bandwidth.json). Related background includes [Christandl et al.](https://doi.org/10.1103/PhysRevLett.92.187902) and [Yung](https://doi.org/10.1103/PhysRevA.74.030303). This argument uses occupied spectral width, with no claim of literature priority. For bounded couplings the spectral width needs an independent bound. For example with equal onsite energies, maximum degree D and hopping at most J, Gershgorin gives W at most 2DJ. A graph step has no intrinsic length here.

## 2. Finite revival on the tomotope

Use the [tomotope one-skeleton](https://bmonson.ext.unb.ca/fields/tom.pdf), doubled K4. For vertex-edge incidence B the positive part of H0=B^T B has the single eigenvalue 8 since BB^T is twice the K4 Laplacian. Write P=I-H0/8. Its rank is nine and every diagonal is 3/4. Pin one physical edge e for a duration T with H=H0+u ee^T. Only two directions participate for a dark input, the normalized projections of e onto the two bands. In that basis

\[
 H_2=\begin{pmatrix}3u/4&\sqrt3u/4\\ \sqrt3u/4&8+u/4\end{pmatrix},
 \quad \Omega^2=64-8u+u^2 .
\]

Use hbar=1. At u=4 and T=2 pi/sqrt(48) both eigenphases coincide. On the code the exact gate is

\[
 G_e=I+(z-1)v_ev_e^T,\quad v_e=Pe/\sqrt{3/4},
 \quad z=-\exp(-i\sqrt3\pi).
\]

Finite return is exact. During the pulse the participating state reaches leakage probability 1/4. This is a dynamical gate with a changed Hamiltonian, not a violation of the earlier leakage inequality. Rationally independent phase winding gives a dense circle of phases on each addressed ray by repetition.

Nine distinct pins are necessary in this pin-only model because fewer leave a nonzero dark vector fixed. Exactly 128 of the 220 nine-pin subsets work. The omitted three edges must form a spanning tree by complementary minors. The replay checks all determinants and connected overlap graphs. To see sufficiency, start with the continuous projector circle on one ray. Given u(s) on its current span, a new overlapping independent ray splits into a nonzero old component and one new direction. Commuting its projector with the old span projector twice isolates both skew cross terms. Brackets with u(s) spread these to all old basis vectors and give the new diagonal. Induction gives u(9) in the Lie algebra of the closure. This proves density, with no efficient synthesis guarantee. The earlier adiabatic two-knob architecture and this addressable pin architecture have different resources.

## 3. An autonomous implementation

For a sequence of unitary gates G_j put J_j G_j on the forward links of a clock and their adjoints on the reverse links. The block diagonal basis formed from successive partial products conjugates the bare chain into this fixed Hamiltonian. At T=pi/2 with W=2d, the output is the ordered product times (-i)^d, saturating section 1. All controls are static after preparation. Pulse durations and order have been compiled into the couplings. The clock does not choose its own program.

[Simulation](toe_20261216_exact_clock.py) tests the nine rank-one gates, extended by identity on the bright space, and a separate tetrahedral path using both original phase knobs. The latter loads midpoint propagators for a unit square with segment step time 1/2. At 4 to 64 steps per side the Frobenius discrepancy from the adiabatic gate falls from 0.2693 to 0.01458. The clock transfer itself stays within 4e-14 of the discrete product. Longer programs cost proportionally more time at fixed bandwidth. Clock links may be dense on data registers. The speed result counts clock steps and gives no bound on the cost of fabricating such links. [Numerical replay](toe_20261216_exact_clock.json).

## 4. Which tree geometries are Einstein?

Fixed magnitudes and independent edge phases give the constant covariance metric in the previous note. On the effective phase torus it is intrinsically flat. A curved extension requires extra coordinates. Allow complex diagonal rescaling of the cycle frame, with factors exp(t_e/2+i theta_e), and remove a common scale and phase. The Pluecker coordinates are proportional to products over tree complements by complementary minors. Consequently the induced projective metric has potential

\[
 K=\log\sum_T\exp(t\cdot X_T), \qquad G=\partial_t^2 K .
\]

Here X is the complement indicator, the last edge is held fixed and the complex coordinate is t/2+i theta. In the convention where a projective line has curvature four, the real Ricci endomorphism is -2 G^{-1} Hess_t log det G. For a cycle on n edges, the complements are singletons, giving an open dense chart of projective (n-1)-space with the Fubini-Study metric. Its determinant is the product of the n probabilities, so Ric=2n g everywhere. In particular a triangle gives four real dimensions with positive definite signature.

The finite cycle result persists for every n, without giving a fixed-dimensional spacetime limit. Under refinement into bins sampling a positive smooth density rho and smooth phase theta on the circle, the metric converges by Riemann sums to

\[
 \tfrac14\int (\delta\rho)^2/\rho+\int\rho(\delta\theta)^2-
 (\int\rho\,\delta\theta)^2
\]

for normalized densities with zero-integral variations. This is a field-space metric. It has no Lorentzian time component. At uniform weights the square has Ricci eigenvalue 8 three times. Adding a diagonal gives 74/9, 58/9 and 50/9 twice. K4 gives 16/3 three times and 14/3 twice. Thus even highly symmetric connectivity does not enforce the Einstein condition. No gravitational action has been derived.

[Exact calculation](toe_20261216_tree_ricci.py) differentiates the determinant of the augmented second moment using the Schur complement, with rational arithmetic. [Results](toe_20261216_tree_ricci.json).

## 5. A precise exceptional extension and a limitation

The tomotope code realizes nine complex dimensions. The standard complex A8 grading of E8 uses sl(9) plus two dual 84-dimensional exterior-cube modules. See [Vinberg grading discussion](https://publications.mfo.de/bitstream/handle/mfo/3888/OWR_2021_38.pdf). The code constructs the 72 differences of coordinate vectors and the 84 triples minus one third of the all-ones vector, together with their negatives. Coordinates are stored times three. Adjoining one triple root and its negative to A8 gives root-addition closure sizes 74,110,200,240. Root spaces of opposite roots supply the Cartan. Without the extra generators the traceless controls stay in A8.

Take A2 on the last three coordinates. Orthogonality leaves 72 E6 roots. The six remaining A2 weight sectors have 27 roots each, in two conjugate groups of three. Project one group to E6 by averaging the last three entries. The three lists coincide. Differences of weights that are E6 roots give the Schlafli graph, verified by A^2=8I+2A+8J. Exactly 45 triples sum to zero and each weight occurs five times. This recovers cubic support, leaving coefficient signs to be specified.

This 81-dimensional sum is a candidate 27 tensor 3 after a choice of basis, with no natural identification with a graph's Steinberg module. The [previous embedding obstruction](w33_20261009_toe26_e8_su9_embedding_obstruction.py) still applies. Indeed even allowing all of u(27) plus u(3), a nonzero rank-one pin on 81 dimensions cannot be a Kronecker sum. In local eigenbases its eigenvalues would be a_i+b_j. Every rectangular mixed difference vanishes, impossible for a single nonzero entry. Scalar subtraction has no effect. Thus an 81-mode pin necessarily breaks this proposed local symmetry in every tensor basis. An exceptional completion needs an added representation and interactions.

## 6. Optimal masks beyond graphs

For any full row rank boundary C of rank q on m columns, a mask level with more than q columns supports a kernel vector. Away from the addressed column this vector is invisible. On its own level at most q+1 columns are possible. Hence b levels require m <= bq+1. For code dimension greater than one also b>=2. The rank-one cyclic proof in the earlier note applies unchanged to the kernel. All following rows attain the lower bound.

| Skeleton | Columns | Kernel | Levels |
|---|---:|---:|---:|
| 600-cell |720|601|7|
| Tomotope |12|9|4|
| Csaszar |21|15|4|
| Szilassi |21|8|2|
| Q3 |12|5|2|
| Q4 |32|17|3|
| Q5 |80|49|3|
| Q6 |192|129|4|
| Q7 |448|321|4|
| 4-simplex triangles |10|4|2|
| 5-simplex triangles |20|10|2|
| 6-simplex triangles |35|20|3|

The toroidal duals use K7 and its triangulation's dual Heawood graph. The 600-cell uses standard coordinates and a separated nearest-neighbor threshold. Integer certificates refer to the resulting incidence data. For simplex boundaries omit rows containing vertex zero. The triangles through zero supply pivots and the omitted rows follow from boundary squared zero. For graphs a greedy forest decomposition avoids monochrome cycles. It does not guarantee controllability. The final test uses moments of the addressed coordinate under the compressed diagonal mask. Their Hankel determinant is the Krylov Gram determinant. Nonzero residue modulo 1000003 certifies the rational result. No conditioning or error correction follows. [Generator](toe_20261216_higher_skeleton.py) and [rows](toe_20261216_higher_skeleton.json) record column count, kernel rank, lower bound, achieved levels, seed and determinant residue.

## Replay

Run the four linked Python scripts from analysis with NumPy, SciPy and SymPy and assertions enabled. Each writes the adjacent JSON of the same stem. Floating residuals may vary. The previous 4513-case total uses 32 intact graphs, 160 full-graph deletions and marked counts 22 times 139, six times 140 and three times 141. The earlier uniform-count expression was incorrect.
