# Exact causal higher-order stabilizer maps for one qutrit slot

The previous 325 channels are first-order records of a three-mode carrier. Now consider a deterministic one-slot higher-order map (superchannel): an unknown single-qutrit CP operation in slot A→B is routed into external channel X→Y. A deterministic superchannel is physically realized by a prechannel X→A M and postchannel B M→Y, where M carries memory across the call ([Chiribella, D'Ariano and Perinotti, Transforming quantum operations](https://arxiv.org/abs/0804.0180)). We classify the subclass whose normalized four-qutrit comb Choi operator is a mixed stabilizer state. This does not include arbitrary convex mixtures of stabilizer combs or nonstabilizer higher-order maps.

## Causality and count

Use normalized Choi state rho_XABY of the channel from inputs XB to outputs AY. The exact deterministic causal trace conditions are

    Tr_Y rho_XABY = rho_XA ⊗ I_B/3,
    Tr_A rho_XA = I_X/3.

They express absence of backward influence from later slot output B into earlier slot input A, including reference correlations. For isotropic Pauli subspace S ⊂ F3^8 of rank r and stabilizer character, rho is a normalized projector. Every Pauli term in S has nonzero coefficient, so these conditions translate without cancellation:
- if Y=0 in any vector of S then B=0;
- among those vectors supported on XA, none nonzero has A=0.

Write K=S∩{Y=0} and k=dim K. The first condition places K in XA alone; the second makes its A-projection injective. Thus K is precisely a causal single-slot prechannel stabilizer subgroup. Counts by k=0,1,2 are 1,36,24, as in the earlier first-order W33 result.

For each K, form K^⊥/K; on XA this gives a residual symplectic space W of dimension 4−2k. Adding B and Y yields W⊕B⊕Y. The quotient S/K has injective Y projection by definition of K, so it is the graph of a linear map from a t-dimensional subspace of Y into W⊕B, t=0,1,2. Let d=6−2k be the residual target dimension. Isotropy requires that map reverse the symplectic pairing restricted to its domain. The counts of graphs for each t are:
- t=0: 1;
- t=1: four projective input rays times 3^d arbitrary target vectors;
- t=2: a full Y basis maps to target vectors u,v with alternating pairing −1. First choose any nonzero u (3^d−1 choices), then v from a nonempty affine hyperplane (3^(d−1) choices).

Each S has exactly 3^(k+t) characters, all respecting trace conditions. Thus the complete table of causal comb counts (r=k+t) is

    k\t        0        1          2
    0          1       8748      1592136
    1        108     104976      2099520
    2        216      23328        46656

Totals by stabilizer rank r=0..4: 1, 8856, 1697328, 2122848, 46656. Total **3,875,689 deterministic one-slot stabilizer combs**. Distinct Choi states uniquely identify the higher-order map on full CP instruments (not necessarily distinguished by testing only trace-preserving slots). Pure combs r=4 force k=t=2 and residual W=0, so S is direct sum of independent graph planes on XA and BY: exactly 216²=46656 Clifford pre/post product processes, no memory interaction. Only 576/91840≈0.6272% of ordinary four-qutrit Lagrangians obey this pure causal comb structure. The verifier enumerates K rays/planes and all 538083 residual vector pairs across the three dimensions using exact finite field arithmetic; the count uses the graph decomposition, not brute-force all 3.9 million density matrices.

## Constructive memory algorithm and sharp lower bound

Rho_XA has rank 3^(2−k). Purify it with memory M of exactly that dimension. Because the marginal on X is maximally mixed, its purification is the normalized Choi vector of an isometry X→AM. Prepare an independent maximally entangled B-reference pair for the later slot output. The combined purification has marginal rho_XAB=rho_XA⊗I_B/3. Every target extension to Y follows from a channel acting on the purifying degrees of freedom M and the outgoing B input (purification uniqueness followed by partial trace). This constructs the pre-isometry/postchannel realization for every comb in the table, giving memory at most 3^(2−k)≤9. The algorithm is finite matrix diagonalization/purification, not an efficient physical gate synthesis or autonomous scheduling law. If pre must be an isometry and all its environment counts as memory, the rank bound is exact. General dissipative implementations may need less in a given case.

Two witnesses distinguish these resource models:

1. Exact bypass superchannel Theta(Phi)=id for all trace-preserving slot channels. Prepare dummy A and store X in M, discard B and return M. This needs and suffices with memory dimension 3: inserting a depolarizing slot means no reference entanglement can pass except across M; a maximally entangled three-level Choi output forces Schmidt number at least three. Its comb state is Bell_XY⊗|0><0|_A⊗I_B/3, a causal stabilizer state.

2. A comb with *genuine nine-dimensional minimum memory*, even allowing dissipative pre/post: choose rank-two commuting stabilizers

    g1 = (X_X X_A) ⊗ (X_B X_Y),
    g2 = (Z_X Z_A^−1) ⊗ (Z_B Z_Y^−1).

Both have independent Y projections; K=0, satisfies exact causal test. On each side XA and BY the two local independent commuting operators define nine Bell eigenstates labeled (u,v) ∈F3². The normalized comb state is the uniform mixture of nine product Bell-eigenstate pairs with right labels (−u,−v), hence has perfect nine-ary classical record correlation across the temporal cut. Prepare the external input X reference and the later B reference independently as in the comb Choi experiment. Measure the left Bell eigenlabel after the pre-step, before the post-step: the nine outcomes are uniform and the right Bell measurement after post-step predicts each perfectly. A memory register M must encode nine conditional states that a single future measurement distinguishes with zero error. Because the later independent reference/input cannot bring side information, the future operation induces a POVM on M itself. Thus the nine memory states have orthogonal supports and dim M≥9. The purification construction attains it. This assumes all persistent resources across the call count as memory (no free pre-shared correlation between the earlier and later apparatus). The witness has only classical correlations across the cut, demonstrating that even separable comb records can have this full memory cost.

Therefore worst-case physical memory of these deterministic one-slot stabilizer processes is exactly two qutrits, despite their external data carrier being just one qutrit. This is a finite causal constraint and information resource law, not a derivation of gravity or microscopic time.

Run node dec29h_temporal.js. All checks exact integers; read prior temporal.md and current master comparison. Primary supermap literature above. No external timed pulses or hardware claim made here.

