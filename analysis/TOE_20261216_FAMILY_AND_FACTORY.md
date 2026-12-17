# Oriented matter, family splitting and a burst-detecting factory

16 December 2026. See also [binary dichotomy](TOE_20261216_BINARY_DICHOTOMY.md). Scripts read the tracked JSON beside them, require Python with NumPy and SymPy and use assertions. The physics models and the circuit model are independent.

## 1. Family orientation and anomalies

Start with the four A2 triangles found from [the logical plane](TOE_20261216_EXCHANGE_CARRIER.md). As in [the paper](../papers/forty_points/sec05_e8.tex), the two Dynkin labels of each factor give a triality by subtraction modulo three. [Direct enumeration](toe_20261216_family_test.py) on the 240 roots gives the 24 subsystem roots and eight nonzero tetracode words carrying 27 roots each. Fix any factor as family and keep one nonzero triality. There are 81 weights. For the reference choice they form a family triplet of

\[
 (3,\bar3,1)+(\bar3,1,3)+(1,3,\bar3).
\]

The opposite triality is the negative weight set. Inversion preserves every unoriented root line, including the memory marking. Thus a projection onto one complex sector requires an extra orientation or dynamics. Interpreting the selected sector as left-handed Weyl matter is another hypothesis.

The sum of all cubic Cartan weight products vanishes except terms entirely in the family factor. This tests the perturbative anomaly polynomial by restriction to a Cartan. In fundamental units the residual SU(3) family anomaly has magnitude 27 for every one of the eight factor/sign choices. The mixed linear trace vanishes. Adding the mirror cancels but gives a vectorlike pair.

