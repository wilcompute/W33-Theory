# A screened native qutrit clock, passive positive-exchange preparation and stationary relational records

Baseline master dc0c819512ff76d49c4c4d1912786fdc183f0186 (Life 0.109), screened six-qutrit reference and positive interblock virtual entangler in earlier clock.md. The previous screened reference encoded one qubit. Here there is a distinct, exact rank-three protected singlet clock with positive static two-body exchange. It can be initialized by a positive exchange energy parent and subsequently ticks under one stationary Hamiltonian, rather than a supplied sequence of time pulses.

## 1. Six physical qutrits, one protected ternary clock

Let C be the collective SU(3) quadratic Casimir on six fundamental qutrits, normalized as C=3I+Σ_(i<j)S_ij. Set

    H0=C+(I+S01)/2.

All pair-swap coefficients in H0 are positive (one 3/2 and fourteen 1). A global singlet requires the first pair, if in its antisymmetric conjugate 3, to pair with a fundamental 3 of the remaining four qutrits. By Schur-Weyl duality the fundamental in four qutrits corresponds to Young diagram (2,1,1) of S4, with multiplicity three by the hook formula. Hence H0 has exactly three ground states. The full six-qutrit singlet sector is shape (2,2,2) of S6, dimension five; the other two singlets carry symmetric pair 01 and cost exactly one. The remaining nonglobal-singlet states have smallest Casimir at least three. Consequently the ground dimension is three and the exact parent gap is one.

Because each code state is a global SU(3) singlet, P O_i P=(tr O/3)P for every one-site operator, just as for the preceding screened qubit. All 48 nonidentity single-site Weyl operators have zero ground compression to residual 3.2e-16. This gives exact one known-position erasure protection, not unknown-position correction of every single fault. Pair swaps within the remaining four act nontrivially on the logical qutrit, hence distance exactly two.

## 2. Native static ternary ticks

The residual four permutations act on the three-dimensional sign-twisted standard S4 module (partition (2,1,1)). On the real mean-zero subspace of R4, each swap is the negative of the coordinate permutation. The disjoint pair swaps S23 and S45 have simultaneous eigenvalue pairs (+1,-1), (-1,+1), (-1,-1), each once; (+1,+1) does not occur. The stationary physical Hamiltonian

    H_run=H0+ε(S23+2S45)+3ε I

therefore has exact code energies 0,2ε,4ε. It commutes with H0 and the code. Its physical pair couplings are all positive. The perturbation S23+2S45 has operator norm at most three, so the gap above the logical clock band is at least 1−4ε for 0<ε<1/4: before the uniform scalar shift the outside energy is at least 1−3ε, whereas the clock top energy is ε.

Let |n> be these three energy eigenstates n=0,1,2, and let the logical time states be

    |τ_j>=3^(-1/2)Σ_(n=0)^2 exp(−2π i nj/3)|n>.

For the supplied microscopic energy scale ε, the exact static interval Δt=2π/(6ε) maps |τ_j> to |τ_(j+1)>. The clock repeats every three intervals and evolves continuously between them. At ε=.08 the native physical band energies are 0,.16,.32, the band-to-rest gap is .68, and Δt=13.089969389957. Full physical 729-dimensional evolution confirms the cyclic operation to residual 2.05e-15. The Hamiltonian does not require a per-tick pulse or feedback, but it does supply an energy scale and conventional continuous duration. Periodic ticks are not a monotonic irreversible time register.

## 3. Prepare the initial clock orientation as the unique low-energy state

Instead of supplying a clock superposition as an unexplained resource, use a separate positive exchange initialization Hamiltonian. In the sign-standard representation, S_ab=−I+(e_a−e_b)(e_a−e_b)^T on the mean-zero subspace. The six rank-one edge matrices span all real symmetric operators on that 3-space: the six off-diagonal entries determine a unique symmetric zero-row-sum matrix on four vertices. Also the uniform sum of the six swaps equals −2I in this representation. Hence the six swaps span all real symmetric matrices: their uniform sum supplies I, and adding a common coefficient shifts the scalar only. For any real target pointer |τ_0>, choose coefficients such that the restricted operator is −|τ_0><τ_0|, then shift all six coefficients uniformly to make them positive without changing eigenvectors. This is exact linear algebra, verified for the explicit choice of energy eigenbasis by a six-column linear solve.

