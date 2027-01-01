# Local exchange and what it can generate

## Replace the global state projector

At v choose root v or a claim v to an incident neighbor u. Both endpoints cannot claim the same edge. For each directed port put the positive outer product of t times root minus claim at v, gated by u not claiming v. Add a unit penalty per mutual claim. Here 0 <= t <= 1. Each forbidden pair is frozen until the end of the evolution under these terms, so illegal sectors cost at least one. In the legal sector, clearing claims connects everything to roots. The unique zero state has amplitudes equal to the product of occupied t values by the edge equations.

This is the port basis behind the incidence minors in the coherent growth problem. Each column in the stacked identity and incidence matrix selects a distinct row. Mark all non-tree edges by independent phases at the later endpoint. Equal row set and phase exponents imply that alternative assignments differ by cycles on unmarked edges, impossible on a tree. The signed permutation and incidence factors specify the diagonal signs in the minor convention. A fixed unphased seed with cycles requires excluding internal directed cycles since reversing the first such cycle cancels its term. In match.py the five-vertex example drops from 1950 to 1902 terms. The two-site theorem below uses the tree convention. A cyclic seed requires an additional constraint. The change to sorted signed row labels has not been compiled locally.

## Uniform lower bound on the gap

For positive t use the reversible single-site heat bath at rate one per vertex with conditional weights 1 and t squared. Give single-site changes length 3/4 between root and claim and 1 between claims. Use shortest path distance. Couple neighboring configurations. Refresh at the differing site erases the difference. At most one other site is affected for a root change and two for a claim swap. Each affected conditional distribution gains or loses one option of weight x at most one. If other nonroot weights sum to S, maximal coupling adds expected distance at most

    x (3/4 + S) / ((1+S)(1+S+x)) <= 3/8.

The bound follows by maximizing x at one and expanding. For a mismatch, clear or change the neighbor on the side allowing the extra option before changing the original site, so the path stays legal. The net contraction rate is at least 1/4 in both cases. Path coupling extends this infinitesimal estimate to all pairs by concatenating shortest paths. Exponential contraction of the Lipschitz seminorm on a nonconstant eigenfunction gives gap at least 1/4. At each site the star of outer products has Gram matrix I+t t-transpose on allowed claims. Its nonzero eigenvalues are at least one, so it dominates the symmetrized heat bath projector with the same kernel. Continuity covers zero weights. parent.py checks small ramps.

At unit weights any specific claim at a degree-d vertex has probability at least 1/[2(1+d)]. Clear the possible reverse claim to root, a map with at most two preimages, then condition on the other sites. The argument iterates for mutually compatible prescribed claims with distinct sources. For two marks of degree at most 12 this gives p at least 1/676 for a single specified pair, or 1/169 for four disjoint compatible alternatives. This degree bound must hold at measurement. If a supplied disagreement penalty projects onto these events, its addition raises the energy by at least p/5. Indeed replace the parent by one quarter times the complement of its ground projection. The two-dimensional block of the sum has trace 5/4 and determinant p/4, and the remaining spectrum is at least 1/4.

## Reversible growth

tower.py joins level j to j+1 by a unit graph edge for appending a root, reversible only when no old site claims it. Graphs come from a supplied nested sequence, each new site with at least one old neighbor. Every old configuration has at least two extensions. Thus level sizes Z grow by at least two. At unit weights the finite tower has a uniform zero state and final-level probability above one half.

For level averages m, telescope m_j-m_N. After multiplication by sqrt(Z_j), each difference at k >= j has relative coefficient at most 2^(-(k-j)/2). The triangle inequality in l2 gives

    sum Z_j |m_j-m_N|^2 <= C sum Z_j |m_j-m_(j+1)|^2
    C = (1-1/sqrt(2))^(-2).

The rightmost sum without C is bounded by twice the birth energy plus twice the sum of within-level squared deviations by inserting the mean on the injected copy. The deviations cost at most four times within-level energy. Using m_N as a trial constant gives tower gap at least .25/(1+2C), about .01028 independent of height. The six-level example has gap .3371. The classical walk from the small end spreads toward larger levels. The quantum echo returns to the start. A boundary condition and a growing record still matter for an arrow.

reversible.py unprepares and prepares by completion counts in 431 controlled rotations in the test case. Exact frontier-only attachment fails even on a path. Counting by the endpoint choice gives Z_1=1, Z_2=3 and Z_n=3Z_(n-1)-Z_(n-2). The distant endpoint root marginal 1-Z_(n-1)/Z_n changes at every step, impossible for a unitary supported only near the new end. signs.py uses a static three-site clock to shift disagreements into initialized trits. Arbitrary residual histories in its example already need 84 states for two blocks where four trits supply 81. Reversibility does not erase storage costs.

## Subdivision and curvature

For a pinned connection Laplacian insert a star with pivot lambda, positive barycentric b summing to one, spokes g_i=lambda b_i/2 and pin lambda/2. Reduce old pins by g_i/2 and old conductances by g_i g_j/lambda, subject to positivity. In a flat gauge the added diagonal is g_i squared over lambda and the off-diagonal change is g_i g_j/lambda. Schur elimination exactly cancels both. Subtract log lambda from log determinant per insertion. refine.py checks nested insertions and perturbs a spoke phase. The response is even under conjugation and has estimated small-angle coefficient .006930, reaching .020576 at a third turn. This is connection holonomy sensitivity. A metric curvature action with Einstein dynamics has yet to be derived.

Related background on connection determinants and on discretization independence includes [Kenyon](https://arxiv.org/abs/1001.4028) and [Bahr and Dittrich](https://arxiv.org/abs/0907.4323). The calculations here concern the specified finite operators.
