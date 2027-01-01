# Rank two selected by identical bounded-degree fermion exchanges

This packet continues the Life 0.214 Gaussian-Pascal/symplectic relation and the previous joint quantum spatial selector. It supplies a rank-independent active-record model whose **unique optimal active rank is m=2**, so the prior algebraic relation selects F=m+1=3 chains and d=m(m+1)/2=3 chart coordinates together. The strongest version uses only identical edge-discrepancy terms for fermions at fixed **global**, not per-cell, half filling, and has maximum degree three at every rank. It is a theorem for the supplied variable-cell architecture, not proof that physical space has dimension three, a derivation of observed masses, or a complete TOE.

Replay, from this directory:
```sh
OPENBLAS_NUM_THREADS=1 python rank_selector.py
OPENBLAS_NUM_THREADS=1 python flag_parent.py
OPENBLAS_NUM_THREADS=1 python bounded_ports.py
OPENBLAS_NUM_THREADS=1 python entropy_limits.py
```
All four scripts write corresponding JSON. The first checks exact rank/coordinate identities and normalized branching; the second physical flag mediators and complete-address port graphs; the third bounded-degree port graphs; and the fourth the physically gauge-invariant entropy obstruction.

## 1. Exact generalization of Pascal and spatial labels

The preceding Gaussian-Pascal construction has F=m+1 surviving chains in its marked subspace, and a symplectic chart with d=m(m+1)/2 independent entries of a symmetric m×m matrix. We now provide actual address sets, not only matching counts.

Let F anonymous labels be available. Singles label F slots; pairs label d=binomial(F,2) slots. On the integer root lattice A_(F−1) use basis r_i=e_i−e_F. The rank-one forms (e_i−e_j)(e_i−e_j)^T, over all pairs, are a unimodular integral basis for the symmetric coordinate matrices: pairs touching F give the diagonal basis; differences of these and any other pair form give the corresponding symmetric off-diagonal basis vector. The permutation of F labels acts by conjugation TMT^T and permutes pair forms exactly. This is an actual realization of the rank-one shears in the earlier chart, also over F_q by reduction. The script verifies determinants ±1 and 3,367 elementary equivariance identities through F=13.

Introduce a universal complementary-address rule: a singleton i can interact with a pair {j,k} if i is absent from that pair. An eligible flag is explicitly (three-element subset, distinguished singleton), so

    singleton slots = C(F,1)
    pair/chart slots = C(F,2)
    eligible flags a = 3 C(F,3)
    endpoint ports = 2a = 6 C(F,3).

The latter are six physical records per triple, not an assertion of equivalence to the regular S3 action (the endpoint bit is preserved). This is a concrete second and third Pascal-column connection to the previous Gaussian-Pascal tower.

For F=3, complementary singleton↔pair is uniquely an S3-equivariant bijection. It must not be interpreted as identifying distinct-energy mass-chain states with physical spatial axes: for q=3 the prior unit mass gaps are (1,.0765072663771,.00046881893036), and the mass matrix does not commute with a three-address exchange (commutator norm 0.999531181...). Only the common *rank*, actual address count and rank-one form basis are identified; separate physical matter/spacetime symmetry representations remain necessary.

## 2. The simplest reciprocal branch selector

Write B for the binary singleton/pair disjointness matrix. For F≥3 the row and column degrees are d_A=C(F−1,2), d_B=F−2. The reciprocal overlap D=B/sqrt(d_A d_B) is the overlap of two isometries from addresses into the eligible flag space, each preparing uniform superposition over its legal ports. The spectrum of DD^T is exactly

    1 (once), 1/d_A (F−1 times).

This follows from the diagonal C(F−1,2) and off-diagonal C(F−2,2) entries of BB^T. For F=3, D is a permutation and all singular values are one. For F=1,2 there are no eligible flags.

