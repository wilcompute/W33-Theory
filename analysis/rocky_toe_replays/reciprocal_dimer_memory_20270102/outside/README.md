# Exact hybrid temporal memory, at every cut of an arbitrary stabilizer comb

Primary context: [Chiribella–D'Ariano–Perinotti, Quantum networks as quantum combs](https://arxiv.org/abs/0904.4483) and [Pollock et al., process tensor](https://doi.org/10.1103/PRXQuantum.2.030201).
Repository comparison: `causal_memory_embedding_20261231/temporal.md` derived the causal filtration, Bell-factor lower bound and classical converse for two slots. `causal_comb_collective_geometry_20261231/temporal.md` exhibited a particular order-three partial SWAP comb with a minimal qutrit memory. `causal_process_recoil_20261231/process.md` had already proved the one-slot unitary channel normalizer, so we pursue the unresolved all-cut memory **upper bound** instead.

Let L be the stabilizer label subspace of a normalized deterministic n-slot qutrit comb. At a cut A|B denote by L_A,L_B its subspaces supported on A,B alone. Restrict the symplectic form to A and pull it back to L. Write its rank as 2e. The exact two resources at that cut are

    Quantum register dimension D=3^e;
    Classical register cardinality C=3^c, c=dim L−dim L_A−dim L_B−2e.

This is a simultaneous attainable memory schedule for all cuts (not merely a dimension bound on an arbitrary state purification). With unlimited classical information, the minimum coherent dimension is D; with that minimum dimension, the minimum classical cardinality at the cut is C. Both refer to a circuit with no hidden persistent register or cross-cut shared quantum ancilla.

## Lower bounds

By symplectic elimination on the restricted form, choose e pairs Z with canonical symplectic form on A and opposite on B; remaining R is orthogonal to Z after either local projection and its A and B projections are isotropic. Apply local Clifford normal form on the two *Choi* regions: e Bell pairs factor and the residual R is a commuting correlated state. The Bell component forces any hybrid process with quantum memory dimension d (arbitrary classical communication) to have d≥3^e, via Schmidt number monotonicity.

In the orthogonal Pauli coefficient matrix of J_AB, nonzero entries form rectangular rank-one blocks indexed by L/(L_A+L_B). The signs factor as a character along each independent local subgroup; disjoint blocks have disjoint row and column sets. Equivalently choose a fixed unrestricted Weyl row/column for each coset, then multiply independently by the local subgroup characters. Hence the operator-Schmidt rank is exactly 3^(2e+c). A hybrid memory of C' classical values and d coherent levels factorizes the temporal operator space through a direct sum of C' matrix spaces of dimension d², giving C' d² ≥ 3^(2e+c). At d=3^e this forces C'≥3^c. The proof allows fresh ancillas, classical randomness, adaptive processing; it does not count unlimited classical storage as free when asserting the classical cardinality bound.

## Constructive causal upper bound

Use precisely the same symplectic decomposition L=span(Z)⊕R. In local Choi bases the normalized state has a Bell factor between A's e distinguished canonical pairs and B's e partners, times a commuting residual. Resolve A's projected R into orthogonal character sectors α. Of the nominal 3^rank(R_Aprojection) possibilities, constraints from L_A remove rank(L_A) independent labels. Exactly 3^c remain, all equally probable for a stabilizer state. Projection gives positive normalized mutually orthogonal A operators τ_Aα, and conditional normalized positive B states τ_Bα; choose local Clifford bases only as a mathematical factorization (not as an assumed physical time-local operation).

For the past instrument replace the B half of each Bell by a fresh outgoing e-qutrit memory. Its Choi operator in branch α is pα V_A(Φ_{a,m}⊗τ_Aα)V_A†. Summing branches and tracing memory restores J_A. For the future conditional process replace the A half with the incoming memory m, using V_B(Φ_{m,b}⊗τ_Bα)V_B†. It is a deterministic ordered process on memory and future inputs: expand each Bell projector in matrix units; the A-side matrices V_A(|i><j|⊗τ_Aα)V_A† are linearly independent across i,j,α owing to orthogonal supports. Apply the original comb trace equations. Independence forces the equations for every future conditional Choi operator separately, including the final condition giving the maximally mixed input memory. This is stronger than saying an arbitrary Choi-region basis change is a physically allowable gate. The CP instrument and ordered future channels are physically implemented by the standard comb realization theorem. Contract their memory via the normalized Choi link product and sum α to reproduce J_AB.

## Optimal quantum memory at *all* cuts

Start at the first cut, where the past instrument is just one ordinary physical subchannel with quantum memory output. Each conditional future comb is again a stabilizer comb: the memory Weyl labels replace the projected A Bell pairs, while R contributes only its B projection with character inherited from the selected α. All later restricted alternating forms pull back exactly to the old forms on L. Indeed Z's symplectic form on A is represented by the memory labels, whereas R's form and cross terms on A vanish. The quotient kernel consists of A-only R labels and is in the radical of *every* later cut form. It follows that the rank 2e at each later cut is unchanged in every branch. Repeating the construction attains the optimal quantum memory dimensions at all nontrivial cuts simultaneously. Classical labels may be retained across stages, so the construction proves the matching minimal classical cardinality at a **specified** cut, not simultaneous optimal classical compression. If every e=0, all single-slot restrictions commute (their forms are differences of successive prefix forms). Joint orthogonal local character resolution yields a classical sequential instrument: conditioning on each history, the causal trace equations imply its next-outcome CP instrument sums to a trace-preserving map. Thus every-cut zero Bell rank is both necessary and sufficient for an entirely classical memory implementation of a stabilizer comb, at arbitrary length.

The qutrit W33 geometry remains a representation of input/output operator labels, but a physically admissible *history* has additional causal constraints. Exact memory costs are determined by symplectic restrictions and classical residual correlations, not single-time state counts or entropy alone. No claim about physically realizing these memories within one photon without extra degrees of freedom, or about deriving cosmological time.

## Replay

Run `python cut_memory.py` for deterministic random causal stabilizer examples from two through six slots. Exact mod-three symplectic elimination, future causality, all later form pullbacks, and the predicted operator-Schmidt exponent identities are checked at every cut. This is a sampled set of combs verifying the algebra, not an exhaustive n>1 census. The proof above is all-n, all prime q (replace 3 with q), and numerical sampling here is q=3.

## Complete two-slot joint resource census

For the first prefix let k=2−dim L_A, and r be the second extension dimension. The causal extension is a graph of a map from an r-dimensional output subspace into K_A⊕I_B, where K_A=L_A^⊥/L_A has dimension 2k. Write f_A for the projection into K_A. Then

    e = rank(f_A^* omega_A)/2, c = rank(f_A)−2e.

For r=0 both vanish. For r=1 there are q+1 choices of output ray, q² choices for its input label, and either 1 or q^(2k)−1 choices for its K_A label. For r=2 assign two image vectors in K_A. If they have form value λ, the input-image pair has form −1−λ. In dimension 2k the number of ordered pairs with fixed form value λ is

    N_k(λ)=(q^(2k)−1)q^(2k−1)+δ_(λ,0)q^(2k), k>0,
    N_0(λ)=δ_(λ,0).

For λ=0, the ranks 0,1,2 have counts 1, (q^(2k)−1)(q²−1)/(q−1), and the remaining N_k(0) minus those. For λ≠0 necessarily e=1,c=0. Multiply by N_1(−1−λ) and the number of first-slot prefixes (1 for k=2, (q+1)q² for k=1, q(q²−1) for k=0). Multiplying each term by q^(2−k+r) restores stabilizer-character counts.

The full ternary census is:

| minimum quantum D | minimum classical C at that D | geometries | character-labelled processes |
|---|---|---:|---:|
| 1 | 1 | 3,721 | 105,625 |
| 1 | 3 | 48,576 | 917,568 |
| 1 | 9 | 46,080 | 414,720 |
| 3 | 1 | 172,368 | 2,437,776 |

Totals 270,745 and 3,875,689 reproduce the old census. The new fact is the exact joint memory breakdown; at two slots a memory-requiring qutrit process needs no supplemental classical pointer in the minimal stabilizer implementation. 3,721=61² is the memoryless product count. The census is unweighted, not a statement that physical processes are naturally sampled from the stabilizer family. Replay `cut_census.py`: exact formulas through q=31 plus independent explicit pair enumeration in smaller fields.
