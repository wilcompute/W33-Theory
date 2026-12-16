# Eight W33 experiments and a neutral reconstruction theorem

16 December 2026. See the [inverse proof and numerical assumptions](TOE_20261216_INVERSE_PROOF.md) and [previous four-plane calculation](TOE_20261216_FOUR_PLANES_AND_DISTANT_RESPONSE.md). The strongest conclusions here concern a specified finite graph and Hamiltonians. The calculations do not derive space, time, a universal light speed or particle interactions.

## 1. When are four coordinates sufficient?

Take the four centered incidence columns from the five index-one classes. The archived all-harmonic sixth-order D has a positive 69-dimensional orthogonal complement. To ask a dynamics question I **added** a unit-mass law, second derivative of q plus 10^6 D q equal to zero on the neutral space. The scale is arbitrary. In orthonormal coarse and hidden coordinates let A,B,C be the diagonal coarse, off-diagonal and hidden blocks of this rescaled coefficient. With hidden initial displacement and velocity zero, eliminating the hidden variables yields a causal integral of earlier coarse displacements. Its kernel and reduced inverse propagator are

\[
 K(t)=B C^{-1/2}\sin(t C^{1/2})B^T,\qquad
 W(s)=s^2 I+A-B(s^2 I+C)^{-1}B^T.
\]

The convolution enters with a minus sign on the left of the equation. Nonzero hidden initial data contribute an additional forcing term. [Memory computation](toe_20261216_memory.py) uses archived interval midpoints, checks the block inverse at s=0.4+0.7i to below 3 × 10⁻¹⁵ in Frobenius norm, and records time-domain discrepancies with static elimination. The unit-mass interpretation has one unstable direction with dimensionless growth rates about 0.245 or 0.336. Indefinite stiffness alone does not produce a physical time direction. Time already enters the assumed equation.

A different, purely combinatorial test uses the nearest-neighbor adjacency A on the 74 regular sites. Starting with the same four columns, append successive A images until the span stops growing. Exact rational elimination gives identical growth in all five cases.

| Operator | Dimensions at successive stages | Extra coordinates required |
|---|---|---:|
| A | 4, 8, 12, 14, 14 | 10 |
| P A on neutral states, P subtracts the mean | 4, 8, 11, 13, 13 | 9 |

[Exact matrices](toe_20261216_cone_results.json) satisfy AT=TD in the selected cyclic basis T, using the appropriate operator in each case. The minimal invariant subspace containing the chosen inputs is the cyclic span. Thus nine additional scalar amplitudes suffice and are necessary for this projected adjacency closure. This conclusion does not transfer to the sixth-order operator. Projection is spatially nonlocal.

## 2. Edge 39, cancellation and an exact four-mode channel

[The 31-class scan](toe_20261216_selector_results.json) looks for separated dipoles with four cross entries forced to vanish by the rectangular or zero Gram criterion. Exactly four classes have two such pairs sharing one edge. These are precisely the earlier four isospectral representatives, together covering 77,760 matchings. The common edge equals the incidence joining edge in each. Three other classes have a joining edge without this pattern. An optical four-path signature alone has little specificity. In the native example all 139 regular edges admit such a probe, edge 39 has 12 choices and the maximum is 67. The scan tests sufficient zero conditions, without assuming these exhaust every cancellation in other graphs.

An independent route starts from the four **positive** pairs via a low center in the all-harmonic distance-two calculation. All four meet at vertex 70. Their other ends form the set 42,47,61,67. Restricted to these four columns, A⁴−6A²+6I has exact rank three. The resulting unique launch up to scale is

\[
 x=e_{42}-e_{47}-e_{61}+e_{67}.
\]

The same x is the difference of the regular neighborhoods of the low sites 23 and 34. The mutually orthogonal columns x, Ax, (A²−3I)x and (A³−4A)x have squared norms 4,12,12,24. In their normalized basis the graph acts exactly by

\[
 J=\begin{pmatrix}
 0&\sqrt3&0&0\\
 \sqrt3&0&1&0\\
 0&1&0&\sqrt2\\
 0&0&\sqrt2&0
 \end{pmatrix},\qquad
 \det(\lambda I-J)=\lambda^4-6\lambda^2+6.
\]

