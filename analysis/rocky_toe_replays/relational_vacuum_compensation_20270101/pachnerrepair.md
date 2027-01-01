# Repairing the A11 Pachner obstruction by protected gauge multiplicity
Master audited at 5687078646 (Life 0.174), including previous [actual 135-state reflected angular complex](../exchange_arithmetic_gravity_20270101/volpachner.md) (the companion preceding packet), Pass13186 at e40153, and prior orientation/error-protection work. This develops an exact representation-theoretic repair, explicitly distinguishes gauge-flat square relations from nontrivial global graph holonomy, and measures its virtual energy scale. It does not identify global move-space holonomy with physical Riemann curvature. Background: [Santos, geometric bistellar flips](https://arxiv.org/abs/math/0204044), [Dittrich and Steinhaus, triangulation independence](https://arxiv.org/abs/1110.6866), [Bacon et al., exchange-only decoherence-free subsystems](https://arxiv.org/abs/quant-ph/9909058), and [Jucys–Murphy content evaluation, Proposition 2.13](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/integration-on-complex-grassmannians-deformed-monotone-hurwitz-numbers-and-interlacing-phenomena/1D1EAFA4F78A147F6B88ECD63EEA9850).

## 1. The actual square-complex fundamental group
Repeat the ordered 9-cell ideal-null patch, 11 rays, 135 reachable triangulations, 255 nondegenerate 2↔3 circuit moves. The self-contained executable verifies the same exact volume and oriented boundary on all nodes, and inverse local deleted-face three-cycle record transports on all edges. It independently constructs its 150 geometric commuting-move squares and verifies that root-based square products generate A11 exactly. These are moves in the angular three-dimensional cross-section, not four-dimensional metric dynamics.

Now fill every graph square as a 2-cell. Fix the BFS spanning tree and the inherited deterministic edge indexing. The resulting fundamental group presentation has 121 edge generators and 150 relators given by oriented square boundaries, omitting tree edges. Successive elementary Tietze eliminations are implemented exactly: if a generator appears once in a relator, solve it for the rest of that word and substitute in every relator and original generator map. Free and cyclic reductions then discard identity and duplicate relations. After 119 such eliminations, exactly two generators (IDs 114 and 118) remain with **no relators**. All 150 original words evaluate to the empty reduced word under the final generator map. Of 121 original edges not in the spanning tree, 113 map to identity, four to the first generator, four to the second generator. Thus
    π1(square complex) = F2,
not just H1=(Z)^2 or binary rank2. This conclusion pertains to the precisely stated graph filled with all its squares, not all possible Pachner moves or higher geometric relations.

## 2. Representation cost of compensating A11

The physical ray records are eleven spin halves. Attach a spectator spin half as before to permit total spin zero. The resulting single-replica singlet representation V of A11 (permuting only the eleven rays) has dimension 132. For a permutation g with cycle lengths p, its character is the number of fixed binary strings of eleven spins with Hamming weight 5 minus the number with Hamming weight 4:
    χ(g)=[x^5−x^4] prod_{c in p} (1+x^{|c|}),
where bracket denotes difference of the two coefficients. This removes spin-3/2 and higher components from the spin-1/2 multiplicity of eleven spins, which alone couples to the spectator to make spin zero. At the identity χ=choose(11,5)−choose(11,4)=132. The exact sum of |χ|² on A11 is 1, proving irreducibility, independently of identifying the Specht shape (6,5). All traces below are calculated over the 29 even permutation cycle types with normalized weights 2/z_p (z_p=prod l^{m_l} m_l!).

If compensation is simply a conjugate copy of V, diagonal A11 invariants in V⊗V have dimension one. This cancels square holonomies but destroys all logical capacity. (More generally a diagonal compensator space needs at least 264 dimensions to support an invariant qubit, since two copies of the dual irrep of dimension132 are necessary by the intertwiner multiplicity formula.) Three replicas still give dimension one. Four replicas give an unexpected jump:
    dim (V^⊗k)^A11 = (1/|A11|) sum_g χ(g)^k = 0,1,1,32, k=1..4.
Thus the supplied four-replica architecture has a 32D protected space, exactly five logical qubits. Replicas here are distinct registers, not four copies of the unknown state (no cloning); 48 physical spins total, four spectators.

There is a useful parity refinement. On the A11-invariant code, the quotient S11/A11 has two sectors. Averaging χ^4 over all S11, with and without the permutation sign, gives respectively the +27D and −5D sectors of any common odd ray permutation. Imposing reversal as gauge (all S11, not just A11) leaves exactly 27D, the capacity of three logical qutrits. This is a derived dimension, not an identification with the previously named H27 group or an explanation for why nature chooses this extra parity constraint.

The code exactly corrects erasure of any whole replica: for codevectors ψ,φ the cross reduction Tr_other(|ψ><φ|) on a retained replica commutes with V(g) for all A11. Irreducibility/Schur forces it to be <φ|ψ>I/132. This is the full Knill–Laflamme condition for loss of one replica, stronger than one local spin loss. It holds equally on the 27D parity-restricted code. The result concerns ideal known erasure; a preparation/recovery circuit and robust code implementation are still required.

## 3. Positive repair with a genuine uniform protecting gap

Instead of treating every graph square as a distinct noncommuting hard projector, use the common central group repair on the replicas:
    Hg = I − (1/330) sum_{p: 3-cycle in A11} V(p)^⊗4.
Three-cycles occur with inverses, so Hg is Hermitian and positive. All such gates act on only three specified vertices within each replica, diagonal across the four copies. Since every positive summand I−(U+U†)/2 vanishes only on invariant vectors, the common kernel is exactly the diagonal A11-invariant space. Separate supplied positive sum of replica spin Casimirs confines each replica to total spin zero.

The three-cycle class sum in S11 equals the sum of the squares of the Jucys–Murphy elements minus choose(11,2)I, by expanding (sum_{j<i}(ji))². Its eigenvalue in Young shape λ is sum of box-content squares minus 55. Divide by 330 to obtain the normalized character ratio. Enumerating all partitions of eleven except the trivial and sign representations gives maximum nontrivial ratio 7/10, attained on (10,1) and its conjugate. The standard representation actually occurs 223 times on restriction of V^⊗4 to A11, by directly averaging χ^4(#fixed points−1). Hence this repair has **exact gap 3/10** in the fixed replica singlet sector. It is not a claim of a spatially local gravitational continuum parent: the terms are diagonal three-vertex exchanges across replicas and their global set is supplied. The gauge-repair spectral gap is independent of the perturbative geometric tunnelling gap below.

Centrality makes Hg commute with every diagonal deleted-face exchange and every replica-permutation swap. Consequently its kernel is *exactly* invariant under the full geometry hopping Hamiltonian, at arbitrary hopping strength, not merely approximately when the gap is large.

## 4. Square-flat non-Abelian residual transport

For every edge use the supplied deleted-face permutation p on each replica simultaneously. On the A11-invariant code V(p)^⊗4 acts as the identity, so all offending A11 holonomies cancel. To retain a genuine residual connection, use the two free loop generators of Section 1. Assign them commuting or noncommuting operations on the **replica labels**, which commute with all diagonal ray operations. We use a=(12) and b=(23), swapping entire first/second or second/third replicas transversally. For each edge the Tietze image determines whether to perform identity, a or b; inverses reverse the operation. Exactly eight of the 255 undirected edges have a nontrivial residual swap in this spanning-tree gauge. This is an explicit supplied connection built using the move-space presentation, not a demonstration that local microscopic physics selects this connection.

The executable verifies every square now has trivial copy holonomy. The two generators need not commute because the square-complex fundamental group is a free group, not Z². The resulting representation has full S3 holonomy (six elements), generated by these noncommuting transversal permutations. All gates preserve the protection code, and Hg commutes with them; thus constraint preservation is exact in this finite complex. This is not the gravitational Hamiltonian/diffeomorphism constraint algebra.

The trace of a replica permutation σ on the invariant space is the group average
    Tr(P_inv σ) = average_g prod_{cycles c of σ} χ(g^{|c|}).
The five S4 copy-class traces (identity, transposition, double transposition, 3-cycle, 4-cycle) are (32,6,28,−1,4). Restrict to the S3 generated by a,b: the 32D code decomposes into eight trivial copies, two sign copies and **11 standard 2D doublets** (a direct sum, not 11 tensor qubits). On a standard doublet the two swaps are reflections with product an order-three phase; their commutator is also nontrivial. The 27D S11-gauged parity-even code still contains seven trivial, two sign and nine standard doublets. Thus enforcing common ray reversal does not remove the residual oriented cyclic copy phases.

The physical distinction from the failed naive rule is crucial: all square loops are gauge-trivial now, and only noncontractible loops of this specified square complex carry residual topological transport. No local spacetime curvature has been derived, nor have we shown that filling additional relations in an enlarged Pachner complex would preserve these loops.

## 5. Graph-wide virtual holonomy rather than an isolated square

Use the same single strict root (all nine regular cells); give every other geometry a supplied penalty Δ>0 and each reversible edge a hopping −t times its repaired transport. Work inside the exact invariant code, so only the residual copy representation matters. This is the *full* reachable graph of 135 states, not a hand-picked loop. For each return walk beginning at root, count its residual group element with integer dynamic programming, excluding intermediate root visits. The first nontrivial returning elements occur as follows:

| element | shortest first-return length | exact first-return histories at this length |
|---|---:|---:|
| a=(12) |20|7168|
| b=(23) |20|7168|
| ab |28|100352|
| ba |28|100352|
| aba |36|2809856|

BFS on the graph lifted to its six-element holonomy fiber independently gives rooted shortest lengths 20,20,28,28,36. Denote N_ell the sum of holonomy operators over all length-ell first-return histories. Eliminating the identical-penalty defect block gives the convergent self-energy for t times maximum graph degree below Δ−E:
    Σ(E)=−sum_{ell>=2} t^ell N_ell/(Δ−E)^(ell−1).
All terms before order twenty are scalar identity on the protected logical sector. At order twenty, nontrivial part is
    −7168 (t^20/Δ^19) [a+b].
The standard 2D copy representation has a=diag(1,−1), b=[[-1/2,sqrt(3)/2],[sqrt(3)/2,1/2]], hence a+b has eigenvalues ±1. The resulting standard-doublet energy splitting is
    Δ_logical = 14336 t^20/Δ^19 + O(t^22/Δ^21).
The next order is even by cell-count bipartiteness. This is a genuinely graph-induced, protected noncommuting topological coupling. Its tiny scale is precisely quantified rather than asserted.

At Δ=1, use exact integer first-return counts through length120 and 90-digit numerical Feshbach fixed-point eigenvalue evaluation. With r=9t (maximum degree nine) and E<=0, omitted self-energy norm is bounded analytically by r^121/(1−r); on the negative low band a conservative Lipschitz constant is (r/(1−r))²<1 for tested t. Tail and iteration error bounds exclude finite arbitrary-precision roundoff (no interval arithmetic is claimed). Ground shifts are negative and the actual two low standard-doublet branches remain below the defect band.

| t | high-precision logical gap | ratio to leading 14336 t^20 |
|---:|---:|---:|
| .01 |1.418075266104209e−36|.98917080503921|
| .02 |1.439129690190784e−30|.95735283448147|
| .04 |1.323467251669638e−24|.83962503722343|

The repair solves the previous A11 square obstruction at finite graph and finite spin count while retaining nontrivial logical holonomy and a strong independent gauge-protection gap, but the induced logical dynamical gap can be drastically smaller. The physical next step is deriving the replica/connection assignments and allowable move relations from one local exchange law; neither physical Newton's constant nor metric curvature nor Lorentzian continuum constraints follow from this finite topological parent.

Replay: OPENBLAS_NUM_THREADS=1 python pachnerrepair.py . Requires Python, SymPy and mpmath. Prints deterministic JSON; no dependency on prior files.
