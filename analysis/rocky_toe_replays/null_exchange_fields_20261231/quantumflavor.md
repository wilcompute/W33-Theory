# Local correlated quantum flavor selection: continuous obstruction and discrete escape

## What is being repaired

The earlier [finite replica calculation](https://github.com/wilcompute/W33-Theory/commit/5cfa8c3ac40a0b452916bf6e55079973abf14774) showed that the quantized four-copy Hartree score can exceed the Hartree optimum 1/4, by an explicit entangled witness 7/9 and a larger numerical eigenvalue 11/12. Its mean-field de Finetti escape requires all-to-all large-N interactions. The [parallel Pass13177](https://github.com/wilcompute/W33-Theory/blob/d9d492e5c0e167fa8c40d0116e0bab841e3c3a7a/analysis/PASS13177_FIVE_PLACES.md) independently confirms a continuous variational selector but does not settle finite quantum replica correlations. This pass supplies a finite local no-go and a discrete alternative. It does not derive the Standard Model vacuum, CKM coefficients or chirality.

## Exact continuous-gauge no-go

Fix a chosen family chirp h, family plane basis u,v orthogonal to h, a pure left vector l and orthonormal right vectors r0,r1. Define two orthogonal within-record Schmidt components a=u⊗l⊗r0, b=v⊗l⊗r1. The desired rank-two record is ψ=(a+b)/sqrt(2), with right and family marginal eigenvalues (1/2,1/2,0). Consider any Hermitian Hamiltonian H of N entire records satisfying continuous collective SU3_R covariance, and assume ψ^⊗N is an exact ground vector. The diagonal torus element diag(e^{iθ},e^{-iθ},1) takes each record to

    ψθ = (e^{iθ} a + e^{-iθ} b)/sqrt(2).

Every ψθ^⊗N is then a ground vector, and the ground eigenspace is linear. Its exact finite Fourier projection at θ_j=πj/(N+1) is

    (1/(N+1)) sum_j e^{-iNθ_j} ψθ_j^⊗N = 2^{-N/2} a^⊗N.

The conjugate extreme similarly isolates b^⊗N. Thus the ground eigenspace must also contain **rank-one Schmidt-product records**, which do not have the desired family entanglement. This is independent of locality, permutation symmetry and whether the Hamiltonian is frustration free. It concerns exactly selected tensor powers of a gauge-variant Hartree representative. If imposing a physical Gauss-law singlet sector, the starting tensor powers generally are not states of that sector and the hypothesis no longer applies; one must model an explicitly relational Higgs/reference system.

For a PSD k-body term commuting with the torus, if its expectation on ψ^⊗k is at most ε above zero, its expectation on a^⊗k is at most 2^k ε: the central product's charge decomposition has extreme weight 2^-k and cross-charge matrix elements vanish. The coefficient is sharp by the projector onto the extreme charge sector. A finite-angle exact orbit test for N=2..12 checks the Fourier isolation. This explains why a generic continuous-symmetry-invariant positive parent cannot exactly repair the previous Hartree mechanism without changing the ground-state concept or adding degrees of freedom. It does not prohibit approximate symmetry breaking, a mixed gauge-invariant vacuum or thermodynamic ground-state phases.

## Discrete escape: local swaps and ternary coherent replacement

Restrict each record to d=2 or d=3 explicitly supplied orthogonal components |a_j>, j=0...d-1. For d=2 use the Schmidt pair above; for d=3 an example with genuine tripartite F,L,R entanglement takes a_j=|j,j,j>, so the desired single-record states are balanced GHZ-like triples. The physical implementation of the retained subspace is not derived. One may embed the effective Hamiltonian by an on-site positive support penalty and operators that vanish outside that retained subspace, but this deliberately supplies its frame. It is not a continuous SU3 gauge-invariant parent.

On an open chain of N records define a bounded-degree frustration-free Hamiltonian consisting of:

* Adjacent record antisymmetry projector (I-Swap)/2.
* On each consecutive triple, the projector onto the zero-sum subspace of {|a_j a_j a_j>}; equivalently, on equal-label triples use I - |G><G|, G=(1/sqrt(d)) sum_j |a_j a_j a_j>, and zero outside these triples.

The latter term is a coherent ternary replacement rule. These interactions are genuinely Hermitian and positive, have range at most three records, and commute with independent collective Z3 phases on each label. The desired branch orbit is

    ψ_s = (1/sqrt(d)) sum_j ω^{s_j}|a_j>,
    s_0=0, s_1,...,s_{d-1}∈Z3.

Within a branch every record is maximally entangled over its d retained Schmidt components. All tensor powers ψ_s^⊗N have zero energy. More importantly these are the **only** product ground states: swaps require each local pure factor identical, and the triple constraint imposes c_0³=c_1³=...=c_(d-1)³, so all coefficients have equal magnitude with cube-root relative phases. Rank-one products instead pay (N-2)(1-1/d).

### Exact global kernel

Swaps generate permutations of the whole record slots. Any vector in their common kernel has the same amplitude on every basis string with a given composition n=(n_0,...,n_(d-1)). Triple replacement forces equality under adding three to one component and subtracting three from another. Compositions are connected exactly within a specified residue class n mod 3: write n_j=residue_j+3k_j with k_j nonnegative and fixed sum, and move one triple at a time. Therefore the full common kernel consists exactly of constant vectors in residue-class sectors. The Fourier characters of Z3^(d-1) give the equivalent span of the homogeneous product branches. The dimension is 3 for d=2,N>=3; 8 for d=3,N=3; and 9 for d=3,N>=4. No extra entangled replica ground state can carry a different local statistical phase in the infinite-chain limit. Quantum cats still exist within that ground space.

This repairs the independent-record loophole only for the **discrete** supplied internal support. The continuous Lie-group proof cannot project each exact Hamming charge in a Z3 orbit; charges differing by multiples of three interfere. The resulting phase symmetry is finite, and no physical argument yet licenses replacing continuous SU3 by this clock subgroup.

### Finite and thermodynamic gap

The code builds the full sparse Hamiltonian matrices, sorts by occupation residue, and diagonalizes each sector to check that the normalized all-ones vector is the sole zero eigenstate. In d=2,N=3..13 (up to 8192 states), observed gap ranges .292893 to .5; final N=13 gap .348488. For d=3,N=3..8 (up to 6561 states), observed gap ranges .128811 to .5; N=8 gap .134043. These are numerical values, not exact gap estimates.

A uniform positive lower gap follows abstractly from the established one-dimensional product/block-injective MPS parent gap theorem for a finite collection of distinct normalized product rays (see [Nachtergaele, cond-mat/9410110](https://arxiv.org/abs/cond-mat/9410110) and [Pérez-García et al., quant-ph/0608197](https://arxiv.org/abs/quant-ph/0608197)). In detail, let L be a fixed sufficiently large interaction block for the parent projector onto the complement of G_L=span{ψ_s^⊗L}. The block version H_L of the given local swap/triple Hamiltonian has exactly this kernel by the residue proof, hence a finite positive gap δ_L. Summing translated block inequalities gives (L-1) H_N >= δ_L sum_I (I-P_G_L)_I, since a given local term appears in at most L-1 windows. The sufficiently long canonical projector parent has a uniform positive gap γ_L and exactly the same global ground space, since the product branches become linearly independent after finite blocking (their overlaps tend to zero exponentially). Therefore H_N's gap is bounded below by δ_L γ_L/(L-1)>0 for sufficiently large N. This invokes the known theorem rather than extracting a numerical thermodynamic bound from the finite data. It is a genuinely local one-dimensional comparison, not a three-dimensional gauge-field model.

### All replica cats have controlled local statistics

Let B=3^(d-1) be the branch count and s=max_(a≠b)|<ψ_a|ψ_b>|, equal to 1/2 or 1/sqrt(3). Any normalized N-record ground vector is a superposition sum c_j ψ_j^⊗N. The Gram estimate 1-(B-1)s^N gives sum|c|² <= [1-(B-1)s^N]^-1. For fixed k<N its local reduced density differs in trace distance from the mixture with branch probabilities |c_j|²/sum|c|² by at most

    (B-1)(s^(N-k)+s^N) / [2 (1-(B-1)s^N)].

The numerator estimates off-diagonal partial trace terms and the difference in normalization, respectively. The bound tends exponentially to zero, independently of the superposition, unlike the earlier four-copy variational violation. Numerically the equal cats at N=50,k=2 give distances 2.07e-15 (d=2) and 2.36e-12 (d=3). The arbitrary-cat bounds are 4.44e-15 and 1.89e-11.

A symmetry-averaged mixture may lose single-record entanglement; the maximally entangled ψ_s is the *conditional phase branch*, not necessarily a one-record reduction of a symmetric cat. One possible operational reference is discriminate the branches by the square-root measurement on m records of a known uniform product-branch ensemble. Its success is (Tr sqrt(G^∘m)/B)^2, using the group-circulant overlap Gram. At m=6 and 12, d=2 success .99987886 and .99999997; d=3 .99780170 and .99999718. This shows conditional phase information is accessible with a small finite reference, not that a symmetric state chooses a universal physical phase without measurement. The reference also does not determine the orientation needed by physical CP violation.

Run `python quantumflavor.py`; generates quantumflavor.json. All sparse sector, Fourier projection, gap and reduced-state comparison assertions executed successfully. Scope: an exact finite-ground-state result, a cited thermodynamic comparison and numerical examples; supplied support/phase subgroup, no actual flavor masses, spontaneous chirality or gauge-coupled vacuum selection.