[Chain certificate](toe_20261216_dark_results.json) · [Launch and switch simulation](toe_20261216_readout_results.json) · [Quartic controls](toe_20261216_quartic_results.json)

Among 31 marking classes, 15 admit this quartic on at least one same-side low-neighborhood difference. Twelve have a four-dimensional combined span and three have dimension eight. The other 16 give no hit. This is not a unique native fingerprint. The chain is positive under restriction of the native sixth-order form, with exact minors and a leakage witness. It is different from the four-coordinate index-one construction.

The native marking involution fixes vertices 9 and 70 and negates each chain column. It has 31 odd dimensions on regular sites. More generally 51 links have both endpoint rows of the entire chain basis zero. Arbitrary Hermitian weight changes on any subset of those links leave the chain evolution unchanged. Independent rational controllability tests give a seven-dimensional maximal adjacency-invariant subspace silent on all 51 links, including the chain. For edge 39 alone the silent dimension is 58. These counts come from the orthogonal complement of the cyclic span generated by the controlled endpoints.

In the simulated ten-flip background below, at hopping time 1.90321 the final normalized chain port has probability about 0.641879 for the launch x/2. Blocking, inverting or applying a quarter-phase to edge 39 gives state error below 2 × 10⁻¹⁵ relative to the four-mode prediction. Performing the same interventions on edge 2 gives probabilities 0.60949, 0.48057 and 0.56260. The time was selected numerically on a bounded interval. The exact invariance holds at all times.

## 3. Eighth order and the limits of the reduction

All 2,701 native off-diagonal entries have all-harmonic enclosures. See [the proof](TOE_20261216_INVERSE_PROOF.md). The diagonal computation reaches K=6 with 296,913,354 multiset evaluations. The maximum absolute change between consecutive diagonal arrays falls from 6.56 × 10⁻⁹ at K=2 to 1.12 × 10⁻¹² at K=6. The native neutral eighth-order negative count is 14 at K=1 and 17 at each of K=2 through 6. This stability does not bound the 74 remaining tails.

For each index-one class the full matrices through degree eight were evaluated at K=1,2,3. At K=3 the isolated eighth coefficient already has indefinite hidden block, with 10 negative directions for marks (0,4,8), (0,4,32), (0,53,57), and 11 for (0,4,18), (0,17,21). A Schur complement there is stationary elimination, not minimization.

For the formal combination D4 + x D5 + x² D6 + x³ D7 + x⁴ D8 the first three classes have positive Bernstein control matrices on [0,8] at K=3. In the latter two the hidden block has one negative direction at x=8 at both K=2 and 3, even while the stationary four-coordinate form is positive. The four-dimensional projection can therefore miss an instability of the truncated model. No physical transition follows without controlling all remaining orders and harmonics.

[Diagonal sequence](toe_20261216_diagonal_results.json) · [Finite comparisons](toe_20261216_memory_results.json)

## 4. Beyond 49,133 basis states

[Shell solver](toe_20261216_shell.py) starts from the earlier radius-two flux basis. It adds connected triples of signed unit shifts, then all mixed double and single shifts on distinct links. Repeated links are allowed in connected triples. These nested spaces are selective enlargements and omit generic disconnected triples. Every shift connecting two retained states has |k|≤6 by reading any octagon containing its link. This gives the full projected Fourier operator in each space. Spectral coordinates use a numerical QR pivot selection as in the earlier solver.

The table gives the energy change for a 0.25 alternating regular twist at x=8 and the projected untwisted gap at the largest size.

| Marking | 49,133 | 63,511 | 157,783 | Largest-space gap |
|---|---:|---:|---:|---:|
| [Native](toe_20261216_shell_59_93_139_results.json) | 0.037808 | 0.041244 | 0.040956 | 101.333 |
| [0,4,8](toe_20261216_shell_0_4_8_results.json) | 0.037822 | 0.041205 | 0.040917 | 98.189 |

All sampled twists cost energy at x=1,8,16. The nonmonotone shift shows why convergence of energy differences needs a separate argument. Projected residuals do not bound omitted-space errors. No phase transition was established.

## 5. A propagation bound depends on the update law

