# Autonomous protected record cascade: q-Pascal geometry, exact causal delays and a reversible clock

Previous reciprocal gauge-rail work showed that an electric winding can be transferred between aligned rings by exchanging (1,0)↔(0,1) while hopping the two charges. The total electric energy is conserved exactly, and which of two receiving rings is wound can encode a binary sign. In that construction the protected sign supplied a common global control. Here the sign is carried by a local parent gauge record and the next exchange is selected by nearby electric records alone. The resulting asynchronous cascade has a Gaussian-binomial history space, a free-fermion autonomous Hamiltonian, and an exact, sharply concentrated but reversible clock. There is no supplied externally timed sequence or separate scheduling register.

## 1. Local eligibility replaces the clock

Take L rows, each containing three aligned N-link rings: one source of charge −1 and two receivers of charge +1, all with static opposite charge at position zero. As before the compact electric link field e∈Z/q satisfies

    e_{i−1}−e_i = c(δ_{i,x}−δ_{i,0}) mod q.

Initially every source ring is wound uniformly 1 and every receiver is uniformly empty. All matter charges are at zero. A preceding seed row consists of two stationary gauge rails with exactly one winding. The initially selected receiver sign is either + or − according to which seed rail is wound. An arbitrary coherent seed superposition is permitted; it is not measured by the dynamics.

In row i, for a candidate sign s, a paired hop of source and receiver charges is permitted iff both occupy the same longitudinal position x and the local source/receiver fields on the next link are (1,0). The pair advances, exchanging those electric values. There are two more local conditions:

* The corresponding sign rail of the parent row already has a mark on this link.
* The corresponding sign rail of the child row does not yet have a mark on this link.

The seed provides the parent condition for row one; absent child means unmarked. Include the Hermitian adjoint primitive with the same amplitude and the same parent/child conditions on the inverse link. This is crucial: it means a parent cannot erase a mark while its descendant mark survives. The controls inspect local link occupations in neighboring rows, not a global counter, externally supplied timeline, or hidden completion flag. The finite model requires matched longitudinal geometry, a fixed reference charge on each ring, and a correlated two-carrier hop with these finite-support conditional controls. The electric energy commutes exactly with each allowed exchange because a unit mark is relocated rather than created.

In any state reachable from the given initialization, each row's selected receiver carries the first j_i marks, its source carries the remaining N−j_i and its other receiver is empty. Its two participating matter charges sit at j_i mod N. The stationary seed enforces the same receiver choice in every descendant. The parent and child conditions are equivalent to

    N ≥ j_1 ≥ j_2 ≥ ... ≥ j_L ≥ 0.

More precisely an advance j_i→j_i+1 is enabled iff the resulting tuple is monotone and at most N; a retreat is enabled iff the resulting tuple is monotone and nonnegative. The full reachable configuration graph is therefore the order-ideal graph of an L-by-N rectangle. This follows inductively from the actual link controls and every monotone tuple can be built by adding rows in order. No independent clock register is present. The model has a supplied ordered seed and stored electric resource: it does not derive their origin.

## 2. Exact q-Pascal history space

The number of dynamically distinct reachable histories (configurations, not paths) is

    dim = C(N+L,L).

Let r=Σj_i count the number of transferred unit marks across the cascade. It is always a nonnegative integer bounded by NL. The exact generating polynomial of the instantaneous history multiplicities is the Gaussian binomial

    Σ_{j monotone} z^(Σ j_i)
      = [N+L choose L]_z.

This follows from the exact partition recurrence G(N,L)=G(N−1,L)+z^N G(N,L−1), removing a full row or restricting the maximum width. The static history space is thus literally the q-Pascal triangle, where its formal parameter z tags exchange count. It is not a phenomenological identification of q with a physical coupling constant.

The monotone tuple bijects to ordered distinct positions

    x_i = j_i + L−i,      i=1,...,L,

of L hard-core fermions on a chain of K=N+L integer sites 0,...,K−1. Every elementary permitted exchange changes one x_i by one without crossing another. Fermionic nearest-neighbor hopping has no exchange sign in the ordered occupation basis. This is an exact whole-graph operator correspondence, not just equality of dimensions.

## 3. Exact autonomous copy transfer and binomial progress law

