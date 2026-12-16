# Four-dimensional reduction and distant response in the marked W33 model

16 December 2026. This extends [the five tests](TOE_20261216_FIVE_TESTS.md). All results refer to the repo's stripped charge-response model. Indices start at zero. There is no identification of a physical time coordinate, force, or measured coupling.

## What survives reduction

Take the five index-one classes in [the certified sixth-order inertia calculation](toe_20261215_charge_inertia_results.json). They cover 17,280 of 596,160 matchings. Let V be the 74 regular sites, P the projector off the constant vector there, and c the unique original incidence center of three low neighbors. For each of these three neighbors w use the column 74 P 1_{N(w) intersect V}. Append 74 P 1_{points intersect V}. Call this matrix U. All neighborhoods use original incidence. Every marking stabilizer permutes the three columns and preserves the point-line contrast up to sign. This gives an invariant plane without fitting any eigenvectors. It does not establish uniqueness.

Write the full-harmonic sixth coefficient as D. [frame.py](toe_20261216_frame.py) checks three facts with integer inequalities in each class.

* The first three columns have positive Gram form under D. The four-column upper bounding form has negative determinant. Hence the restriction has exactly one negative and three positive directions.
* D followed by neutral projection leaks out of the plane. The [witnesses](toe_20261216_frame_results.json) give two sites with identical U rows whose output entries differ even after interval error. Thus the plane is symmetry invariant but fails operator invariance.
* The ordinary orthogonal complement of U within the neutral space has dimension 69 and is strictly positive under D. If C and R are integer midpoint and entry radii in the stored scale, the matrix C minus diag(R 1) plus 10^12 W W^T is positive definite for W formed from U and the constant column. The last term vanishes on this complement. Fraction-free symmetric elimination tests all leading minors. For the restricted tests use entrywise error |U|^T R |U| and diagonal row-sum bounds after compression.

Consequently for any neutral orthonormal complement Z the energy at fixed coarse coordinates a has a unique minimizing fine correction
\[
 b_* = -(Z^T D Z)^{-1} Z^T D U a.
\]
Completing the square shows the effective form
\[
 U^T D U-U^T D Z (Z^T D Z)^{-1} Z^T D U
\]
has one negative and three positive directions by inertia additivity. This is an exact **static** elimination at sixth order. Elimination at nonzero frequency could induce memory. The original marks 59,93,139 have index four and are outside this theorem.

## A complete distant block at order eight

Use the native marks 59,93,139. Among 2,701 unordered regular pairs, 2,153 have graph distance at least three. On the potential convention that sets the large component to zero, 2,119 of those eighth-order cross entries are strictly positive and 34 are exactly zero. The [interval archive](toe_20261216_far_results.json) divides endpoints by its stated denominator. The 548 nearer pairs and 74 diagonals are outside this block. The all-harmonic eighth matrix is incomplete.

### Why exactly two stars suffice

Use the [small-shore argument](TOE_20261216_FIVE_TESTS.md) on the support of the **net**, irrespective of harmonic magnitude. The potential is supported on at most four vertices. In the native graph no two low vertices are adjacent. A connected shore containing both distant sites must be a four-vertex path with regular endpoints and at least one regular interior site. Its boundary costs at least 9. In disconnected shores a regular singleton costs 4, a regular site joined to a low one costs 5 and a three-site component containing a regular site costs at least 6. Only two regular singletons fit. Thus nothing contributes below eight and at eight every arm occurs once. The complement is connected by the same large-component bound or by the fact that a further separated component needs boundary edges away from these two sites. In detail any extra component has at most two vertices, each of which could have at most one neighbor among the distant sites, contradicting minimum degree three.

Let h,k be nonzero signed star harmonics, oriented outward. On the two stars only whole stars close separately. The normalization subtractions involve one entire closed star and terms belonging solely to the other, hence are even separately in h and k. They cancel in the mixed response. The surviving paths are interleavings avoiding either whole star as a proper prefix. Each has seven inverse gaps. Write F(h,k) for their sum. The mixed entry is
\[
 2\sum_{h,k\ge1}\frac{F(h,k)-F(h,-k)}{h^7 k^7}.
\]
The four Fourier signs on each star multiply to one. The mixed charge supplies hk. This is a matrix entry, so a quadratic polynomial contains twice this value as its cross coefficient.

### Integer enclosures and the zero law

For partial oriented sums X,Y the gap is a h² + 2c hk + b k² with a=X·X, b=Y·Y and c=X·Y. [far.py](toe_20261216_far.py) verifies a−|c| and b−|c| at least g ≥ 38 whenever the corresponding star is partial. In each ordering the first three insertions from each star give six distinct prefixes. These supply at least g³ h⁶ and g³ k⁶ respectively. The seventh supplies g. For cutoff K the two-sided difference and union bound give absolute omitted error at most
\[
 8\,8!\,(13/12)/(12 K^{12} g^7).
\]
Here the positive zeta sum of exponent 13 is at most 13/12. The [C++ kernel](toe_20261216_far.cpp) uses floor and ceiling division scaled by 10^17 and a factor of four at each gap. Each scaled state stays below the initial scale since 4 times 8 is below 38. Even intermediate products fit signed 64-bit. Python combines results as integers and fractions at K=10. First-harmonic entries agree with the independent earlier engine to 6.1 times 10^-21 absolute.