For the six pairs of the remaining four constituents in lexicographic order, a numerical realization of the positive weights is

    .5023689271, .6690355937, .1, .5714045208, .6690355937, .5023689271.

Take H_prep=H0+kΣ w_ab S_ab with k=.02654091966, chosen so the perturbation norm is at most .08. The full outsider energy remains at least .92 while the clock energies lie within ±.08. Within the clock the unique ground is |τ_0> with gap k to the two orthogonal logical states. Full physical diagonalization yields ground fidelity 1 and gap .02654091966. Thus cooling under this supplied positive initialization Hamiltonian prepares the coherent pointer; switching once to H_run enables repeated stationary ticks. Thermalization dynamics, the single initial switching event, and origin of ε are not derived.

## 4. Two-site readout is blind to the clock's handedness; a three-site oriented detector repairs it

In a real energy basis |τ_2>=|τ_1>*; every pair swap is real symmetric, so its expectation is identical in the two opposite pointer states. Since the entire clock is an exact global SU(3) singlet, every two-site reduced density commutes with SU(3)⊗diagonal action and is determined by its symmetric and antisymmetric populations, equivalently identity and pair SWAP. Consequently ALL two-site reduced densities coincide for τ_1 and τ_2. No two-site detector, even one not invariant under SU(3), can distinguish those directions. Single-site marginals are already completely fixed by protection.

On a triangle of residual constituents use the Hermitian oriented exchange operator

    Q_abc=i(S_ab S_bc−S_bc S_ab).

It is odd under complex conjugation, invariant under collective SU(3), and preserves H0 and the clock sector. The four triangles among the four residual sites span the real antisymmetric matrix algebra of the clock (multiplied by i). An explicit linear combination of these cycle differences has restriction

    Q = |τ_1><τ_1|−|τ_2><τ_2|.

The four numerical coefficients in sorted triangle order are .3484617125, .05978657793, .05978657793, .3484617125. The code expectations are exactly 0,+1,−1. This is a sharp readout-locality distinction: at least three physical sites must participate to detect the two opposite temporal orientations, and a sum of three-site exchange commutators suffices. It is a supplied oriented observable, not an automatically implemented two-local measurement.

## 5. Conserved physical energy supports a stationary relational ternary reference

Use two copies of the clock with matching ε. Their physical Hamiltonian is H_run,A+H_run,B, and the normalized state

    |Ω>=3^(-1/2)Σ_n |n>_A|2−n>_B

is an exact total energy eigenstate of value 4ε=.32 because the two energy ladders are matched. Each individual clock has maximally mixed density and no absolute pointer phase. Yet the joint pointer statistics are

    Pr(τ_A=a,τ_B=b)=δ_ab/3.

The state is unchanged by arbitrary common continuous time translations, not merely the discrete ticks. Thus perfect relative ternary phase is present without any coherent superposition of total energies. A relative shift k is a diagonal energy operation on one clock, exactly commuting with total energy. The three shifted stationary states produce distinct offset distributions Pr(a,b)=δ_(b,a+k)/3.

An energy-conserving joint relative phase observable exists explicitly. Project the three joint pointer-offset effects onto the conserved total energy eigenspace n_A+n_B=2. Their compressed operators are orthogonal rank-one projectors summing to the projector onto that eigenspace (and zero elsewhere). They commute with total energy. This distinguishes all three relative offsets exactly without an absolute phase readout; algebraically it is an invariant measurement. Its actual microscopic measurement circuit and preparation of |Ω> are not derived. The physical twelve-qutrit state follows by tensoring the verified six-qutrit isometries; the nine-dimensional logical pair calculation verifies the stationary and relative detector identities exactly up to numerical tolerance. The previous two-local fixed-product-code obstruction still prevents simply assuming a pairwise logical interaction to prepare this entangled resource with no virtual excursion.

This pass thus supplies an autonomous freely ticking protected ternary clock, a positive energetic initial pointer selector, a sharp two-site orientation blindness theorem and a conserved-energy relational phase resource. It does not establish an irreversible clock, a self-selecting universal exchange schedule, or autonomous conditional control of a separate logical processor. Primary context: finite autonomous clocks and backreaction https://arxiv.org/abs/1607.04591; thermodynamic clock resources https://arxiv.org/abs/1609.06704. All standalone clock.py checks passed (NumPy/SciPy).
