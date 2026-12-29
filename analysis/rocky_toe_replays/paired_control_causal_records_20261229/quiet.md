# Mixed carrier: native context movement, information disturbance, and a finite-range quiet-selector obstruction

Baseline [mixed contact reduction, Life v0.14](https://github.com/wilcompute/W33-Theory/commit/3aa9aca1d627baefcd1e537ced5167b91312530e), including its exact four codes and full-isometry return restriction. This extends the physical carrier question, not the abstract W33 quotient theorem.

On H= C³⊗C⁹, X9³ and Z9³ commute and have simultaneous orthonormal eigenbasis indexed by a,b in F3, with the first spectator qutrit unaffected. For example

    |a,b> = (1/sqrt(3)) Σ_{k=0}² ω^(−ak) |b+3k>,  ω=exp(2πi/3).

X9³ eigenvalue is ω^a and Z9³ has eigenvalue ω^b. The joint rank-three projectors Q_v factor as spectator identity times this gauge state and are finite Fourier polynomials in the two commuting order-three operators. The four rank-nine context projectors P_l sum Q_v over the four lines through origin in F3², l=span(1,0),(0,1),(1,1),(1,2). This is the dual line arrangement of the stabilizer lines; replacing each generator line by its annihilator merely permutes the four contexts. They share the common Q_0 of rank three. The other eight Q_v belong to exactly one context.

## Positive local pinning does not select its own context

For one generator U=X9^(3r) Z9^(3s), the positive Hamiltonian (Δ/3)(2I−U−U†) equals Δ(I−P_l), giving precisely one rank-nine ground code and gap Δ. It explicitly supplies the generator line. Equal positive penalties for all four instead sum to 3Δ(I−Q_0): the common sector is ground and the extra logical qutrit is removed. Arbitrarily unequal positive weights still retain Q_0 (and any strictly positive weights on two distinct lines force exactly Q_0).

There is a stronger many-site obstruction. Suppose a finite-range, positive frustration-free Hamiltonian has every word of V_l^⊗N as a zero state for EACH of the four rank-nine codes V_l. Consider a product word with nonzero labels from distinct lines separated by a run of common-origin sites at least as long as the interaction range. Arrange runs also across the periodic seam. Every local term now sees nonzero characters from at most one context l; extending that local word to a global word entirely in V_l makes it a ground state by hypothesis. Positivity and locality force the term to annihilate the original mixed-context word as well. Hence the whole Hamiltonian annihilates it. Yet the word is orthogonal to span_l V_l^⊗N, because different nonorigin characters pin distinct lines and no global single-context word includes both. This rules out a strictly finite-range positive FF selector whose kernel is exactly the four global context sectors while retaining all their code words. It does not rule out non-FF dynamics, removing the common grade, nonlocal constraints, or adding a separate propagating context register.

Exact control: put the neighboring pair penalty on two distinct nonzero line labels and zero otherwise. This is a diagonal commuting Hamiltonian, local in the mixed carriers, explicitly constructed from Q_v. Its gap above its zero space is an integer ≥1 in unit penalty normalization. The gauge-character transfer matrix has 9 states, with row 0 allowing every state, each other row allowing origin and the two states in its own line. Its invariant two-type matrix is [[1,8],[1,2]]; the remaining eigenvalues are 2 threefold and 0 fourfold. Therefore zero-state ring count is

    ((3+sqrt(33))/2)^N + ((3−sqrt(33))/2)^N + 3·2^N,

times 3^N for spectator labels. Compare desired gauge dimension 4·3^N−3. At N=4 actual gauge dimension is 417 versus desired 321, already 96 extra mixed words. The extra states proliferate exponentially, despite an exact spectral gap. The integer replay verifies the transfer trace through N=12.

## Coherent context changes are possible without extracting context

X9 maps (a,b) to (a,b+1), and Z9 maps to (a−1,b) up to known phases. For any adjacent pair v,w on this character torus, Q_w X9 Q_v or Q_w Z9 Q_v (or adjoint for reverse step) is a partial isometry T_{wv} with T†T=Q_v and TT†=Q_w. Hamiltonian T+T† acts as a swap generator on the two states, with phases removed by diagonal Q_v,Q_w rotations. The shift graph on eight nonorigin labels remains connected after deleting origin (verified). Thus edge generators implement arbitrary permutations of those eight, fixing Q_0. In particular linear automorphisms of F3² permute the four lines, and the corresponding permutations transport all rank-nine code words coherently, including the common grade. These are physical unitary operations on the mixed 27-state carrier. They are outside the restricted return automorphism action when chosen as general filtered swaps. They require character-resolved controls and supplied desired gates; this does not derive their generation from the bare unfiltered cubic primitive or establish a spatially local microscopic decomposition of a 9-level carrier.

## Context tag versus protected logical coherence

An instrument that leaves every state in every V_l exactly unchanged cannot extract the context: in a Stinespring dilation, preserving all superpositions in each V_l forces the environment state to be one constant tag for that V_l. Because the subspaces intersect, all tags must be the same. This is a direct linearity test, not a statistical limitation.

For a concrete nondemolition context-readout class, preserve the character data basis and attach one pure tag r_l to either nonzero grade of line l, and r_0 to the shared zero grade. The only within-code coherence lost by discarding the tag is between zero and nonzero grades, multiplied by c_l=<r_l|r_0>. If the four nonzero-grade tags must be perfectly distinguishable, their orthonormality implies Σ_l |c_l|²≤1. Some line therefore has |c_l|≤1/2. Relative to the maximally mixed rank-nine logical state (spectator unchanged), entanglement fidelity after the tag, with any known phase correction, is

    F_e(l) = 1/9 + 4/9 + (4/9)|c_l| = 5/9+(4/9)|c_l|.

This follows by expanding the maximally entangled probe's nine logical character/family indices; origin-sector fraction is 1/3 and nonzero fraction is 2/3. Worst-line fidelity is at most 7/9. Equality is attainable for all four by taking r_0=(r_1+r_2+r_3+r_4)/2. Keeping an orthogonal separate origin label, as joint character-projector readout does, instead gives 5/9 on every line; conditioning on origin reveals no label. This bound is specific to the basis-preserving pure-tag class. It is not a general optimization over adaptive protocols or code reinitialization; exact no-information-without-disturbance on all code vectors is the stronger premise-independent statement above. Coherent uncomputation can restore the protected superpositions if the record has not been irreversibly copied.

These examples expose why a context-selecting FF quiet start, a reversible context switch, and a physically readable context record are distinct operations. None follows from the rank-nine projector itself.

## Replay and background

Run node dec29g_quiet.js. It checks four-line pairwise intersections, connectivity of the nonorigin shift graph, exact integer transfer traces to N=12 and balanced tag overlaps. The gate and fidelity claims are analytic. [Schumacher, entanglement fidelity](https://arxiv.org/abs/quant-ph/9604023), [Fuchs, information gain versus disturbance](https://arxiv.org/abs/quant-ph/9611010).