[Propagation code](toe_20261216_cone.py) compares two dynamics on the same graph. A reflection coin followed by one edge traversal on directed arcs gives a unitary discrete walk. From a uniform outgoing launch every vertex at distance d receives positive probability at tick d, with exactly zero earlier. A shortest path never backtracks and all such amplitudes have the same sign. But the native graph also has 66 independent stationary circulation states. Antisymmetric flows with zero outgoing sum pick up one minus sign from the coin and one from reversal. Thus one edge per tick is a support bound and is attained by some inputs, while others remain stationary.

For continuous adjacency evolution, the earliest nonzero Taylor term at distance d is (−it)^d times the number of shortest paths divided by d!. Thus there is no strict positive waiting interval at a fixed distance. For native diameter six, at t=0.1 the computed probabilities range from 4.31 × 10⁻¹⁶ to 1.29 × 10⁻¹⁵. No physical distance or clock calibration was introduced.

## Three additional experiments

### Magnetic phase control

The unmodified 37 by 37 bipartite block has rank 25 in all 31 classes, giving 24 adjacency zero modes. A single link change raises block rank by at most one. [Exact determinant checks](toe_20261216_detours_results.json) give 12 sign flips reaching full rank for every class, which proves minimality. Varying one link phase z after lifting yields a determinant a+bz. On the native unrestricted 12-flip background eight choices wind around zero, 66 touch zero and 65 give zero winding without touching. Winding here concerns a finite determinant loop, without any bulk topological claim.

Impose the 51-link restriction instead. Among the rows that cannot change, two independent relations force rank at most 35. Flipping links 9,12,16,23,38,42,53,100,110,114 reaches 35. These ten changes lift 20 zero modes and are minimal for that target. Varying edge 39 now leaves a 35-minor equal to −512(1+z), since it is affine, equals −1024 at +1 and vanishes at −1. At −1 the block has rank 34. Thus a phase inversion changes the full adjacency nullity from four to six while preserving the four-mode channel exactly. The control sets for unrestricted and restricted lifting are different.

### Classical erasure versus quantum loss

[Erasure test](toe_20261216_detours.py) enumerates independent triples of row types in each original four-column charge frame. A maximal set of vanished coordinates is a hyperplane section because any smaller-rank annihilated set can be extended to rank three. The minimum nonzero support is four in all five cases. Any three known coordinate erasures permit exact linear reconstruction in the noiseless classical problem. For a single photon, the compressed single-site loss effect is a nonzero rank-one matrix at every site. It cannot be scalar on a four-dimensional code. Even one such loss fails the exact quantum correction condition for this encoding.

### A three-shutter null test

Switch the internal edges (9,70), (13,49), (27,73) and retain the fourth branch between ports 3 and 21. Sum output probabilities over eight shutter settings with sign (−1) to the power of the number of closed shutters, including the all-closed background. A fixed linear sum of independent path amplitudes has identically zero third difference by quadraticity. For actual graph deletion, exact walk counts through length 18 give a first term t¹²/80640. The computed third difference is approximately 5.29 × 10⁻⁶ at t=1 and −0.00337 at t=3. This ordinary unitary counterexample is a warning against inferring a violation of the Born rule when the shutters change the Hamiltonian.

## Replay

Run from analysis with Python, SciPy, NumPy, SymPy and g++ with OpenMP. The archived files allow individual postprocessing checks without rerunning the large sums. Regenerated floating-point residuals may vary.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=6
python toe_20261216_multi.py 59_93_139 4
for marks in 0_4_8 0_4_32 0_53_57 0_4_18 0_17_21
do
    python toe_20261216_multi.py "$marks" 3
done
python toe_20261216_diagonal.py
python toe_20261216_second.py
python toe_20261216_near.py 24
python toe_20261216_near_bounds.py
python toe_20261216_selector.py
python toe_20261216_memory.py
python toe_20261216_cone.py
python toe_20261216_quartic.py
python toe_20261216_dark.py
python toe_20261216_readout.py
python toe_20261216_inverse.py
python toe_20261216_detours.py
python toe_20261216_shell.py 59_93_139
python toe_20261216_shell.py 0_4_8
```

Linux ran the harmonic engines and native enlarged solver. Windows ran the 0,4,8 enlarged solver, independently replayed the rank, memory, propagation, erasure, optical and inverse checks, and used the Linux sums for the adjacent bounds. No hardware measurements were made.