Choose the static amplitude for the forward pair-hop at row i and longitudinal link j to be

    h_(i,j) = J sqrt((j+L−i+1)(N+i−1−j)),
    J = J0/(N+L−1).

Thus the abstract graph Hamiltonian is exactly L noninteracting fermions on the K-site Christandl chain, with one-particle hopping J sqrt((x+1)(K−1−x)). Known perfect single-particle transfer in these chains follows from the spin representation ([Christandl et al., PRL 92, 187902](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.92.187902)). We use its exterior-power extension in the actual constrained gauge-exchange history space.

The initially empty Ferrers shape maps to the leftmost L occupied sites. At

    T=π/(2J)=π(N+L−1)/(2J0)

the one-particle mirror transfer maps each |x> to (−i)^(K−1)|K−1−x>. Reordering the L occupied sites introduces the fermionic sign (−1)^(L(L−1)/2), so the full empty-to-rectangle amplitude is exactly

    (−i)^[L(K−1)] (−1)^[L(L−1)/2] = (−i)^(NL).

Apart from the global electric phase exp(−i T H_E), this is the same in both seed-sign components. The seed and its output registers therefore obey the exact coherent evolution

    (α|+>+β|−>)|empty memories>
        → α|+>|+ copied L times> + β|−>|− copied L times>.

The extra copy phases are common. All participating matter charges return to position zero, all source windings have been transferred and all receivers of the chosen sign are wound. Electric energy LNU/2 in the copying rows is unchanged. The largest physical pair-hop amplitude remains bounded by J0 K/[2(K−1)], and the ideal transfer time scales linearly in N+L rather than NL, owing to parallel eligible exchanges. This is not instantaneous signal propagation: the local causal delay below grows with depth.

The packed initial wedge is the unique extremal weight vector of total spin S=NL/2 under the induced common one-particle spin generators. Its total longitudinal spin is

    Σ_i (x_i−(K−1)/2) = r−NL/2.

Thus the state remains in the spin-S irrep and evolves by a spin rotation. The **unconditional** distribution of completed exchanges is

    P(r,t)=C(NL,r) p(t)^r [1−p(t)]^(NL−r),
    p(t)=sin²(J t).

This exact ordinary binomial distribution should not be confused with the q-binomial degeneracy of configuration space. The latter counts how many histories are possible at each rank; the former weights those ranks under actual coherent evolution.

Consequently the mean exchange clock is NL sin²(Jt) and the variance is NL sin²(Jt)cos²(Jt). At t=T/2 the mean is NL/2 with relative standard deviation 1/sqrt(NL). The first half-cycle is an emergent statistically sharp relational progress variable generated by the coupled exchange Hamiltonian. At T every copy is written with certainty. At 2T the entire cascade exactly retracts, preserving the seed up to common phase (−1)^(NL). Thus the arrow over the first interval comes from the resource-ordered initial state and is not an irreversible equilibrium direction.

The probability all records are complete is sin^(2NL)(Jt). The 99% completion window around T has halfwidth acos(.99^(1/(2NL)))/J, asymptotically proportional to 1/(J sqrt(NL)); relative to T it vanishes as 1/sqrt(NL). This is a quantitative obstruction to calling the completed configuration permanent in a closed reversible model.

## 4. Causal delays and a new hook-length history theorem

A single local receiving link records the seed whenever its row has reached that link. For row i and link a−1 (1≤a≤N), the unconditional trace distance of that link between opposite seed-sign inputs is exactly Pr(j_i≥a). The reduced link states are diagonal: distinct progress tuples differ also in source fields or matter positions. The opposite sign leaves the selected receiving link always unmarked, hence the equality rather than merely a fidelity proxy.

Every shape with j_i≥a contains at least i a cells, with a unique minimal shape, the i×a rectangle. Positivity of the elementary hopping amplitudes means the leading short-time amplitude of that shape is nonzero at exactly order i a, and the first local sign distinguishability is of order t^(2ia). This is a project-specific causal-delay law in the model, and explains why linear macroscopic transfer time does not imply instantaneous remote record formation.

Every shortest virtual exchange history is an increasing filling of the Ferrers diagram: a standard Young tableau. Their exact number for arbitrary shape λ is the hook-length formula

    f^λ = |λ|! / ∏_{cells c∈λ} hook(c).

