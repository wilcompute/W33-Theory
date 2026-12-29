# Exact local clock dressing of the quiet vacuum

Compared [Life v0.10](https://github.com/wilcompute/W33-Theory/commit/a60797526f0bc1e82c9fbe368b0b1ff23e741987) and [Pass 13122](https://github.com/wilcompute/W33-Theory/blob/e38e07b575d488044aae8c2b3f0c99a125a67729/analysis/PASS13122_ROUND.md); the former addresses autonomous carry and source tensor exchange, but the new clock here tests the quiet state, not elapsed physical time. Pass 13123 was reserved during lookup.

## Measurement-free parent

Assume distinct roots of the quiet quartic f_J and N=4B. Partition the ring into B four-spin blocks; supply one three-state clock per block. Let E be the native exchange tensor J applied to middle spins 2,3; we may divide it by any positive nonzero bound on its norm, without changing the quiet constraint. Let P12 and P34 be two adjacent singlet projectors within that block.

A clock-resolved state has data components ψ0, ψ1, ψ2. Give it local positive propagation and terminal penalties whose quadratic form is exactly

    ||ψ1−Eψ0||² + ||ψ2−P12ψ1||² + ||P34ψ2||² .

These are ordinary time-independent Hermitian positive operators. For instance the first is |0><0|⊗E²+|1><1|⊗I−(|0><1|+|1><0|)⊗E; E² still acts on only its two spins. The second is the same block with E replaced by P12 and clock labels shifted. The terminal term is |2><2|⊗P34. All involve at most two data spins and one clock; no coherent pulse choice, meter, phase fitting or postselection is needed. Each data block also has adjacent singlet penalties conditioned on its clock label being zero. Across each block boundary the corresponding adjacent singlet penalty is conditioned on BOTH clock labels being zero (four bodies, but each physical interaction touches only its adjacent data-spin pair).

The first two terms on each block impose the exact history embedding

    Tψ = |0>ψ + |1>Eψ + |2>P12Eψ.

T is injective because its clock-zero component is identity. All global states satisfying propagation alone are therefore precisely (⊗ T) Ψ for arbitrary bare-data Ψ. This follows by solving the constraints on disjoint blocks separately, not by pretending that overlapping clock histories commute. A clock-zero singlet condition within a block is equivalent to the corresponding condition on Ψ: the other-block T factors are injective. The same equivalence holds for the boundary tests on both clock-zero labels. Thus all bare data are fully symmetric. The terminal test imposes P34P12 E Ψ=0. Since P34P12 is the double-singlet projector and the bare data are symmetric, the preceding exact factorization identifies this row with the quartic quiet row (nonzero scalar normalization if E rescaled). Each bare uniform quiet ray obeys every constraint. The prior symmetric-power contraction theorem proves that the bare kernel has dimension four; the history kernel is exactly its injective image. Consequently the ground span is exactly

    span { w_a^⊗B : a=1,...,4 },
    w_a = T(v_a^⊗4)/||T(v_a^⊗4)||.

These are genuine locally dressed vacuum states of an autonomous, positive, frustration-free Hamiltonian. The clocks are static auxiliary species with quantum dynamics under this Hamiltonian, not externally prescribed time steps. The construction neither asserts dissipative relaxation under unitary evolution nor derives the presence of these auxiliary species from the original exchange-only law. The block layout breaks microscopic translation by one spin; translation by blocks is exact. No physical direction has been chosen; the four branches are degenerate and all superpositions survive. A uniformly gapped uniquely selected branch under finite native perturbation is not established.

## Uniform gap for this augmented parent

Any open chain of M complete blocks with M≥1 has the same four product-label ground states by the preceding argument, without ring closure. Let r_d=max_{a≠b}|<w_a,w_b>|<1, since T injective and the four original coherent rays distinct. Taking ||E||≤1 by a single norm rescaling gives I≤T†T≤3I. For normalized bare block rays x,y, distance to the other ray's span after T is at least sqrt(1−|<x,y>|²). Divide by ||Tx||≤sqrt(3), giving 1−|<Tx/||Tx||,Ty/||Ty||>|² ≥ (1−|<x,y>|²)/3. In terms of the maximal single-spin overlap r, this yields r_d²≤1−(1−r^8)/3. Thus the new dressed labels remain uniformly separated at any fixed J with distinct roots.

Apply the product-parent overlap proof from the earlier packet directly on this enlarged block lattice: partition into cells of ℓ through 2ℓ−1 complete blocks with ℓ≥3 and 21 r_d^ℓ+9 r_d^(2ℓ)<1/2. Adjacent pair-ground projectors have exact triple intersection and their product differs from triple projector by no more than this ε; this follows by the same Gram and outer-product estimate, because the dressed vacua are still products of a finite set of distinct block rays. Adjacent complement projector anticommutator ≥−ε times their sum, yielding gap ≥1−2ε for the coarse projector parent. For each finite open adjacent-cell pair, the actual clock parent has exactly the same kernel and strictly positive smallest nonzero eigenvalue; let γ be the minimum over the finitely many lengths. Summing such pair inequalities counts every actual Hamiltonian term at most twice, so gap ≥γ(1−2ε)/2 for sufficiently long chains; finite shorter chains contribute a positive finite minimum. This proves volume independence at fixed local couplings, not a numerical estimate of γ. For the diagonal exchange witness, r=1/sqrt(2) gives r_d≤sqrt(11/16), so ℓ=23 achieves ε<1/2 from the stated bounds.

## Exact replay and scope

The modular replay builds all six sets of linear local constraints for one three-level clock block (2 propagation, 3 internal conditioned singlet, 1 terminal), dimension 48. For the generic integer witness J=((4,5,7),(11,13,17),(19,23,29)), it uses i=16 modulo 257 and inv(2) for singlet projectors. Its 96 constraint rows have exact rank 44. It also verifies the explicit quiet polynomial is square-free modulo 257; by rational-complex lifting it has distinct roots over C (leading coefficient nonzero). The modular rank lower bound and the four coherent solutions yield exact dimension four over C. This numerically does not estimate the physical gap; the analytical argument above supplies existence of a positive uniform gap. Replay: node dec29d_quiet.js. Output: constraintRows=96, hilbert=48, rank=44, kernel=4, followed by square-free confirmation.

This generalizes the previous heralded exchange-singlet factorization and avoids its measurement premise, but does not pretend the larger Hamiltonian is the unmodified primitive exchange. For a genuinely autonomous preparation, or a unique energetically selected branch, one must account for how the local clock and penalty dynamics themselves arise and how degeneracy is removed. Related mathematical references: [history Hamiltionians with linear clocks](https://arxiv.org/abs/1609.08571), [product-vacuum gap theorem](https://arxiv.org/abs/cond-mat/9410110).

