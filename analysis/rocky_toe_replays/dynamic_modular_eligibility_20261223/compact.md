# Exact virtual common-branch order and general cut-integral tunnelling bound

## Context
Continues [finite local modular penalties](https://github.com/wilcompute/W33-Theory/blob/19a975c99f6272481f7f6b74bf33fdd1c3007f6c/analysis/rocky_toe_replays/native_exchange_eligibility_20261223/compact.md), [local neutral exchange](https://github.com/wilcompute/W33-Theory/blob/daf701e121430647c74fe49c3719522864a9acd1/analysis/rocky_toe_replays/local_neutral_exchange_20261223/LOCAL_NEUTRAL_EXCHANGE.md), and [polar cut gas](https://github.com/wilcompute/W33-Theory/blob/ff3c3eed89ea5a87a44a15841a5c9ddb80fd9734/analysis/rocky_toe_replays/polar_fugacity_arithmetic_20261222/POLAR_CUT_GAS.md). Hard local modular neutrality excludes common branch transitions by bounded local moves; finite penalties allow paths but prior path upper was not optimal. Derive exact minimal order in explicit unit-translation gate models, and an independent generalization of the earlier Catalan collective-tunnelling law using fractional spanning-tree packing. The fully unrestricted fixed-penalty Coulomb theorem is still open.

## 1. Exact modular-flow minimization equals graph median distance

Let Y be any connected graph on N vertices. Oriented incidence B1 acts on edge residues b in Z_N. A common branch increment n→n+1 changes final modular divergence demand by the all-ones vector. Allow initial and final representative of their valid affine flow classes. The least number of separate unit cyclic edge translations needed is

    c(Y) = min_{B1 shift = 1 mod N} sum_e dist_ZN(shift_e,0),

since each unit edge operation changes one residue by ±1. We prove the exact identity

    c(Y) = min_root sum_v dist_Y(root,v).

First, any feasible shift's support is connected: sum modular vertex demand over an entire connected support component S yields |S|=0 mod N. Proper nonempty S is impossible. Second, there exists an optimal flow supported on a tree. Take an optimal shift with minimum support size. If support contains an undirected cycle, change all oriented entries around that cycle by a common circulation parameter t mod N, with signs according to orientation. This keeps divergence fixed. Its cost is a sum of circular absolute-distance functions of t. On the real circle (length N), each summand is piecewise linear, slope jumps UP at a zero entry and DOWN at its antipode. A global minimum can be chosen where one entry is zero: any strict minimum requires an upward jump, while a constant plateau of minima continues to a zero breakpoint (or function is constant). Since the original residues are integers, such zero candidates are integer t; thus continuous and discrete minimum coincide. Choose one and cancel at least one occupied edge without activating any edge outside the old cycle. This contradicts minimal support. The connected acyclic support is a spanning tree.

On a tree, each edge separates sides of cardinality k,N−k. Its residue is ±k, so its cost is min(k,N−k). Choose a tree centroid r (each component after removing r has size <=N/2); every edge's smaller side is then away from r. Summing edge costs is exactly sum_v dist_T(r,v). This is >= min_s sum_v dist_Y(s,v). Conversely, a BFS spanning tree rooted at a minimizing graph vertex s has sum_v dist_T(s,v)=graph median. Its modular flow obtained by routing one unit from s to each vertex has cost no greater than this sum, and hence by lower bound exactly equal. This proof avoids assuming integer flow lifts have only one sink: optimal tree support enforces the result.

For general common increment q, g=gcd(q,N), support forest reduction still holds; every component size must be divisible by N/g. The exact optimization is over forests of such balanced components with edge cost dist_ZN(q·k,0) for each edge cut k inside its tree. Thus c_q>=g(N−g), since each nonzero edge costs at least g and a forest has at most g components. At q=N/2 (N even), equality iff perfect matching exists (support components all size two). The q=1 median equality is especially sharp.

The replay independently exhausts all fundamental circulation cosets in 48 small connected graph fixtures (2,695 total flow assignments) and checks the optimal cost equals graph median in every fixture.

### Native exact operation count

From the previous actual-fibre alignment certificate at [compact_alignment.json](https://github.com/wilcompute/W33-Theory/blob/854d1febfa69080bbc98c5a0c131dcf4e6389156/analysis/rocky_toe_replays/compact_polar_gauge_20261222/compact_alignment.json), sum distances in the five vertex types are:

    frame    115300
    cell     124394
    point    102686
    flag     142628
    triangle 142500.

These are full symmetry orbits under the split binary orthogonal group: Witt extension gives transitivity of each singular rank and nested flag; for local triangles at a codimension-two cell, induced action on the 3x3 rank-two grid is the row/column permutation and interchange group, transitive on perfect matchings. Thus a point root is a genuine global graph median, not merely a sampled best root.

Exactly 102,686 unit edge shifts are necessary and sufficient for the common +1 event. The number of n-unit increments independently required is at least N=27,360. If separate primitive unit n increments and b translations are the only operations changing those labels, minimum total operation count is

    D_separate = 130046.

It is attained by incrementing each n once and routing its unit divergence failure toward the median root along its BFS tree, keeping at most two modular violations and n binary throughout. This matches the earlier finite-penalty path construction, but optimizes its root and now proves lower bound against every alternative (including nonmonotone operations and arbitrary endpoint affine flows). The earlier 169988 flag-root path was merely an upper bound.

If the primitive alphabet additionally permits simultaneous n_v increment and adjacent unit b translation, while separate shifts remain available, the native distance is exactly

    D_combined = max(N,c)=102686.

For each nonroot vertex, combine its increment with the first edge shift on its path to root. Combine the root's increment with the last edge shift of a depth>=2 path (distinct from first shift). This keeps at most two violations. If every BFS distance <=1, use one extra root increment; in that case c=N−1 and max(N,c)=N. Combined route proof and 48 replay fixtures confirm both operation counts. The order depends explicitly on the primitive gate model; larger-support operations or distinct diagonal branch registers could evade it.

## 2. Leading virtual perturbation order in supplied binary modular rotor model

Supply binary n (two neighboring common branches) and modular edge shifts b, with diagonal H0=J sum_edges(n_u−n_v)^2 + Delta number of nonzero modular Gauss violations. Take J,Delta>0. Quotient edge-cycle translation redundancy or restrict to uniform affine-flow states, giving two zero-energy common branches. All noncommon binary configurations have a nonempty proper cut (native min cut 4), and at least one modular violation because n sum is between 1 and N−1. Uniform n with invalid b has at least two violations as their total is zero. Thus gap to complementary sector is at least

    gamma = min(4J+Delta,2Delta).

Supply stoquastic local hopping V=-h times sum of unit binary flips and ±1 edge shifts. Those translations commute with the face-cycle translations and preserve the quotient. Every shortest path between ground sectors avoids the entire ground space at intermediate steps (all endpoint representatives have same minimal distance lower). In the Feshbach perturbation series, no offdiagonal term is possible below degree D_separate, whereas at degree D_separate at least one path exists. All such path weights have the same nonzero sign and positive denominators at E=0, so no leading cancellation: leading offdiagonal term occurs at EXACT degree 130046 in this supplied model. If additionally including simultaneous adjacent n+b translations, replace degree by D_combined=102686. These are Hamiltonian comparators for branch labels, not a derived quantum transfer matrix of the continuum compact gauge action.

There is an explicit conservative finite-system bound. For separate moves, ||V||<=v=h(N+2E), with E=85050. Pick energy parameter |z|<gamma. If q=v/(gamma−|z|)<1, expand the Q-sector resolvent and use the exact degree lower. Then

    ||P1 H_eff(z) P0|| <= v^D / [(gamma−|z|)^(D−1)(1−q)].

Here P0,P1 denote the two common branches and D the respective graph distance. For combined moves choose v from the increased number of bounded generators. The same result holds if H0 includes additional nonnegative diagonal terms vanishing on the two common branches. This is a norm-controlled finite-graph small-h expansion; note the crude norm v is extensive and does NOT prove convergence for fixed local h as N grows. The perturbation order and path existence themselves are exact for this comparator independently of convergence. No claim that observed monopole mass or real-time transition rate equals this bound.

## 3. General exchange-history coefficient as a graph integral

To isolate the gradient contribution independently, use a different effective comparator: binary n flips only, with auxiliary b presumed already adjusted by an instantaneous external mechanism, and H0=J cut(S) for S of flipped vertices. The common transition occurs at order N. This is not the full modular rotor; the latter has additional mandatory operations as above. A nonnegative penalty Delta for every intermediate configuration can only reduce its leading offdiagonal path coefficient relative to the gradient-only value.

The dimensionless leading coefficient (amplitude −J(h/J)^N C(G)) is

    C(G) = sum_permutations sigma product_{k=1}^{N−1} 1/cut(S_k).

General integral identity:

    C(G) = ∫_{R^(N−1), t_root=0} exp[−sum_edges |t_u−t_v|] dt.

Proof: partition integration into N! order sectors of vertex times (the pinned root can occur anywhere). In a sector use N−1 nonnegative differences between consecutive ordered times as coordinates; fixing one root removes the translation, and the Jacobian is 1. Every edge difference is sum of consecutive time differences across the cut; hence exponent is minus each cut size times its corresponding difference. Integrating each exponential gives exactly the history denominators. The integral is absolutely convergent for connected G.

For a tree, instead choose its edge differences as coordinates (Jacobian1), giving C(Tree)=2^(N−1) for every topology. For a complete graph cut=k(N−k), so C(K_N)=N/[(N−1)!]. For the cycle the edge differences sum to zero; Fourier transform of e^{−|x|} is 2/(1+p²). Thus C(C_N)=2^N/(2pi) ∫ (1+p²)^(−N) dp = binom(2N−2,N−1)/2^(N−1), exactly the central-binomial coefficient found earlier in the exceptional cycle Catalan exchange work. This supplies a unifying graph integral rather than a separate recurrence for each geometry. Replay computes exact BigInt-rational subset DP for all three families N=3,…,10 (24 coefficients).

## 4. Fractional spanning-tree packing yields strong native coefficient bound

Let tau be fractional spanning-tree packing strength: assign nonnegative weights w_T to spanning trees, sum_{T:e∈T}w_T<=1 at every graph edge, with total sum tau maximal. The [Nash–Williams–Tutte fractional packing theorem](https://chekuri.cs.illinois.edu/papers/kcut-revisited-sidma.pdf) gives tau=min_partition #crossing/(#parts−1).

If E_G(t)=sum_edges |t_u−t_v|, then E_G>=sum_T w_T E_T. Generalized Hölder with exponents tau/w_T yields

    C(G) <= product_T ( ∫ exp[−tau E_T] dt )^(w_T/tau)
          = (2/tau)^(N−1).

For integer k disjoint spanning trees this is (2/k)^(N−1). Native mincut4 guarantees at least two disjoint trees by the partition condition. Stronger **native fractional** packing bound from the exact low-cut spectrum:

Consider any partition into r>=5 blocks. Since cut size <=8 implies that its smaller side is a singleton degree-four vertex, adjacent or nonadjacent degree-four pair, or three-vertex path (prior exact cut proof), a block of small boundary must itself be one of these small sides: its complement cannot contain all r−1>=4 other nonempty blocks. Denote the counts a,b,c,d for these four block types, and e for all others. All degrees even, so crossing count is at least

    E_cross >= 2a+3b+4c+4d+5e.

The union U of these small blocks contains only low-degree vertices and |U|=a+2b+2c+3d. The low-degree induced graph is (2,3)-biregular, so its induced edge count on any subset <=min(2F,3T)<=6|U|/5, where F,T are flag/triangle counts. Inside the blocks of U, there are exactly b+2d internal edges. Therefore edges crossing the partition incident to U number at least

    4|U|−6|U|/5−(b+2d)
    = (14/5)a+(23/5)b+(28/5)c+(32/5)d.

Combine the first bound with weight 14/29 and the second 15/29. Each block type's resulting coefficient is at least 70/29 (equality for a,e), hence E_cross>=70r/29. For r=2,3,4, global mincut4 gives ratio >=2r/(r−1)>=8/3, sufficient. Thus tau_native>=70/29. Conversely take partition with all 23,625 low-degree sites singleton and rest in one block. Crossing=4*23625−28350=66150, giving tau_native<=14/5<3. Therefore exactly two edge-disjoint spanning trees (integer maximum), and fractional strength in [70/29,14/5].

Finally the native gradient-only comparator leading coefficient obeys

    C(native) <= (29/35)^(27359) < 10^(−2234).

The displayed tighter decimal logarithm is −2234.4108. This suppresses even the history-count prefactor rather than multiplying a factorial number of equally costly paths. The result uses only the exact polar degree/cut geometry, no fitted interaction. It is a new quantitative geometric tunnelling obstruction, but again not the full modular process coefficient, which has even larger operation order and extra denominators.

## 5. Remaining scope

The finite local Gauss perturbation removes exact branch superselection kinematically but makes native minimal common transition extremely high order. The general cut integral gives independent control on a fast-auxiliary gradient comparator, not a mechanism to make physical monoples propagate with adequate amplitude. No fixed-finite-penalty Wilson perimeter law for arbitrary fractional residues has been proven here. Deriving a stable low-energy diagonal branch mechanism with reciprocal compact gauge dynamics remains a separate problem.

Replay compact.js in Node: 48 modular flow/cycle enumeration and route fixtures (2695 modular flows), 24 exact rational tree/cycle/complete coefficient tests, actual native BFS histogram arithmetic and fractional packing constants. Executed successfully. Sources for background: [Tutte–Nash-Williams tree packing](https://doi.org/10.1016/j.disc.2012.01.020), [fractional graph packing LP](https://chekuri.cs.illinois.edu/papers/kcut-revisited-sidma.pdf), [spin-cluster high-order tunnelling comparator](https://doi.org/10.1103/PhysRevB.101.104416). No priority claim, full CI, or physical hardware experiment.