For 27 pairs the arm cross Gram matrix vanishes. For seven others it has only four nonzero entries. Zero row and column sums force a signed two-by-two rectangle. Here is why these seven vanish even when the individual stars lack a permutation symmetry.

Represent each reciprocal gap by its exponential integral over the time between insertions. Sum orderings modulo common time translation. The difference integrand for opposite signs is zero for separated star time spans, so these spans can be included with integrand defined to be zero. For a rectangular cross Gram, the cross term is proportional to the product of two differences of step functions, one per star. Each difference is a signed indicator of the interval between two distinguished insertion times. Reflect all four times of the first star about the midpoint of its distinguished pair. This linear involution swaps those two times, preserves volume on the translation quotient and preserves the integrated first-star self energy because the total star shift vanishes. The interval stays fixed and its sign reverses. The other star is unchanged. Thus the difference integral cancels for each h,k. One can fix a time on the second star to remove translation. Absolute integrability follows on overlapping orders from the positive prefix gaps. This argument does not require exchanging inequivalent arm labels in the Gram matrix.

## Neutral observations and a sign theorem

[rectangles.py](toe_20261216_rectangles.py) enumerates all 139 regular links oriented point to line. For two links (a,b),(c,d) require all four cross distances at least three. Then
\[
 D_{ac}+D_{bd}-D_{ad}-D_{bc}
\]
is independent of the constant-potential convention. Of 4,865 eligible link pairs, **4,863 are strictly negative and two vanish** at order eight. The exact exceptions are (29,39) and (39,60). The largest certified magnitude lower bound belongs to (39,77), connecting (9,70) and (19,56). Its entry lies between −4.403 and −4.402 times 10^-14. Reversing one probe reverses the sign. A negative mixed entry alone does not imply a negative eigenvalue. See the [complete list](toe_20261216_rectangles_results.json).

## What can be bounded at all orders

In dimensionless units take the vacuum cyclic flux space generated by the integer octagon columns L_e, diagonal energy ||p||² and perturbation x times shifts by k L_e with coefficients (−1)^k/k² and background phase exp(i k q_e). The constant scalar is removed. The vacuum is simple with gap at least one. The perturbation without x has norm at most 157 Z, Z=10/3. The circle of radius 1/2 about zero therefore isolates the ground branch for |x| below 1/(314 Z), by the resolvent geometric series for real phases.

Use ordinary ordered slot sums with the labeled recursion divided by n!. After absolute values, the wavefunction coefficient counts are majorized by Catalan numbers. Indeed energy at j uses the preceding wavefunction count, the one-slot energy is zero, and a wavefunction at n uses the preceding count plus the convolution of energy and wavefunction with energy orders 2 through n−1. All nonzero inverse gaps are at most one. Thus energy count is bounded by 4^(n−1), including normalization. Symmetrizing slots preserves this bound.

For unit neutral regular charges route along a tree. Each edge magnitude is at most sqrt(74). Two phase derivatives cost at most 74 n² max |k|². Choose a maximal slot in at most n ways. Its inverse square cancels and closure determines its harmonic uniquely because its column is nonzero. Sum each other slot absolutely. This bounds the operator norm of the nth charge Hessian by
\[
 B_n=74 n^3 157^n(4Z)^{n-1}.
\]
This also justifies termwise phase differentiation in the smaller convergence disk. For a cutoff K, another harmonic is larger than K/(n−1) if the maximum exceeds K, by looking at a nonzero row of the maximal column. With integer K at least n−1, the two-sided inverse-square tail above K/(n−1) is at most 4(n−1)/K by the floor bound. One may sharpen 4 to 2 here by retaining the exact integer threshold when K is divisible by n−1. The archived eighth-order tail constant uses **K divisible by seven** and bounds the error by that constant divided by K. This global bound is very loose and cannot resolve the near block at practical K.

For the 4,863 negative pairs each probe route is one link so omit 74. All lower mixed orders vanish. The remainder after dividing by x^8 is bounded by C |x|/(1−r |x|) with C=B9/74 and r=157(4Z)(10/9)^3. Using the weakest strict interval proves negativity simultaneously for 0 < x ≤ 9 times 10^-47. No sign is claimed beyond order eight for the two exceptions.

