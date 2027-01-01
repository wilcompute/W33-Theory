# An intensive-rate ground-state bound for the Heawood cover

This addresses the J/N case explicitly left open in [the Life 0.208 assembly report](../reciprocal_vacuum_geometry_20270101/assembly/README.md). Keep exactly its spanning tree, uniform labelled cover basis, eight cotree permutations, dimensionless energy E=−Tr sqrt(1+BᵀB/4) and bare geometry Hamiltonian. The graph is a finite N-sheeted cover of the Heawood graph. Each T_j,ab transposes two entries of permutation j. Write

    H = E + (J/N) sum_j L_j,     L_j = sum_(a<b) (1−T_j,ab).
    K_j = <ψ,L_j ψ>,    k_j = K_j/N².

In this convention the attempt rate per entry stays finite. Statements concern the law |ψ|² of a ground-state measurement of geometry, including the choice of a uniformly random graph vertex.

* For fixed J > 0.008945, every fixed-radius ball is a tree with probability tending to one. The ground energy per sheet tends to the cubic-tree value.
* For 0 ≤ J < 0.007906, local convergence to the cubic tree is impossible. Some fixed radius has a nonvanishing expected fraction of non-tree neighborhoods.
* There is no claim of a unique transition inside the intervening interval. Neither result selects three-dimensional space or proves connectivity. The mobile quantum matter Hamiltonian and geometry-dependent hopping amplitudes are outside this argument.

## 1. Kinetic cost of a closed word

Along any subsequence take a further subsequence with all eight k_j converging, denoting the limits by k_j as well. They are bounded because each switch has norm at most two. Reduce a fixed cyclic nonbacktracking base walk to its cotree letters, ignoring tree edges. This word is nonempty and freely reduced even cyclically. Otherwise the interposed tree segment would have to backtrack. The lifted walk closes on precisely the fixed sheets of this permutation word.

If j occurs once, rotate the word to place j last. Conditional on all other permutations, closing asks a single entry to take one prescribed value, for each initial sheet. The limiting expected fixed fraction is at most 2 k_j. For arbitrary reduced words a bound is 2 sum_j m_j k_j with m_j the occurrence counts.

Here is the switching proof, including the constant. Follow the word from each sheet until its first repeated sheet at the cotree level. The next query at position r is fresh as long as the previous sheets are distinct. A forward query is an unexposed row, an inverse one an unexposed column. Reusing the just traversed entry would require immediate cancellation. For a collision, interchange the queried entry with an unused entry of the same permutation such that the new answer avoids all previously seen sheets. At least N−2l choices work for a word of length at most l and N>2l. The prefix and pivot stay unchanged. Given the new configuration and starting sheet, there are at most l reverse choices, since the old answer was among the earlier sheets.

For each such directed switch P to P' use

    |ψ(P)|² ≤ (1+η)|ψ(P)−ψ(P')|² + (1+1/η)|ψ(P')|².

At a fixed word position, the prefix permutation maps starting sheets bijectively to pivot indices. For each specified pivot and unordered configuration pair, only one direction can occur, from collision to no collision at this position. Both swapped endpoints could be pivots. Thus the difference sum over configurations and starting sheets is at most 2 K_j, using K_j as the sum over undirected configuration edges. The inverse-query case uses the same edges. Divide by N(N−2l), giving a second term bounded by (1+1/η)l/(N−2l). First let N grow, then η decrease to zero, and sum over positions. For a single-occurrence letter bypass the first-collision test entirely: preserve the other letters and avoid just the prescribed final answer. This proves the sharper bound simultaneously for every such letter, hence the minimum over them.

## 2. A signed energy expansion

Let A be the bipartite adjacency and D the oriented nonbacktracking matrix of the cover. The identity for sqrt(1+y)−1 is the integral over t≥0 of log(1+y/(1+t²)) divided by π. Apply it to BᵀB/4, equivalently using det(I−iA/(2 sqrt(1+t²))). Put

    r=1/(sqrt(1+t²)+sqrt(3+t²)),   I_l=integral r^l dt / π.

