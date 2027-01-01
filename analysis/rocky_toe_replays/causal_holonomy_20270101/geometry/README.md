# Exchange ledger reconstructs spatial incidence, metric and causal support

A geometry-free **observation protocol**, not yet a dynamics selecting an extended 3D space. We ask what can actually be inferred from anonymous primitive operations, as opposed to assuming their endpoint positions. Input: a finite alphabet of elementary involutive unitary exchanges, modeled by distinct tensor transpositions on unknown equal-dimensional factors (local dimension q>=2). The observer is allowed to query words and normalized full operator traces; no site names, coordinate vectors, metric or lattice are input to the inference. The pair-exchange microscopic ansatz is supplied. Tests intentionally distinguish the *marked primitive alphabet* from all reachable operations.

## 1. Recover vertices, not merely a graph of events

For tensor permutation P(pi) on n qudits,

    tr(P(pi))/q^n = q^{c(pi)-n},

where c includes fixed points. This follows by counting basis words constant on permutation cycles.

For distinct swaps e,f, their group commutator is identity iff they are disjoint; otherwise it is a 3-cycle, of normalized trace q^-2. Consequently the measured noncommutation relation is exactly the line graph of the underlying exchange graph.

This has a known Whitney ambiguity (K3 vs K1,3). Word observables resolve it without asking the endpoints. Three pairwise noncommuting distinct exchanges either form a triangle or a star. Multiplying the three once, in any order, yields respectively a single transposition or a 4-cycle; traces q^-1 and q^-3. This also resolves the triangle/star ambiguity **inside** any larger graph (including K4).

Construct vertices from the ledger as follows:
* For each noncommuting pair e,f, create a star containing e,f and exactly those g whose pairwise noncommutation and triple trace indicate a 3-edge star.
* Deduplicate identical stars. Each is precisely one original degree>=2 vertex.
* For each primitive edge create new singleton vertices until exactly two vertices incident on that edge. Singleton multiplicity matters for an isolated K2.

Thus the full edge-labelled endpoint incidence is reconstructed up to vertex renaming for every simple graph after discarding isolated factors. Arbitrarily many isolated sites are invisible to normalized word traces; no claim otherwise. The proof is constructive, and the verifier does not give vertex coordinates to its reconstruction routine. It shuffles operation labels before inference and tests all 33,866 labelled graphs for n=2 through6.

The familiar pair-only statement is a line-graph reconstruction, but the calibrated third-word rule gives a complete constructive incidence extraction directly from observable exchange records.

Partial exchanges remain observable. Set U_e=cos(theta_e)I−i sin(theta_e)P_e. With normalized Hilbert-Schmidt norm and normalized trace, write l_e=1−|tr(U_e)|²=(1−q^-2)sin²(theta_e). The norm of [U_e,U_f]² (meaning its squared normalized Hilbert-Schmidt norm) is

    0                               for disjoint pairs
    2 l_e l_f/(1−q^-2)              for adjacent pairs.

It separates the cases without equal pulse angles, provided l_e,l_f>0 and traces/norms are measured in this representation. If sin(theta_e)=0, the exchange is invisible. The two spectral eigenspaces of each nontrivial U give the signed involution up to sign/global phase; absolute triple traces are insensitive to that sign. 160 pulse cases, residual ~3.2e−16.

## 2. Spatial metric is exact exchange complexity

Let L(u,v) be the minimum number of primitive exchange ticks required to enact the transposition exchanging u,v and fixing *all* other vertices. For connected vertices,

    L(u,v)=2 d_G(u,v)−1.

Upper bound: along a shortest path of length d use d forward swaps and d−1 backward swaps, leaving only endpoints exchanged.

Lower bound: in any word realizing (uv), classify each transposition as merging two current permutation cycles or splitting one. Final permutation has exactly one fewer cycle, so M−S=1. The graph of used primitive swaps must connect u to v or the target cannot move u to v. Let the connected component containing u,v in this graph have r vertices, r>=d+1. The first r−1 edges that join previously disconnected support components necessarily merge distinct permutation cycles. Hence M>=r−1>=d; total ticks M+S=2M−1>=2d−1. Other components cannot lower this bound. Disconnected endpoints unreachable.

Thus no external coordinates are needed for the exact unweighted graph distance: d=(L+1)/2. The verifier explicitly computes Cayley BFS on permutation groups for all n<=5 graphs plus deterministic n6 sample; 10,771 reachable target transpositions, no failures. This is the physical cost of *full endpoint exchange*, not minimum one-way signalling time (one moving token can reach in d instead).

Crucial obstruction: If every conjugate primitive is regarded as equally eligible at unit cost, then whenever (uv),(vw) are eligible, (uv)(vw)(uv)=(uw) is eligible. Any connected graph closes to a complete graph! The unmarked reachable subgroup of any connected n-vertex exchange graph is S_n. The actual geometry lives in the marked primitive/cost structure, not solely the generated group or operator algebra. A selector based solely on group closure cannot explain nontrivial locality. An anonymous basis with full permutation symmetry cannot deterministically choose one nontrivial labelled graph without additional state, correlations, history or symmetry breaking.

## 3. Recover graph matroid and volume polynomial from exchange records