At fourth order every regular site contributes a positive singleton diagonal. Each original arm belongs to 81 octagons by flag transitivity and 1,620 times 8 divided by 160. A partial star has at most two arms after taking its complement, giving gap at most 162 at unit harmonic. The two signs and 24 orders give a minimum 48/162³. Higher harmonics here add positively. [limits.py](toe_20261216_limits.py) sums the B5 geometric majorant with ratio 157(4Z)(6/5)^3 times |x|. For all 31 classes, the **full regular neutral response is positive definite for 0 < x ≤ 10^-25**. This conservative existence result gives no estimate of a physical transition.

## Exchange obstruction and a nonperturbative check

In the native gauge description octagon moves add cycles to electric configurations and preserve divergence because the boundary kills every cycle. Diagonal electric energy also preserves it. The background charge is a sector label. In contrast, reverse both endpoints of a regular link on a dipole with just one endpoint there. Its total becomes −2 and neutral recentering adds 1/37 to every regular component. The [witness list](toe_20261216_limits_results.json) supplies one example per class. This leaves the integer charge lattice and changes sector. Even on continuous test vectors the recentered channel contracts average squared norm by 4/74 on that event for this dipole. Autonomous native sector-preserving evolution cannot literally perform the proposed charge update. A response engineered with external sources or a dilation remains possible. This does not rule out a coincident effective multiplier.

[galerkin.py](toe_20261216_galerkin.py) uses the same stripped operator on all 157 retained links. Project onto fluxes reachable by up to one or two unit shifts, including repeated shifts. Within these spaces every Fourier harmonic that can connect two basis states is included. An octagon row containing the link bounds |k| by twice the level. Independent coordinates are selected numerically by pivoted QR. Balanced base 32 encodes the resulting integer shifts without ambiguity for differences up to eight per digit. The [Ritz data](toe_20261216_galerkin_results.json) include projected residuals. These are numerical checks, with no bound on leakage into omitted states.

The background is a minimum-norm route for the alternating regular charge (+1 on points and −1 on lines) times angle theta. This is a negative sixth-order direction in marks (0,4,8). For the native control the same vector is used. At level one (315 states) the twist is invisible within numerical precision. At level two (49,133 states) the changes at theta=0.25 are as follows.

| x | Marks 0,4,8 | Native marks |
|---:|---:|---:|
| 1 | 0.00021132 | 0.00021149 |
| 4 | 0.01324431 | 0.01324190 |
| 8 | 0.03782181 | 0.03780751 |
| 16 | 0.08332897 | 0.08325831 |

The changes at 0.5 are also positive. The solver diagonalizes at finite coupling without a perturbation expansion. The large change from level one to two precludes any convergence claim. Neither finite-angle differences nor differences of variational upper bounds certify the exact Hessian.

## Fixed-shot optical protocol

Use the [four-arm design](TOE_20261216_FIVE_TESTS.md) with equal paths, compensated phases, two balanced coupler layers on each side, and a calibrated herald count. Randomize the three settings in blocks, recording the original output click on every herald including losses. Do not stop early. Before unblinding, require all of the following independent calibration bounds.

* Power transmission in each active arm lies in [0.95,1], absolute phase error at most 0.03 radians, and the blocked arm has zero amplitude.
* Every compensated real pair coupler has splitting power in [0.495,0.505]. Its rotation error is below 0.00501 radians. Parallel couplers cost one operator norm bound per layer. Telescoping the four layers adds at most 0.02004 to the arm amplitude error of 0.056.
* Allow at most 1% incoherent admixture, shifting probability by at most 0.01. Detection efficiency lies in [0.79,0.81], with additive accidental click probability at most 0.001. Count independent trials. Correlated drift outside calibration invalidates the guarantee.

| Setting | Click probability enclosure |
|---|---:|
| Inverted | 0.134096 to 0.277876 |
| Blocked | 0.350935 to 0.561798 |
| Reference | 0.666524 to 0.811000 |

Classify by thresholds 0.3144055 and 0.614161. Use 3,260 heralds per setting (9,780 total). Hoeffding's two-sided inequality with half the smaller inter-band gap and a union bound gives less than 0.001 probability of any misclassification under the assumptions. Flag any wrong class for investigation. For a separate model-fit check expand each band by sqrt(log(6000)/(2 times 3260)) on both sides and reject the joint specified model if any measured frequency falls outside its expanded band. This is a separate 0.001 test. A passing apparatus would demonstrate four-path interference, not uniquely identify W33. No hardware data were collected.

## Replay

From analysis with Python, NumPy, SciPy, SymPy and g++ installed, run

```bash
export OPENBLAS_NUM_THREADS=1
python toe_20261216_frame.py
python toe_20261216_limits.py
python toe_20261216_far.py
python toe_20261216_rectangles.py
python toe_20261216_galerkin.py
```

Linux ran all computations. Windows independently reran the frame, protocol and finite-state solver using the GitHub snapshot. The distant interval engine was compiled on Linux.
