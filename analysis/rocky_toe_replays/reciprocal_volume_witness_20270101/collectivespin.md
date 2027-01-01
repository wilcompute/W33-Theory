# Collective spin is a direct interval comparator, but entangled direction records change the geometry

Builds directly upon Life 0.165 `clockunwrap.py`: two independently sampled pure null direction records have singlet probability p, and for an ideal classical exchange history τ²=4T²p. Related primary work already establishes a pair-singlet/Minkowski-metric correspondence: [On Lorentzian symmetries of quantum information](https://arxiv.org/abs/2604.07471). We investigate a distinct collective observable, its fluctuations, and its quantum correlation ambiguity. The primitive direction-qubit encoding and the spacetime interpretation of the classical labels remain assumptions.

Let N actual direction qubits, with one spin half per null substep. Rather than draw two independent random indices with replacement, measure the sum of all unordered pair singlet projectors in one collective measurement:

    Q = 8 sum_(i<j) P_s(ij)
      = N(N+2) I − 4 J²,
    J = (1/2) sum_i σ_i.

This exact collective spin identity follows from P_s=(I−σ_i·σ_j)/4. A pure product of direction records has each n_i a unit vector, so

    <Q> = N² − |sum_i n_i|² = τ².

This is unbiased for the **squared Minkowski endpoint interval**, not the elapsed time of a bent null trajectory and not an unbiased estimator for τ itself. The operator is a direct Casimir measurement rather than the earlier supplied history-preparation projector. Individual pair projectors do not all commute; this is an observable of the sum, not a prescription to simultaneously measure each pair.

The spectrum is exactly N(N+2)−4j(j+1), j=N/2,N/2−1,..., with multiplicity (2j+1)[C(N,N/2−j)−C(N,N/2−j−1)]. The executable compares all 508 eigenvalues for N=2..8 against independent full pair matrices.

## Exact noise law

For product states and a_ij=n_i·n_j, p_ij=(1−a_ij)/4, the variance is

    Var Q = 64 sum_(i<j) p_ij(1−p_ij)
            + 8 sum_i sum_(j<k, j,k != i) (a_jk−a_ij a_ik).

Disjoint pairs factor; the overlapping term uses the Pauli anticommutator rather than replacing sequential noncommuting measurements with a classical joint distribution. Sixty-three independent pure products verify both moments against direct quantum matrix expectation.

For a balanced repeated regular tetrahedral sequence, sum n_i=0 and sum n_i n_i^T=(N/3)I. The overlap sum simplifies: sum_(i<j) a_ij=−N/2, sum_(i<j) a_ij²=(N²/3−N)/2, and Var Q=2N²+2N+4 sum a². Thus

    <Q>=N², Var Q=(8/3)N², relative SD of Q=√(8/3)/N.

At N=256 the relative standard deviation is .00637888. The collective measurement uses N physical record qubits; the scaling is not a general metrological advantage over every observer with the entire classical history, and a physical implementation of collective spin readout is still required.

## Entanglement invalidates identifying the single-record density with a spacetime interval

For N=4 the GHZ state and a product of two singlets have identical one-record marginals I/2 but Q eigenvalues 0 and 24. Using the mean direction alone would predict 16 for both. The absolute maximum Q=N(N+2) exceeds the classical fixed-count bound N², attained on total spin zero for even N. This spin-zero multiplicity is Cat_(N/2), e.g. 2 at N=4, 14 at N=8, 6564120420 at N=40. The difference is a genuine pair-correlation term, not an experimental superluminal/proper-time claim. An arbitrary entangled state cannot be interpreted as a classical collection of simultaneous definite null direction records merely by taking its one-site marginals.

The time comparison thus connects to the familiar Schur-Weyl/Catalan singlet spaces but sharply separates **classical exchange geometry** from quantum correlation contributions. A physical coarse graining, dynamical restriction or operational interval definition is needed to reconcile those quantities. In particular Q is not claimed to be boost invariant under fixed-count common nonunitary spinor filters; a genuine oriented filter-congruent invariant is analyzed in volumecode.py.
