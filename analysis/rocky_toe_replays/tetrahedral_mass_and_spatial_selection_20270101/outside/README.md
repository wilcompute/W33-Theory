# All-cut causal Pascal memory: simultaneous realizability and a typical coherent-memory barrier

## Scope and provenance

This extends the causal Pascal census in `native_exchange_eligibility_20270101/outside` (rank recursion, rank-theta law and a one-cut memory theorem). Repository comparison via searches for stabilizer comb, predictive algebra, temporal memory and simultaneous-cut compression also identified `causal_memory_embedding_20261231/temporal.md`, `bare_exchange_minimal_memory_20261229/temporal.md`, `autonomous_exchange_geometry_20261231/temporal.md`, and `reciprocal_volume_witness_20270101/temporalwitness.md`. Those are relevant memory/temporal constructions, not grounds for claiming an exhaustive novelty audit. The new targets here are simultaneous attainment across *every* cut, and the asymptotically typical complete memory profile of the previous combinatorial ensemble.

Primary sources: [Chiribella, D'Ariano and Perinotti, quantum combs](https://arxiv.org/abs/0904.4483); [Bisio et al., memory cost of quantum protocols](https://arxiv.org/abs/1112.3853) (the general memory cost is a global optimization, not independent cut costs); [Hostens, Dehaene and De Moor, qudit stabilizers and Clifford arithmetic](https://arxiv.org/abs/quant-ph/0408190); [Dahlsten and Plenio, exact entanglement probability in stabilizer states](https://arxiv.org/abs/quant-ph/0511119); [Smith and Leung, typical entanglement of stabilizer states](https://arxiv.org/abs/quant-ph/0510232). The specific causal support distribution below is not the distribution of unrestricted pure stabilizer states in those last two works.

## 1. Memory costs at multiple cuts are compatible in this family

Let q be an odd prime and S the isotropic support of a normalized causal stabilizer Choi projector on n input-output qudit slots. Use the preceding pass's notation at cut j: S_j is the exactly prefix-supported subgroup of rank k_j, P_j=S_j^perp/S_j is the prefix logical symplectic space of dimension d_j=4j-2k_j, and K_j is the image of the full support's prefix projections in P_j. Write t_j=dim K_j, 2e_j=rank of the alternating form on K_j and c_j=t_j-2e_j. The previous single-cut theorem gives minimal total memory dimension q^(e_j+c_j), with coherent dimension q^e_j if classical memory is free.

**Simultaneous theorem.** Every such comb admits a single sequential realization attaining all those single-cut optima, including coherent optima with separate classical registers. In particular there is no additional global compatibility overhead in this family.

Proof. Build a sequential pure realization from minimal purifications of the normalized prefix Choi projectors. At step j the memory E_j purifies the prefix code, of dimension q^(2j-k_j); the Choi trace hierarchy supplies an isometry from E_(j-1) and incoming qudit to outgoing qudit and E_j. Use stabilizer purifications, which exist by symplectic normal form; the isometry's Choi state is obtained by contracting the two prefix purifications on their common prefix, i.e. a stabilizer Bell projection. It is pure and trace preserving by the hierarchy. Thus the sequential realization can be taken stabilizer.

On E_j consider the normalized conditional expectation onto the transpose of the algebra spanned by Weyls labelled by K_j. This expectation is the uniform conjugation twirl over the Weyls labelled by the symplectic annihilator K_j^perp in P_j. Irrelevant scalar phases cancel. Its image algebra is M_(q^e_j) tensor a diagonal algebra with q^c_j sectors, with discarded multiplicity factors. Symplectic Gram-Schmidt gives a Clifford normal form in which the expectation consists of dephasing the c_j commuting labels and discarding the irrelevant factors (on decoding: reinsert normalized identities). This factors through a memory of total dimension q^(e_j+c_j).

Each individual twirl leaves the eventual target Choi unchanged: the prefix purification is maximally entangled between the prefix code and E_j. Acting by a transpose logical Weyl on E_j therefore equals acting by the corresponding Weyl on the emitted prefix. The latter commutes with every full stabilizer because its label lies in K_j^perp, and hence its conjugation leaves the full signed projector unchanged. This reasoning also covers simultaneity: after inserting earlier twirls, each term of their mixture is just an earlier-past Weyl conjugation of the original pure evolution, by pulling it back at its time of insertion. At the next cut, that earlier-past Weyl commutes with the current memory Weyl; pull the new memory Weyl back in this term too. Inductively all inserted memory Weyls become past logical symmetries of the same target Choi projector. Their product is still a symmetry. Inserting all conditional expectations, each factored into its encoder and decoder, therefore reproduces the original comb exactly and simultaneously attains the lower bounds. This is a statement of existence, not a physical architecture restricted to a particular gate set or connectivity.

## 2. Generic histories require an exponentially growing coherent carrier

Use the exact causal Pascal ensemble of the preceding pass: uniform eligible isotropic supports, or uniform signed projector states. It was proved there that k-n, the number h of rank-one steps, and the weighted inversion cost I=sum_{a<b} max(r_a-r_b,0) of the rank path are tight as n grows. Indeed the sorted-path weight is Gaussian in rank offset and h; ordinary Gaussian multinomial bounds control the weighted inversion sums, with each reversal costing q^-4 per unit I. Thus uniformly across all cuts the prefix ranks satisfy

    k_j=max(0,2j-n)+O_p(1).

To see this, reorder the word to all zeros then ones then twos; the sorted running sum differs from max(0,2j-n) by O(|k-n|+h), and at most I adjacent inversions each change a running sum by at most two. Write m_j=k-k_j, the number of remaining independent stabilizer rows.

Condition on a rank path. At cut j, project every later new graph row into P_j. The current already-added rows have independent future projections: a nontrivial combination with zero future projection would contradict the definition of S_j. Consequently the linear orthogonality equations on a next row can be solved in its future coordinates for any prescribed prefix coordinate in P_j, by nondegeneracy of the future symplectic form (including next input). Uniform lift before new intra-step pairing tests projects uniformly to P_j. A rank-one extension needs no additional pairing condition. A rank-two extension uses two independent uniform lifts, conditioned to have pairing -1 in the nondegenerate prior quotient plus new input. This event has probability (1-q^-D)/q for D>=2. Consequently the projected pair probability is at most 2q times that of two independent uniform P_j vectors. This bound holds conditional on all prior hidden coordinates. The joint distribution of the m_j projected rows is therefore dominated by (2q)^n times that of an iid uniform d_j by m_j matrix. Its span is precisely K_j. Choice of lift modulo the prior support may be made by sampling a uniform representative, and changes no final projected span.

For an iid d by m matrix, a rank shortfall r below min(d,m) has probability at most B_q(n+1) q^(-r^2), from the Gaussian-subspace count (use d,m=O(n) and adjust the harmless prefactor), where B_q=product_{i>=1}(1-q^-i)^(-1). Conditional on rank t, its span is uniform over t-subspaces. A radical of dimension at least r implies an isotropic r-space R with R <= K <= R^perp. Thus its probability is bounded by

    Iso_q(d/2,r) * Gaussian_q(d-2r,t-r)/Gaussian_q(d,t)
    <= B_q^2 q^(-r(r-1)/2).

Incompatible dimensions give zero. The exponent follows from subtracting subspace exponents: Iso has leading exponent dr-(3r²-r)/2, while the quotient-space ratio contributes -dr+r². With r proportional to n, both probabilities are q^(-Omega(n²)); the domination factor (2q)^n and an n-cut union bound are absorbed. Therefore uniformly across all cuts,

    t_j=min(d_j,m_j)+o_p(n),   c_j=o_p(n).

The coherent log dimension e_j=(t_j-c_j)/2 and total memory log dimension e_j+c_j must both converge, after division by n, to the SAME deterministic profile

    f(x)=min(2x, 1/2, 1-x), x=j/n.

In particular the peak coherent dimension (even with arbitrarily much free classical memory), and the peak total memory dimension, are both q^(n/2+o_p(n)). The simultaneous theorem shows these leading costs can be attained in one process. A generic causal stabilizer history in this ensemble is therefore not implementable by a single fixed-dimensional qutrit repeatedly reused as the only persistent quantum carrier, even allowing unlimited classical memory and adaptive control. This is not an assertion about the actual physical distribution of histories or a single-photon ontology; it instead specifies a concrete mathematical restriction on the histories such an architecture can realize.

## 3. Exact finite radical counting

A related finite identity: in dimension d=2v, a uniformly chosen t-subspace can have radical c exactly when e=(t-c)/2 is integral and h=v-c, e<=h, c<=v. Its type count is

    Iso_q(v,c) q^(2e(h-e)) Gaussian_(q²)(h,e).

Choose its radical R first; inside R^perp/R choose a nondegenerate 2e-subspace; inverse image is unique. The number of nondegenerate 2e-subspaces is the symplectic group order ratio |Sp(2h,q)|/(|Sp(2e,q)||Sp(2h-2e,q)|), yielding the expression. Summing over c gives the ordinary Gaussian binomial Gaussian_q(d,t), supplying an explicit radical-refined q-Pascal identity. For example in symplectic dimension four, the exact count of isotropic planes is (q+1)(q²+1), and nondegenerate planes q²(q²+1). This uniform-subspace count is not falsely identified with the full causal projected-support distribution; it is used as a domination control.

Another finite cardinality bound: for a fixed total peak memory q^b, pad the stabilizer realization to that memory size at every step. Each local compressed stabilizer channel has a normalized stabilizer Choi projector on 2(b+1) qudits. There are at most

    C(q,b)=sum_r q^r Iso_q(2(b+1),r)

such projectors, and at most C(q,b)^n multiple-slot realizations, with fixed initial blank and final trace. The preceding support census is q^(2n²+O(n)); for fixed b the fraction with bounded total memory is at most q^(-2n²+O(n)). This bound counts all signed local projectors whether causal or not, and is an upper bound only; it assumes no extra shared persistent registers.

## 4. Executed controls and falsifier

Run with Python 3 and NumPy:

    python memory_profile.py
    OPENBLAS_NUM_THREADS=1 python simultaneous.py

`memory_profile.py` tests exact radical count partitions for q=3,5,7 through d=12, direct small RREF plane enumeration at d=4, and samples the exact causal path weights via integer dynamic programming with uniform finite-field graph lifts. It checks causal cut supports, exact pairing and commutant dimensions at selected cuts. It exports complete samples and bounded-memory census controls. In the 12 uniform qutrit depth-40 samples every peak coherent cost was 20 qutrits; total cost was 21 for eleven and 22 for one. At depth 24, every peak coherent cost was 12, total 12 for three and 13 for 21. This is illustrative support for the asymptotic proof, not a fit or a convergence estimate. Uniform sampling here applies to the precisely specified finite stabilizer family.

`simultaneous.py` constructs actual three-slot 729-dimensional qutrit Choi states, their prefix purifications and physical sequential isometries, then inserts the full Weyl twirl at both temporal cuts. Five rank-path examples include classical-only and noncommuting quantum memory, and strict prefix-purifier compression. It verifies the pullback identity, projector/rank of the twirl superoperator, physical isometries, and full Choi reconstruction. Worst full-Choi entry difference 3.04e-17. These finite tests do not replace the general proof. They can falsify the construction independently if either simultaneous twirl changes the Choi or if a physical step fails isometry.

Concrete physical research gate: recover a multi-time Choi process tomographically, compute a robust lower bound on operator-algebra or coherent-memory rank after fitting only experimentally warranted symmetries, and compare to the dimension of the proposed persistent carrier. If, in the exact stabilizer setting, some cut has e_j>1, a single qutrit with arbitrary classical storage and no other persistent quantum degrees cannot implement that process. No inference of a literal universal photon, graviton, fundamental constant, or physical history measure follows from this finite combinatorial result.