See the original Frame–Robinson–Thrall theorem ([Canadian Journal of Mathematics 6, 316–324 (1954)](https://doi.org/10.4153/CJM-1954-030-1)). For the earliest i×a rectangle,

    f^(a^i) = (ia)! ∏_{u=0}^{i−1} u! / ∏_{u=0}^{i−1} (a+u)!.

For i=2 this is exactly the Catalan number Cat_a: a new connection between our recursive record exchange and the previous exceptional tunneling Catalan histories. The leading local observation probability is

    Pr(j_i≥a) ~ [ (f^(a^i)/(ia)!) ∏_(u=0..i−1,v=0..a−1) h_(u+1,v) ]² t^(2ia).

All shortest histories have identical amplitude products because each cell carries a fixed edge weight; the combinatorics exactly determines their coherent sum. This relation is not a fitted power law. The verifier independently enumerates integer shortest-path counts for every shape and compares them with its hook formula, also checking the minimal causal rank of every local observation. Across the replay, 38,232 shape counts and 662 local observation onsets are independently checked. The N=10,L=6 complete rectangle has exactly 5,838,544,419,011,620,940,996,212,276,800 shortest histories.

A separate direct derivation gives finite-time completion probabilities: j_i=N iff the top i chain sites are occupied. The Slater correlation matrix C(t)=W(t)W(t)†, where W(t) consists of the initially leftmost L orbitals evolved by the one-particle chain, gives this probability as the determinant of the top-i principal block. This verifies the local completion, not merely the global exchange count.

## 5. Conservation bounds the redundancy of a readable record

For R returned gauge rings with binary winding and fixed total M, let ρ± be any two sign-conditioned states (pure or mixed) supported on that fixed-number sector. Every single-ring marginal is diagonal in the winding basis because off-diagonal coherence would change the total number while all other indices remain unchanged. Write p_i± for the probability ring i is wound; its trace distance is D_i=|p_i+−p_i−|. Since Σp_i+=Σp_i−=M,

    Σ_i D_i ≤ 2 min(M,R−M).

Indeed Σ|a_i−b_i|≤Σ(a_i+b_i)=2M, and applying this also to complements gives the other bound. Thus the number of independently perfect single-rail sign witnesses is at most 2 min(M,R−M), attainable by two maximally separated constant-weight basis strings. The cascade saturates this bound in its copying rows: R=3L, M=L, and both receiver rails per row independently distinguish the sign, while source rows are empty at completion. The input gauge winding energy funds sign-record redundancy, without spending a distinct tuned fuel bit. Orthogonality of the two resulting local records means tracing out any such record suppresses branch coherence. This is an information-theoretic form of the record-versus-coherence tradeoff, not an irreversible law of the full closed system.

## 6. Executable tests and scope

The verifier constructs explicit local matter/electric states and enumerates every permitted microscopic forward and reverse exchange in both seed branches. It verifies that no enabled exchange leaves the Ferrers graph, that every abstract edge occurs with exactly the correct weight, and that the electric energy and every Gauss equation are conserved. It tests q=2,3,5, up to N=12 and L=6 (not simultaneously), 29 parameter settings, largest history space 8008 states, 539,916 directed exchange checks across both branches, 12,718,944 individual Gauss equation checks. Sparse Hamiltonian dynamics at 13 times per setting are independently checked against binomial rank probabilities, actual Slater determinants and local completion correlation determinants. Maximum residuals respectively 4.45e−15, 3.73e−15 and 3.22e−15. Complete transfer and return amplitude residuals below 2.23e−15. The binary redundancy census spans 117 fixed-weight sectors R=2,...,14.

Representative case N=10,L=6,J0=1: dimension 8008; full-configuration histories 60 exchanges; ideal copy time 23.56194, mean progress 30 and standard deviation sqrt(15) at half-time; 99% complete halfwidth .194133; largest local pair hop .53333. The global electric phase has been stripped (or equivalently evaluated in interaction picture); each branch is in the identical exact energy sector. All quantitative statements concern the specified static finite comparator. No claim of autonomous generation of the seed, irreversible entropy, cosmological orientation, Standard Model chirality or a completed microscopic TOE is made.

Replay: `OPENBLAS_NUM_THREADS=1 python arrow.py > arrow.json`. NumPy/SciPy.