The block SU(2) restriction sees 27 doublets and fails the ordinary mod-two Witten test. The principal SU(2) with triplet weights 2,0,-2 factors through SO(3). The twice-index sums are respectively 27 and 108, and the latter passes. Both restrictions have vanishing perturbative cubic. Compare [Wang, Wen and Witten](https://arxiv.org/abs/1810.00844). This is not an exhaustive bordism analysis of possible global gauge groups.

Choose L and R Cartans with D=diag(1,1,-2), T=diag(1,-1,0). For the conventional input 6Y=-D_L-D_R+3T_R the [computed multiplicities](toe_20261216_family_test.json) on one 27 are

| 6Y | -4 | -3 | -2 | 0 | 1 | 2 | 3 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Count | 3 | 4 | 3 | 2 | 6 | 6 | 2 | 1 |

This contains extra states. The calculation does not uniquely select hypercharge, split off the exotics or explain mirror removal. Another constraint follows from the [signed cubic](toe_20261216_switch_cubic.py). Its symmetric E6 tensor times the alternating family epsilon vanishes against a symmetric two-Weyl flavor bilinear. With a family triplet on each fermion, a scalar in the symmetric family channel is needed for that coupling. Under SO(3) this channel is a singlet plus a traceless five.

## 2. A local interaction that stabilizes distinct eigenvalues

The [previous finite orbit measure](TOE_20261216_DENSITY_AND_FAULTS.md) lost its splitting under repetition of the determinant. Try a positive real symmetric family field X of trace one with eigenvalues a,b,c. This has the singlet and five transformation law. Identifying its spectrum with the normalized squared cubic slice is a model assumption. For a skew generator T define L_X(T)=[T,X] with Frobenius metrics on both spaces. In an eigenbasis L_X^* L_X has eigenvalues (a-b)², (b-c)², (a-c)². Hence a determinant of three independent rotation responses gives the squared Vandermonde.

As a trial effective theory take at each site the factor

\[
 (\det X)^9 \det(L_X^*L_X+\epsilon^2 I)^h.
\]

The first power comes from the zero-momentum cubic determinant. The second is an additional local interaction. For integer h it is realizable algebraically by integrating h independent local Grassmann pairs in the three-dimensional skew space. This is an auxiliary model with no demonstrated microscopic species. Merely changing coordinates on a gauge orbit would not justify including this factor. One must avoid counting the same volume twice.

For epsilon zero the negative logarithm is strictly convex on each ordered eigenvalue chamber. The solution is given by roots of the generalized Laguerre polynomial of degree three and parameter 9/h minus one, divided by their sum. [Calculation](toe_20261216_family_lock.py) and [values](toe_20261216_family_lock.json) follow.

| h | Small | Middle | Large | Smallest constrained curvature |
|---|---:|---:|---:|---:|
| 1 | .170405 | .312848 | .516747 | 181.50 |
| 2 | .126432 | .298307 | .575261 | 210.89 |
| 4 | .084425 | .279001 | .636575 | 275.74 |
| 8 | .050812 | .258255 | .690934 | 412.72 |

The Hessian is diagonal 9/a_i² plus a weighted graph Laplacian of weights 2h/(a_i-a_j)². Thus this is a minimum of the action in eigenvalue space. For any connected lattice add a positive sum of squared neighboring matrix differences, with identity links or freely chosen SO(3) transport. A constant minimum attains every lower bound simultaneously. Every ground configuration must have the minimizing eigenvalues. This is an exact volume-independent classical minimum, independent of any finite histogram convention. It does not prove a quantum phase or select h.

For positive epsilon every collision has weight at most (1/27)^9 times [epsilon²(1+epsilon²)²]^h. At h=1, epsilon=.001 the unregularized optimum evaluated with the regulator beats this bound by a factor 7.05. At h=4, epsilon=.01 it beats it by 14.06. Thus the splitting can survive smoothing the singularity. Ratios below one in the JSON are inconclusive. These eigenvalues are not measured fermion masses.

## 3. A resource factory under correlated phase noise

The [prior 15-to-1 enumeration](TOE_20261211_STABLE_BUNDLE_INSTANTONS_NATIVE_TWO_FAULT_FCC.md) established the 35 malignant triples. Here [the schedule solver](toe_20261216_burst_factory.py) changes their physical placement. Compare [Bravyi and Haah](https://arxiv.org/abs/1209.2426) for distillation background.

Use five of the 28-site codes initially uniform over their two logical bits. Choose any one nonzero parity f of a block. Call its output bit y and the four check parities x. For each nonzero four-bit u compute y XOR (u dot x) into the output by toggling transversal block CXs from the checks, and apply a noisy inverse T phase to that parity. Reuse accumulated toggles, return to zero and read checks in X. The resource injection from [the previous pass](TOE_20261216_DENSITY_AND_FAULTS.md) implements those rotations given raw states and corrections. For x nonzero the 15 parity values sum to 8-y. For x zero they sum to 15y. The inverse phase therefore leaves a positive T phase on y in both cases, independent of the check and spectator bits.

A pulse phase error contributes syndrome u and output flip in the phase basis. A contiguous burst is detected if its columns XOR to nonzero. The following schedule costs 20 block CXs excluding injections, or 560 physical transversal CXs.

**1, 3, 7, 6, 14, 10, 11, 2, 4, 5, 9, 13, 15, 12, 8**

All 119 nonempty proper linear intervals are detected. The full batch is always invisible with an output error. The 15 proper prefix positions including the empty prefix are distinct. The solver exhausts tours starting and ending at zero in the toggle metric. At least 16 toggles are needed and all lengths are even. No solution exists at 16 or 18. This optimality is for this parity network with one visit per nonzero column, no extra syndrome bits and a requirement to detect even harmless bursts as well.

The [exact probability propagation](toe_20261216_burst_factory.json) uses 32 states. A post-CX phase fault on check j contributes bit j, a phase fault on the target contributes the current parity mask with output bit set, and a joint fault contributes their XOR. Each occurs with probability g/3. Four check readouts flip independently with rate g. Pulse errors are independent at .01 plus probability .01 of one additional uniformly chosen proper burst. All errors compose by XOR.

| g | 20 toggles, conditional output error | Reflected Gray order, 16 toggles |
|---|---:|---:|
| 0 | .00008805 | .00033178 |
| .0001 | .00023396 | .00040928 |
| .001 | .00155547 | .00111316 |

Gray misses 15 proper intervals, three harmful. The extra gates lose at the highest tested g. With all additional errors disabled both recover the prior .00003609 conditional result. The first JSON case is this control. The present model includes logical phase faults and measurement flips. It excludes general physical Pauli faults, leakage, coherent faults, faulty feedforward and resource preparation correlations beyond the specified burst. No end-to-end threshold follows.