A staggered two-sublattice parent with off-diagonal tD and masses ±Δ has paired energies ±sqrt(Δ²+t²σ²). After trace normal ordering, energy gain per address relative to disconnected masses is

    G_F = Σ_i [sqrt(Δ²+t²σ_i²)−Δ] / [F+C(F,2)].

For t>0, Δ≥0, F=3 yields r(1)/2, r(x)=sqrt(Δ²+t²x)−Δ. F≥4 has at most F singular channels: G_F≤2r(1)/(F+1)≤.4r(1), a uniform margin ≥.1r(1). F<3 gives zero. Consequently at fixed available address storage, arbitrary arrangements of cells of varying rank uniquely prefer F3 whenever complete rank3 tiling is possible.

The same comparison holds at every β>0 for trace-normal-ordered free energy, replace r(x) by

    r_β(x)=(2/β)log[cosh(β sqrt(Δ²+t²x)/2)/cosh(βΔ/2)].

The bare normal-ordered mass free energy per record is common across ranks. The argument concerns internal free energy before rank-partition entropy. For an ordered record store with variable contiguous rank cells (F≥2, size F(F+1)/2), entropy is exponential rather than factorial. Its exact renewal relation Z_N=Σ_F w_F Z_(N−n_F), w_F=exp[β n_F(G_F−G_3)], gives pressure and record fractions from the unique root Σ_F w_F z^n_F=1. At Δ=t=1 the selected rank3 record fraction is .442 (β=1), .873 (β=3), .998987 (β=10) and .999997994 (β=20). It never becomes exactly one at any finite β when alternative cells have positive weight. This is a rank-store example, not a construction of extended spatial ordering at finite T. The one-dimensional storage address is supplied and is not identified with spatial dimension.

Normalization is a genuine hypothesis: equal *unnormalized* disjointness hopping instead gives optimum F=7 (Δ=0), F=10 (Δ=t=1), and F=21 (Δ/t=10). The finite enumeration includes a rigorous O(F^−1/2) tail bound ruling out larger F as winners. Thus the rank result is not universal to arbitrary hopping rules.

## 3. Explicit flag mediator, without compressed long-range hopping

Place a real orbital on each eligible flag, with normalized address-to-flag matrices V_A,V_B. The local hopping matrix C stacks V_A^T and V_B^T. Its squared spectrum follows from

    CC^T = [[I,D],[D^T,I]],

hence eigenvalues 1±σ and remaining 1. Fill the staggered record/flag parent, counting **all** address and physical flag orbitals. Put n=F+d; F3 has n=6, a=3, and gain per physical orbital r(2)/3. For F≥4, n/(n+a)≤5/11; concavity of r gives aggregate gain per total physical orbital at most (5/11)r(1). Since r(2)≥sqrt(2)r(1), strict uniform margin is at least (sqrt(2)/3−5/11)r(1)>0. No effective direct address-to-address hopping or adiabatic elimination is required.

The same holds for r_β: it is concave in x since tanh(z)/z decreases; convexity of logcosh as a function of its energy argument and the square-root increment ratio imply r_β(2)≥sqrt(2)r_β(1). This is verified against the actual physical Hamiltonian. **Counting the flag orbitals matters:** disregarding their cost gives larger rank energetic advantage per address (limit r(1)>r(2)/2 at Δ,t>0). Thus branch normalization and physical resource accounting are falsifiable parts of this version.

