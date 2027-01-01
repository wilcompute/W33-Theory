# The Lorentz-oriented four-volume comparator is a protected logical Pauli

This connects the preceding clock/singlet metric to native tetrahedral orientation, previous four-spin exchange and loss-code work (e.g. Life sections 08zzzs_tetrahedral_clock_reciprocal and 08zzzt_force_recovery). The singlet metric itself has independent primary precedent: [Lorentzian symmetries of quantum information](https://arxiv.org/abs/2604.07471); collective spin-zero protected qubits and exchange gates have established precedent in [Bacon et al., Universal Fault-Tolerant Computation on Decoherence-Free Subspaces](https://arxiv.org/abs/quant-ph/9909058). The result here identifies the explicit **Minkowski null four-volume determinant** with the protected observable and its threshold visibility, not a discovery of the known DFS code.

For four independent future null normalized direction spinors, let k_i=(1,n_i). Define σ_0=I and the Hermitian observable

    V = sum_(π in S4) sgn(π) σ_(π0)⊗σ_(π1)⊗σ_(π2)⊗σ_(π3).

Then its product-state expectation is det[k_i], precisely oriented four-parallelotope volume (simplex volume would include factorial normalization). For arbitrary unnormalized positive two-by-two matrices replace each row by Tr(σ_μ ρ_i).

Under simultaneous A∈SL(2,C), ρ_i→Aρ_i A†, the row vectors undergo the proper Lorentz transformation with determinant one. Consequently

    (A†)^(⊗4) V A^(⊗4)=V

as an exact operator identity, since product states span operator space. This is **unnormalized congruence**; normalized local postselected filters divide by their probabilities and are not free reversible physical boost gates. The 64 actual complex determinant-one shear products test both operator congruence and classical determinant directly (max residual <5e−15).

## Algebra of all such observables

For N spinors, a Hermitian O satisfying A†⊗N O A⊗N=O for every simultaneous determinant-one spinor filter commutes with common SU(2). Schur-Weyl decomposition gives O=⊕_j I_(2j+1)⊗O_j. A diagonal boost exp(sσ_z/2) on every spin acts as exp(s J_z). In any j>0 block a nonzero magnetization m yields e^(2sm)O_j=O_j for every s, hence O_j=0. Conversely SL2 acts identically on spin-zero states. Thus the whole invariant real observable algebra is the Hermitian algebra on total singlets. Odd N has no invariant nonzero Hermitian observable under this condition. Even N=2r has algebra dimension Catalan(r)^2. Direct simultaneous generator constraint nullities for N=1,2,3,4 are (0,1,0,4).

## Volume and orientation code

The 24 Pauli products give the exact matrix identity

    V² = 192 P_(j=0).

Proof: V alternates under permutations of the four sites. It is also a rotation scalar and congruence invariant, hence supported only on the two-dimensional total singlet. Trace is zero; the orthogonality of the distinct Pauli products gives Tr V²=24*16=384. Therefore the two eigenvalues are ±8√3, with the remaining fourteen zero. The exact matrices confirm the square identity and all 24 permutation signs.

All pure or mixed product states satisfy |<V>|≤16/(3√3). To see this, let X be the 4×3 direction matrix and center its rows. The determinant squared is 4 det[Xᵀ(I−11ᵀ/4)X]. The centered Gram is positive with trace ≤4 and determinant ≤(4/3)^3 by AM-GM. A regular tetrahedral product attains equality. Convexity extends the bound to all separable states. The extremal quantum orientation exceeds that bound by exactly 9/2; it is a strong entanglement witness, not evidence of classical volume larger than the corresponding Minkowski geometry.

Because this volume is a logical Pauli on the spin-zero subspace, the code has a new orientation interpretation. Any single-spin Pauli compresses to zero by rotational covariance, and identity compresses to identity; one complete lost site is correctable. The two opposite volume eigenstates are also entirely indistinguishable on **any pair** of surviving spins. Their reductions commute with common rotation and both have pair swap expectation zero (swap anticommutes with V on the code); hence their reduced singlet probability equals 1/2. But pair swap has nontrivial off-diagonal compression, so this is protection of the classical orientation bit against two-share observation, not correction of two erasures of an arbitrary qubit.

Every triple of shares distinguishes the two signs perfectly (trace distance one, all four triple choices tested). Thus this is an exact (3,4) classical threshold hiding of signed null four-volume with a separate [[4,1,2]] coherent erasure code. It links orientation, Lorentz covariance of unnormalized spinor data, and protected information, but physical generation of the logical volume Hamiltonian or its spacetime coupling remains open.

## Exact exchange-only orientation readout

Let S_ij be the spin SWAP and C_ijk=S_ij S_jk the ordered three-cycle. Pauli multiplication gives the triple chirality χ_ijk=2i(C_ijk−C_ijk†). Expanding the determinant along its identity slot yields the exact full-space operator identity

    V=2i sum_i (-1)^i (C_[others in order]−C_[others in order]†).

On the singlet code each outward oriented triple has the same compression; in particular V=8i(C_123−C_123†) there (zero-based labels). C_123³=I, with the two orientation eigenstates in the two nontrivial ternary phases. A three-level pointer prepared uniformly, controlling C_123^a for a=0,1,2, followed by inverse ternary Fourier, reads the orientation with certainty. The exact matrix identity and all pointer branches are verified; only two elementary swaps per C, acting on three shares, are needed. This is a readout using supplied controlled SWAP and Fourier gates, not an autonomous Hamiltonian or an energy calibration. It recovers the same signed physical comparator from ordinary exchange order, without a directly supplied four-body volume term.