For any subset S of distinct primitive exchanges, multiply each once in any order. Its permutation rank r(pi)=n−c(pi) is the ordinary complete-transposition word length. Always r(pi)<=rank_graph(S)<=|S| (each support component stays invariant). Equality r(pi)=|S| holds iff S is a forest: for a forest every newly added edge joins disconnected support components, so every operation merges cycles. A cyclic S has rank_graph(S)<|S| and can never reach equality. Therefore the basis-independent measured trace satisfies

    S independent in graphic matroid iff |tr(P_S)|=q^(-|S|).

In particular one can extract the tetrahedral 16 spanning-tree terms empirically from anonymous exchange records, rather than supplying a tetrahedral coordinate geometry. With recovered nonisolated vertex count n, the coefficient of a degree n−1 monomial in the multiaffine spanning-tree polynomial is 1 iff its trace is q^(-(n−1)). The rule reconstructs the whole polynomial exactly, including weights treated as formal variables. All 33,866 graphs and 69,559 alternative word orders verified. Combined full complete-graph tree counts are 1,3,16,125,1296 for n=2..6. This is a new operational input to the repo's previous determinant/Hessian calculation (commit d2a78136a), not a derivation of an Einstein action or volume measure.

Spectrum alone is much weaker. The 16-vertex rook and Shrikhande graphs have the same parameters (16,6,2,2), hence adjacency spectrum (6^1,2^6,−2^9) and equal spanning-tree totals. Their local neighbor graphs are respectively two disjoint triangles and one connected 6-cycle; K4 counts 8 versus0. Operator ledger distinguishes them even though all heat traces coincide. A spectral dimension estimator alone cannot determine the underlying geometry.

## 4. Chronological exchanges generate exact microscopic causal support

Take a single excitation in the same factor permutation representation. An elementary exchange on e=(ij), with irrelevant common phase removed, equals

    G_e(z)=I+z(S_e−I),  z=(1−exp(2i theta))/2.

It has amplitude z to jump across e, 1−z to remain at an active endpoint, and exactly 1 to remain at inactive sites. A chronological word G_{e_m}...G_{e_1} therefore defines a time-layered path graph directly from the exchange record: a path may wait at any vertex or traverse only the edge active at that event.

For initial site u and final v let k be the smallest number of hops in a chronological path; if no path exists amplitude vanishes identically. Otherwise the amplitude as a polynomial in z has exact leading term

    (# distinct shortest chronological paths) z^k.

Proof: every path with h hops contributes z^h (1−z)^r for its r active waits. No lower order than k is possible; every shortest path contributes +1 to z^k, so no cancellation. For an arbitrary given finite record, a generic sufficiently small independent nonzero exchange angle realizes every causally possible transfer with a nonzero amplitude. At special angles destructive interference can erase some reachable transfers; this is operational support, not a claim all timing choices equally efficient. A perfect SWAP, z=1, produces a deterministic permutation, not spreading within the entire causal support.

This distinguishes *history* from endpoint operator. Two commuting adjacent events can be interchanged without changing order; dependencies are identical generators or noncommutation. The relative order of all dependent event pairs determines the equivalence class under commuting adjacent-event exchanges (all linear extensions of the induced partial order). A final permutation generally does not encode that causal record. The verifier compares exact integer polynomial coefficients to an independent shortest-path counting dynamic program across all 720 permutations of K4's six primitive events and 512 seeded ten-event words, every source/destination.

## 5. Context and boundaries

Prior repo searches:
* `analysis/2026-12-09_toe_autonomous_exchange/README.md`: quantum graphity cube selection requires fixed degree and selected motif energy.
* `analysis/2026-12-09_toe_polynomial_gauge/README.md`: unconstrained edge-count/loop energy selects trees or complete graphs depending on supplied coefficients; not bulk locality.
* `analysis/2026-11-19_causal_exchange_to_gauge_propagation_homerun.md`: causal-set response kernels in 2D and 4D require distinct laws.
* `papers/life/sections/08zzzz_zx_dimension_protected_exchange.tex`: deformed-null geometry with chamber dimension criterion conditional on metric/positive conductance.

This packet is deliberately different: reconstruct geometry from observed noncommuting marked operations rather than minimize an already-inserted spatial geometry. It identifies exactly what a microscopic law must generate: a sparse, persistent, *marked* exchange alphabet, its costs and chronological eligibility. It does not derive that alphabet from no assumptions, metric signature, a universal propagation speed, three spatial dimensions, curvature dynamics or quantum gravity. A counterexample to any reconstruction model based solely on unmarked operator subgroup is path vs complete graph, or indeed any two connected graphs on n factors. A representation restricted to the completely symmetric subspace is another falsifier: all swaps act as identity there, so the full diagnostic requires a suitable accessible representation.

Primary external context:
* H. Whitney, “Congruent Graphs and the Connectivity of Graphs,” 1932, https://doi.org/10.2307/2371086 . Pair reconstruction is standardized mathematics; the extra triple-exchange trace and word metric are explicit operational constructions here.
* T. Konopka, F. Markopoulou, S. Severini, “Quantum graphity: A model of emergent locality,” Phys. Rev. D 77 104029, https://doi.org/10.1103/PhysRevD.77.104029 ; https://arxiv.org/abs/0801.0861 . Graph selection is a separate problem from recovering a marked exchange alphabet.

Replay: `python geometry.py` (stdlib only), writes `results.json`. No hardware data or all-repository CI claims.