The two uniform flag isometries are related to the discriminant operator of bipartite quantum walks (Szegedy, 2004, https://arxiv.org/abs/quant-ph/0401053). The rank-varying fermionic energy comparison and counterexamples here are separate.

## 4. Eliminate branch normalization: identical microscopic discrepancies, degree three

The preceding model motivates a stronger construction with **no rank-dependent hopping coefficient**. Duplicate each eligible flag into two endpoint ports, one assigned to its singleton address, the other to its pair address. Join corresponding ports by one edge. For each address, organize the ports belonging to it into a cycle of arbitrary order. A group of two ports has one simple edge; a group of one has none. Every physical edge, both inter-flag and intra-address, carries precisely the same positive number-conserving discrepancy operator

    h_uv=(c_u†−c_v†)(c_u−c_v).

The primitive coupling is 1 on every edge. The one-particle parent is the graph Laplacian L of this port graph. There are no completed-loop terms, rank-dependent branch strengths or imposed rank-two constraint. Maximum degree is THREE for every F; the cyclic orders can be chosen or varied arbitrarily and no particular order is used in the proof. Address grouping, eligible flag rule and cyclic port organization are supplied primitive architecture, not derived properties of an unstructured geometry.

For F=3 every address has one port, so the graph consists of three independent dimers. Its one-particle spectrum is 0,0,0,2,2,2.

For any F≥4, a singleton address has d_A=C(F−1,2)≥3 ports and a pair address has d_B=F−2≥2. The cycle Laplacian on d≥3 ports has eigenvalues 4 sin²(πk/d); the count strictly below one is 2 ceil(d/6)−1. For d≥9 this is ≤d/3+1≤4d/9; direct check d=3,...,8 gives the same bound. For d≥2 it is ≤d/2, including the size-two edge with eigenvalues 0,2. Ignoring the nonnegative inter-flag matching edges, each singleton group thus contributes at most 4d_A/9 low levels; each pair group at most d_B/2. Each group family has a ports. Therefore

    number of eigenvalues of L below 1 ≤ (4/9 + 1/2)a =17a/18.

This is a one-particle spectral comparison under a positive operator, with no assumptions on individual eigenvectors or commuting edge terms.

Now choose **any partition into variable-rank active cells with total 2A physical ports, and exactly A spinless fermions across the whole system**. They may redistribute freely among cells; no rank-specific particle number is imposed. Let B be the #ports contained in cells F≥4. For F=3 the number of low levels (<1) is exactly a. For every bad cell it is at most a−a/18. Across the direct sum, therefore, at least B/36 of the globally lowest A one-particle levels must be ≥1. Filling them gives

    E = sum of A lowest L eigenvalues >= B/36.

Using the common chemical energy −A (constant at fixed total ports and occupancy) gives E−A≥−A+B/36. Pure F3 tiling reaches −A and is the unique optimum as an active-rank distribution. Every active F contributes 6 C(F,3) ports, so A is automatically a multiple of 3 and rank3 tiling always fits this resource count. In particular *every sequence of states with subextensive excess energy* has bad-rank port density tending to zero. This is a genuine rank-selection theorem from the same unit elementary discrepancy interaction, requiring neither local half filling nor preselected rank.

F=1,2 contain no eligible triples and no active ports, so they are absent as active cells under this resource accounting. Counting their inert metadata cannot lower energy. The primitive complement rule and fermionic occupancy are essential: allowing bosons puts all particles into a zero Laplacian mode for every nonempty cell, removing selection; discarding intra-address coherence leaves independent dimers at every rank and also removes selection exactly. Both counterexamples are verified.

The global half-filling assumption matters; if sufficiently few particles occupy only low modes, geometry need not be selected. The cells are disjoint in this theorem. Arbitrary rank-changing quantum kinetic couplings or the construction of an extended interacting metric geometry are still open. Unlike the previous fixed-positive-J Heawood theorem, we have not proved exact rank order under local coherent regrouping. A new local rank-changing term can create a nonzero stationary defect density at any nonzero coupling; suppressing it requires a separate analysis.

Numerical verification: 33 bounded-degree Hamiltonians (F=3...13, three independent port orders each), up to 1716 physical ports, plus all compatible F3/F4/F5/F6 partitions of a 144-port storage budget with global half filling, confirm the inequalities. The companion flag_parent.py uses complete-address cliques as an independent stronger-gap comparator, checking F=3...12 through 1320 orbitals; its graph is the line graph of the subdivision of the primitive bipartite incidence graph (a para-line or clique-inserted graph; see Chen–Zhang, 2014, https://www.sciencedirect.com/science/article/pii/S0012365X13004779 ). That version has unbounded microscopic degree but satisfies stronger excess ≥1/6 per bad port by the complete-clique spectral gap and n/a≤5/6.

For both port models the spectrum is componentwise at least that of the bare disjoint matching Laplacian, hence their fixed-particle-number fermion partition function is no larger at any positive β than that of an all-F3 tiling at equal port storage. The complete-clique control also derives and verifies a quantitative canonical free-energy excess for raising at least k formerly zero levels to 2: k[log 2−log(1+e^(−2β))]/β. Indeed when raising one level from zero to x≥0, the canonical half-filled occupancy is ≥1/(1+e^(βx)) by comparing equal-cardinality occupation configurations with or without that level. This is an internal thermal preference, not a complete annealed graph partition theorem.

## 5. Gauge quotient and local kinetic restrictions do not remove factorial entropy

A separate exact result closes a loophole in the previous Heawood full-cover thermal no-go. Suppose the configuration labels are quotiented by simultaneous relabeling of all N sheets. Gauge-invariant basis dimension then equals the number of simultaneous-conjugacy orbits of the eight cotree permutations. For permutation conjugacy type λ, write z_λ for its centralizer size; Burnside gives

    #orbits = Σ_(λ partition N) z_λ^7 ≥ (N!)^7.

For an event in which a specified singleton-core generator fixes at least k sheets, let c_λ(k) be the number of elements commuting with a representative of λ and fixing at least k sheets. This is at most N!/k!, by a union count of sets of k fixed letters. Burnside event-orbit count equals Σ c_λ(k) z_λ^6. Thus even on the gauge invariant Hilbert space,

    event orbit fraction ≤ p(N)/k!,

where p(N) is the number of integer partitions, ≤2^(N−1), not factorial. Repeating for all five core generators yields p(N)/(k!)^5. A Gibbs state for any Hamiltonian of width ≤C N on this space therefore has event probability ≤e^(β C N) p(N)/k!. For k=ceil(εN) and β=o(log N), the bound vanishes. A local Z³ limit would close the corresponding actual singleton hexagon on most sheets, contradicting this result. This does not extend to a genuinely restricted bounded-record Hilbert space, where the number of admissible permutations is different.

Simply restricting the kinetic generator to adjacent transpositions in a fixed record ordering cannot change the factorial equilibrium configuration count, since these still generate all S_N. entropy_limits.py verifies every state reached through N=8 and exact diameter N(N−1)/2, and independently enumerates the Burnside centralizers and event orbit numbers through N=8. This is a rigorous negative result about a possible cure; genuine storage restriction or non-equilibrium selection is needed, not only cosmetic locality of the kinetic generator. It is distinct from the variable active-cell model above, where the rank budget itself has a direct finite address representation.

## 6. Parallel intake and boundaries

Reviewed master through 38017cc7 (Life 0.214 render), 22a3edd9 (weak kinetic Schur roots and unresolved-gap interval) and 4c86e60b (joint mass and geometry). The qPascal tower's F=m+1,d=binomial(F,2) relation supplies the address target, but rank selection here is an independent equal-strength fermionic mechanism rather than merely imposing m=2. It selects internal rank in a variable-cell family and does not establish that these cells self-assemble into the earlier Heawood periodic geometry. No empirical mass or gravitational normalization is derived. The full physical link between sector label, actual distinct chiral masses, extended spatial coordinate and common Lorentz propagation remains open.

Priority next steps: develop a reciprocal rank-regrouping Hamiltonian with controlled virtual defects; test whether the cyclic port architecture arises from an address exchange law rather than being supplied; combine selected rank with the 3D fluctuating Heawood-cover parent and prove metric correlations; derive actual chiral mass transport without assigning flavor to spatial axes; replace factorial gauge-cover configurational entropy with an explicit bounded-state local architecture while retaining connectivity. 