Then r/(1−2r²)=1/(2 sqrt(1+t²)). The [Ihara–Bass determinant formula](https://arxiv.org/abs/1706.00851) at i r converts the logarithm to a graph-independent term plus log det(I−i r D). The graph-independent energy per sheet equals e_tree, as is also seen by the uniform tree limit. Thus exactly

    E−N e_tree = sum_(l even ≥6) (−1)^(l/2) I_l Tr D^l / l.

The series divided by N is uniformly absolutely convergent since 2r(0)<1 and the base has 42 directed edges. Each term counts oriented marked base walks weighted by fixed-sheet counts. Drop positive terms for a lower bound. This retains only l=2 mod 4.

## 3. Charging negative terms to the eight generators

bounds.py enumerates the 336, 1680 and 31248 marked words at lengths 6,10,14. Each has at least one cotree letter used once. For each set S of such letters collect weight w_S=2 I_l/l per word. The bound on the possible energy decrease per sheet is sum_S w_S min_(j in S) k_j. Write each minimum as the integral over z≥0 of the indicator S contained in {j:k_j≥z}. It follows that a valid coefficient multiplying sum k_j is

    max_(nonempty T) [sum_(S contained in T) w_S] / |T|.

Enumerating all 255 subsets gives an upper bound 0.008821, with the full set extremal. For longer negative lengths use the general word bound. Edge transitivity of the base gives each cotree edge total occurrence count l Tr D_base^l / 21. The remaining coefficient is at most sum 2 I_l Tr D_base^l / 21, below 0.000124. These estimates are rational upper bounds, rounded outward. The code recomputes the base traces from the ±3, ±sqrt(2) spectrum. covers.py also checks them directly up to length 32 and diagonalizes all 256 two-sheet configurations together.

To reproduce the integration certificate set r0=(sqrt(3)−1)/2. Invert the change of variables r=r0 x and integrate by parts. Then

    I_l = l r0^(l−1)/(2π) integral_0^1 x^(l−2) sqrt(1−x²) sqrt(1−4r0^4 x²) dx.

The first square root gives Catalan moments after division by π. Bound the second by its degree-seven series in 4r0^4 x² and a geometric tail. The interval for r0 is verified by squaring. For even l≥6 the bound I_l≤r0^l follows by dropping the second root and using the decreasing l-weighted Catalan moments. Lengths after 80 are covered by 42(2r0)^82/(1−2r0) before applying the coefficient 2/21.

## 4. Sandwich and physics boundary

The uniform quantum amplitude has zero kinetic energy and trial density e_tree+o(1). The preceding lower bound for a ground-state subsequence is e_tree+(J−0.008945) sum k_j. Above the threshold each k_j therefore vanishes. The fixed-word estimate excludes every bounded cycle density, proving the claimed local limit by bounded degree. It applies to any normalized near-ground sequence with o(N) energy excess as well.

Conversely the basis vector with all eight permutations identity has density e_H+4J(1−1/N), with e_H the isolated Heawood value. The signed series on one sheet gives (e_tree−e_H)/4 > 0.007906. Below this value the trial state beats every locally tree-like sequence, because the energy functional is continuous in that local limit and kinetic energy is nonnegative. The same proof gives a nonzero lower bound on a finite-radius defect density by truncating the absolutely convergent series.

At fixed positive temperature an independent entropy test is available. A geometry Hamiltonian of spectral width O(N) has diagonal Gibbs probabilities bounded by exp(O(βN)) times the uniform law. A positive density of bounded-radius defects forces linearly many vertex-disjoint short cycles. For a fixed length cutoff, choose a sufficiently small fraction m/N of disjoint cycles. Order and mark the m cycles, choose projected paths and starting sheets in at most (C N)^m ways, and expose their lifts in the uniform full matching gauge. Disjointness and simplicity make each closing query fresh with at least N/2 unused images, so the probability bound is (2/N)^m. Divide by m! to remove ordering. This beats exp(O(βN)) for fixed β, even for noncommuting kinetics of extensive width. Hence the low-J ground-state result need not persist when the thermodynamic limit is taken first at positive temperature.
