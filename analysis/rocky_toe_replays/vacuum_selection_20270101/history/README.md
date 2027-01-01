# Autonomous finite ternary echo clocks on the cubic Fano chart connection

The previous `history_law_20270101/fano` investigation derived an exact cubic conference gain from the nearest-recolor connections of eight toroidal Heawood charts. We now ask whether that anti-linear standard sector generates an actual operational finite clock and whether its rate recognizes the independent integral winding lattices. This is a new dynamical comparator rather than a reproof of the conference or a continuum spacetime claim. The conference matrix is frozen in the verifier in the **identical native chart order** from commit 15cbb6ef, and the integral winding lattices are independently recomputed from the actual face systems as in the earlier 43e8c0aa investigation.

## 1. A physical unitary clock from a single fixed ternary update

Let M be the actual 8x8 symmetric hollow cubic matrix, M M†=7I, M_ij in {1,w,w²}, w=e^(2πi/3). The standard gain in real coordinates z∈C^8 is R:z→U conjugate(z), U=M/sqrt(7). This is a real-linear orthogonal involution on 16 real modes, not a physical antiunitary on arbitrary 8-dimensional quantum data. On the complexification of 16 modes let J be the native real structure Jz=iz. Then J²=−I, RJ=−JR. A uniform phase about J followed by R still squares to identity and cannot accumulate a phase clock.

Instead choose a nonempty proper subset S of charts, with P the diagonal selector. On these charts apply one literal cyclic shift of ternary labels; outside S apply identity. Its standard-sector shorthand D=exp(i θ P), θ=2π/3, uses the original ternary alphabet, no continuous rotation angle. The resulting **single fixed update** T=D R obeys T J=−J T; it flips the two orientation sectors intrinsically. After two integer ticks, it preserves them, reducing in one orientation sector to the complex-linear echo

    W=T² = D U D⁻¹ U† = exp(i θ P) exp(−i θ Q),  Q=U P U†.

In the other sector W is conjugated. Unlike an externally timed pulse sequence, the same T is iterated; the subset selector is a supplied fixed spatial control. A related two-calibration comparator R_D R with R_D=D R D⁻¹ instead gives exp(i θP)exp(i θQ); the report focuses on the single fixed T. A purely homogeneous reference change or a passive simultaneous conjugation of all observables does not change physical dynamics.

### Ordinary complex quantum implementation, not a proposed antiunitary gate

The same construction fits the native 24-dimensional three-label connection: B is the integer adjacency with offdiagonal permutation blocks a→phase_ij−a mod3. Exact B² has diagonal 7I3 and offdiagonal 2J3 (J3 all ones). Trivial label direction is K8 and standard directions have ±sqrt7. Supply the reflection R24=sign(B), ordinary unitary on all 24 complex modes. It is an exact odd quintic polynomial aB+bB³+cB⁵, where coefficients are selected by values at 1,sqrt7,7:

    a = 1201/1008 − sqrt7/36,
    b = −86/441 + 25 sqrt7/882,
    c = 25/7056 − sqrt7/1764.

The polynomial uses a global spectral flattening comparator, not a derivation of this control from strictly local primitive exchanges. Let D_S be the actual order-three permutation a→a+1 on selected charts. T24=D_S R24 is an ordinary complex-linear unitary. Fourier transform the label register: the two nontrivial label sectors are interchanged by R24; its plus-minus block is U, its minus-plus block U*. The plus block of T24² is exactly W above. This checks all 254 selected subsets at residual 1.2e−15. Both the original real involution and quantum 24-mode representation give the same standard-sector echo spectrum. The trivial channel remains separate.

The orientation labels are reversed by a tick; since T24 is real, the complex-conjugate sectors have paired eigenphases, and any real initial amplitude retains zero oriented expectation of the imaginary antisymmetric deck generator under integer ticks. Real data and symmetric histories do not choose an absolute clock direction. Choosing an orientation-readout state or directed coupling is still additional physical data.

## 2. Exact rate spectrum from the selected chart subset

The principal angles between range(P) and range(Q) have cosines c_j = singular values of U[S,S]; write λ_j=7 c_j², eigenvalues of M[S,S] M[S,S]†. In each genuine two-plane, product exp(iθP)exp(−iθQ) has determinant one and half trace 1−2(1−c_j²)sin²(θ/2). Hence its eigenvalues are exp(±iβ_j) with

    cos β_j = 1−2(1−λ_j/7) sin²(θ/2).
    2 cos β_j = −1+3 λ_j/7  (θ=2π/3).

An orthogonal pair (λ=0) gives ±θ and an intersecting pair (λ=7) acts as identity on its common direction (along with identity on the complementary unused subspace). This is a principal-angle calculation, consistent with the standard theory of products of reflections ([Szegedy](https://arxiv.org/abs/quant-ph/0401053)). The two-calibration comparator exp(iθP)exp(iθQ) has pair eigenphases θ±2arcsin(c sin(θ/2)), with the usual endpoint multiplicities.

The verifier calculates the **integer characteristic polynomials** exactly by Newton identities in Z[w] (pairs a+bw, w²=−1−w); all traces are integers. All subsets and both echoes are independently diagonalized and compared; maximum spectral/realification discrepancy 2.6e−15. Exact census:

| S size | count | unnormalized Gram characteristic polynomial |
|---|---:|---|
|1|8|x|
|2|28|(x−1)^2|
|3|56|(x−4)(x−1)^2|
|4|42|(x−7)(x−3)(x−1)^2|
|4|28|x(x−4)^3|
|5|56|(x−7)^2(x−4)(x−1)^2|
|6|28|(x−7)^4(x−1)^2|
|7|8|x(x−7)^6|

This makes rate selection much more concrete: finite primitive ternary exchange choices produce exact, noncontinuous sets of irrational rates. The rates are eigenphases per two supplied discrete updates, not SI frequencies or physical relativistic time.

### Infinite order from finite ternary phases: an exact all-subset theorem

If 0<λ<7, λ is an algebraic integer, all its conjugates are real in [0,7] (roots of the integer positive Gram polynomial). Suppose β/π rational. Then 2cosβ is an algebraic integer. The ternary rate identity implies 3λ/7 integral; because 3 and 7 are coprime, Bezout with λ integral gives λ/7 integral. Its conjugates all lie in [0,1]. A nonzero algebraic integer of this kind cannot have one conjugate strictly between zero and one: the absolute norm would be a positive integer smaller than one. Contradiction. Thus every interior angle β/π is irrational; the resulting finite unitary has infinite order.

For |S|=2..6, trace of the unnormalized Gram is |S|(|S|−1), not divisible by seven. Therefore not all eigenvalues can be 0 or 7; every such S has at least one irrational echo phase. Exact census: 238 of 254 nonempty proper subsets have infinite-order echo. The 16 single-chart/one-chart-complement cases have finite-order echo (also all-subset and empty-set trivial extremes). In neither the proof nor the supplied operator is a continuously adjustable interaction scale needed to obtain incommensurate phase angles.

## 3. Major exact cross-repo bridge: winding charge class is visible in clock rates

Earlier `tetrahedral_winding_and_exchange_20261231/tetra.py` independently constructed eight toroidal winding lattices L_i=ker_Z(F_i) in the rank-eight chord lattice. Four-torus sums have one of two types: rank-seven saturated (42 subsets), or rank-eight index seven (28). Their complementary partitions corresponded to 21 edge-type and 14 vertex-type Klein lines of PG(3,2), not just to counts.

Here we reconstruct the actual winding lattices in the cubic gain matrix chart order, using rotation bit masks [127,6714,7384,5910,3357,4563,2955,1742]. Each F_i is formed from its seven six-cycles on the same labeled Heawood graph, written in a common spanning-tree chord basis. The integral kernel basis has integer entries and face Smith invariants all one. For every **one of the 70 exact four-chart subsets in the same labels**, compute the Smith form of the joint winding matrix and its exact cubic principal Gram polynomial. The equality is literal:

    L(S) saturated rank 7, quotient Z
        iff Gram eigenvalues {7,3,1,1}, exactly 42 subsets;
    L(S) rank 8 index 7, quotient Z/7
        iff Gram eigenvalues {0,4,4,4}, exactly 28 subsets.

Hence the auto-generated cubic echo spectrum detects the actual integer residual winding charge type, not numerical count matching. It distinguishes the two partition sectors without reconstructing the entire winding lattice, though this is not a proof of physical correspondence between loop flux and particle charges.

The full exact PSL(2,7) chart action confirms four-subsets have three orbits of sizes 42,14,14. The two 14-orbits have the same rate spectrum. Each is a distinct Steiner quadruple system S(3,4,8): each of all 56 triples belongs to exactly one of its 14 blocks. Independently we assign binary coordinate labels yielding affine plane sets in AG(3,2):

    labels for first SQS in chart order:  [0,1,2,4,3,5,7,6],
    labels for second SQS in chart order: [0,1,2,4,5,7,6,3].

In each, a quartet is a plane iff its four labels XOR to zero. They are distinct affine structures on the same eight actual charts, both invariant under the PSL(2,7) action. Complements stay within each orbit. The 14 quotient-torsion Klein partitions therefore split into two 7-orbits, one from each affine structure; the 21 free-winding partitions from the remaining orbit. This connects the prior integral and projective partition research to the native ternary-routing spectral phase; a scalar rate cannot distinguish the two affine structures of equal torsion type, suggesting additional oriented phase observables are required.

### Conditional thermodynamic selection: same mean, different fluctuations

There is no unique physical H from T (our previous energy-branch obstruction remains). As one explicit positive supplied comparator take H=I−(W+W†)/2 on one quantum orientation block (units of arbitrary coefficient). The rank-seven/free winding energies are [0,0,6/7,6/7,9/7,9/7,9/7,9/7], the rank-eight/torsion energies [9/14 sixfold,3/2 twice]. Both mean energies are **6/7**, but their variances are respectively 27/98 and 27/196, exactly factor two. With x=exp(−3 β_T/14) for inverse-temperature β_T>0,

    Z_free−Z_torsion = 2(1−x)^2(1+x+x²)(1+x+x²−x³) > 0.

The factorization proves this positive spectral cost always prefers the free-winding class in canonical equilibrium, despite equal infinite-temperature mean energies. This example connects topology, clock rates and selection by fluctuations; no proof of why this Hamiltonian or canonical equilibrium would be generated by the primitive exchange law is claimed. The two 14-orbits remain spectrally indistinguishable in this cost.

## 4. What infinite-order ticking does and does not buy

With a two-chart control λ=1 on each principal pair, the echo rates satisfy cosβ=−2/7, β≈1.860548028 rad per two exchanges. Prepare equal superposition of the pair eigenmodes. Readings after N echoes encode distinct phase states |ψ_n>= (exp(i nβ)|+>+exp(−i nβ)|−>)/sqrt2 with overlap cos((m−n)β). Irrational β/π implies no exact orthogonal pair of distinct integer ticks and no exact projective recurrence. Stronger exact arithmetic: a_n=7^n·2cos(nβ), a_0=2,a_1=−4, obeys a_(n+1)=−4 a_n−49 a_(n−1). For n≥1, numerator never divisible by seven, hence no exact ±1 or zero cos(nβ). This does not forbid arbitrarily close recurrences.

For N equiprobable possible ticks a two-mode measurement discriminates at most 2/N (trace bound on POVM). In fact for this orbit it achieves the bound for N≥3: their equatorial Bloch vectors already contain the origin in their convex hull; suitable nonnegative weights λ_i satisfy Σλ_i=1, Σλ_i r_i=0 and effects λ_i(I+r_i·σ). This gives success 2/N. The verifier constructs the weights via linear programming for hypotheses through 256. For two hypotheses the Helstrom optimum is .97915742, not exactly one. More generally the optimal equiprobable pure qubit discrimination is (1+ρ)/N, with ρ the radius of the smallest circle containing the equatorial Bloch vectors: if the shortest containing arc length a<π, radius sin(a/2), otherwise 1. This follows directly from minimizing the trace of a positive operator dominating each prior-weighted density matrix. Thus "infinite-order phase clock" is emphatically not "infinite distinguishable tick register". It requires an operation/phase readout selection; orientation reversal, recurrence and finite information capacity obstruct deriving an absolute thermodynamic arrow from these phase dynamics alone.

## 5. Replays and scope

```sh
OPENBLAS_NUM_THREADS=1 python fano_clock.py > fano_clock.json
OPENBLAS_NUM_THREADS=1 python toroidal_clock_bridge.py > toroidal_clock_bridge.json
```

NumPy, SciPy, SymPy. The second imports the exact Gram arithmetic and PSL chart action from the first in the same directory; no external data files, only frozen native phase and mask arrays (origin identified above). Both scripts passed. The central new result is the **same-chart, same-subset equality of cubic-clock spectrum class and integral winding charge type**, and the 238 exact infinite-order finite ternary controls. Supplied chart addressing, spectral flattening, primitive repeated update, energy choice and readout remain assumptions. No externally uncalibrated physical proper-time rate, natural absolute direction, unbounded perfectly distinguishable clock or physical TOE has been derived.

Prior source: Life v0.200 `history_law_20270101/fano` and Life v0.128 `tetrahedral_winding_and_exchange_20261231`. The established cubic-character generalized Paley construction is described by [Et-Taoui, A note on complex conference matrices](https://doi.org/10.1016/j.ffa.2023.102251). The prior project computed the correspondence from chart routing; our contribution concerns the subsequent echo dynamics and independent integral winding discriminator.
