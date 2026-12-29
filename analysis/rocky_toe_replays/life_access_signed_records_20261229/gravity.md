# Completing the signed source test with a constrained spin-two comparator

Baseline master f1a91396ba33620e9a700d7e918ac35e6bdcc8e2 (empty Pass 13122 reservation after Life v0.6, 042c780a). Independent extension of [record dynamics](https://github.com/wilcompute/W33-Theory/tree/042c780a2488a29bc31896556ebc0e0ce45a437b/analysis/rocky_toe_replays/record_exchange_dynamics), [record frame gravity](https://github.com/wilcompute/W33-Theory/tree/042c780a2488a29bc31896556ebc0e0ce45a437b/analysis/rocky_toe_replays/record_frame_gravity_20261228), and the source-rank failure with the live harmonic clock. No repository edit assumed. Run the accompanying Node.js replay. Numerical values are dimensionless simulated controls, not experimental data.

## Why visibility alone cannot be gravity

For fixed Hilbert space and linear Hermitian source coupling H(f)=H0−Σf_a A_a, the ground energy is concave in real f (variational principle). Wherever the gap permits second derivatives, the negative Hessian is the PSD matrix 2 Re Σ_n A_{a,0n}A_{b,n0}/Δ_n. This statement is not limited to weakly coupled, Gaussian or scalar media. It also holds as a convexity inequality at level crossings.

Let a static Fourier source with wave vector along z be any real conserved symmetric tensor T with T^{zν}=0. Its six independent components are ρ=T^{00}, j_x=T^{0x}, j_y=T^{0y}, and S_{xx},S_{yy},S_{xy}. Define s=tr S and S_TT=S−s I_2/2. The Einstein spin-two exchange numerator in signature (−,+,+,+) is

    N=T_{μν}T^{μν}−(T^μ_μ)^2/2
     =ρ²/2+ρ s−2(j_x²+j_y²)+||S_TT||².

It has inertia (3 positive, 3 negative), not PSD. For the normalization in which mass attraction is negative interaction energy, the signs of the two current channels are positive energy. The scalar density/pressure cross block is itself indefinite. This rules out identifying *the entire* GR exchange kernel with any passive visibility-only linear-source susceptibility in the proposed class. Conserved sources here are test perturbations, not necessarily positive energy stress tensors separately; measurements of response to small modulations can also use signed test directions. This is a scoped functional test, not a universal prohibition on quantum-matter gravity.

## Local canonical repair: no fitted negative kernel

As an independent control, start from the established local quadratic Pauli–Fierz/linearized ADM theory in canonical units. Supply a spatial metric perturbation h_ij, momentum p_ij and canonical term p:dot h. The following local Hamiltonian density, with g an overall source coupling and unit wave speed, fixes all relative coefficients:

    H=p:p−(tr p)^2/2
      + [∂_k h_ij ∂_k h_ij−∂_k tr h ∂_k tr h
         −2∂_i h_ij ∂_l h_lj+2∂_i h_ij ∂_j tr h]/4
      −g h_ij S_ij.

Lapse and shift are Lagrange multipliers imposing

    R_lin=∂_i∂_j h_ij−Δ tr h=2gρ,
    ∂_i p_ij=−g T^{0j}.

The sign of the momentum constraint above corresponds to contravariant source T^{0j} and the chosen canonical term. In our real Fourier replay longitudinal momentum uses minus-sine quadrature for a cosine source, so its amplitude has plus sign. These constraints are first class at linear order for a prescribed conserved source (the source-dependent terms are scalars). The divergence of the potential derivative vanishes; the Poisson bracket of the metric constraint with the momentum constraint vanishes since its gradient k²I−kk^T annihilates k. With source conservation dotρ+∂_i T^{0i}=0, dot T^{0j}+∂_i S_ij=0, the constraints propagate: dot R_lin=2∂_i∂_j p_ij, and ∂_i dot p_ij=g ∂_i S_ij. The replay checks all three symbol identities separately.

At k>0 gauge-fix h_{zj}=0 by spatial diffeomorphisms and tr p_transverse=0 by time gauge. Four coordinate gauge conditions match the four independent linear constraints. Write h_transverse=Q+(gρ/k²)I_2 with Q transverse traceless, and p_zx,z y=g j_x,j_y /k in the aforementioned shifted quadrature; p_zz=0 for static source. The unconstrained symplectic term is P:dot Q on two orthonormal TT components. The exact reduced Hamiltonian is

    H_red=P²+k² Q²/4−g Q:S_TT+C,
    C=−g²/k² [ρ²/2+ρ s−2j²].

The negative scalar contact comes from the trace piece of the potential (fixed by the Hamiltonian constraint); the current contact comes from the positive momentum square (fixed by the momentum constraint). Neither is an independently chosen kernel. The propagating TT Hamiltonian is positive after displacement, with two oscillators of frequency k and a finite ground energy. Completing the square gives

    E0(source)−E0(0)=−g²/k² [ρ²/2+ρ s−2j²+||S_TT||²].

This reproduces all six source signatures, including mixed density/pressure, with one scalar normalization g. For two sources the difference E(A+B)−E(A)−E(B)+E(0) is twice their bilinear kernel (with overall attraction sign). No propagating negative-energy or third scalar degree of freedom is required. The indefinite source-dependent contact does not imply a negative-norm medium; when sources are fixed it is a c-number. If sources become dynamical, the combined stability requires a separate matter analysis.

## Extension to moving *conserved* test sources

For frequency ω and nonzero k in z direction set u=ω/k, a=1−u². The six transverse source components above remain independent; conservation T^{zν}=u T^{0ν} sets T^{0z}=uρ, T^{za}=uj_a and T^{zz}=u²ρ. The canonical momentum constraint now gives p_zz=g uρ/k in shifted quadrature. Since tr p_transverse=0, the kinetic square produces the additional term +g²u²ρ²/(2k²). Constrained components carry no canonical time term in this gauge; Q,P still do. The source Hamiltonian contact is therefore

    C(ω)=−g²/k² [aρ²/2+ρs−2j²].

Solving the driven TT oscillator gives the response denominator k²−(ω+i0)^2. In the convention where the static response equals the negative interaction energy, its contribution is −g²||S_TT||²/[k²−(ω+i0)^2]. This is a frequency-space response coefficient (not a ground energy at finite frequency). Direct contraction of the conserved full source gives

    T:T−(tr_η T)^2/2=a²ρ²/2+aρs−2a j²+||S_TT||².

Hence constrained contact plus TT response is precisely the conserved covariant Pauli–Fierz exchange amplitude both at spacelike and timelike frequencies away from the pole, with the retarded TT pole continued in the distributional sense. Only two propagating polarizations, both with positive spectral weight. The scalar/current pieces are instantaneous in the fixed gauge; causal observables additionally require conserved source contraction and gauge invariance, not instantaneous signals in isolated source variables.

## Ramsey readout: record magnitude plus signed phase

With a static source suddenly switched on from the free TT vacuum and a reference branch unperturbed, define β²=g²||S_TT||²/k³, for the two independent oscillator shifts combined. Exact Ramsey amplitude:

    F(t)=exp[−iCt + i k β²t − β²(1−exp(−ikt))].
    |F(t)|=exp[−β²(1−cos kt)].

The entire constrained contribution C is absent from the visibility at every time. In particular a pure density, transverse pressure trace, or transverse current can change the energy while |F|=1 forever. At oscillator period 2π/k all TT excitations close their loop, |F|=1 exactly and the phase is −(E0(source)−E0(0))t. Unwrap the phase by varying source strength continuously from zero, or measure phase slope. Unlike entropy, complex phase can see the repulsive current and mixed scalar channels. This phase formula is a concrete experimental falsifier of the claim that visibility alone reconstructs the full interaction energy in a general constrained theory. It does not contradict the Life excess-energy theorem: source-only c-number C cancels out of Q=⟨H1⟩−E_ground(H1), while it need not cancel from the A+B−A−B binding combination once sources enter non-affinely after constraints.

The replay checks 2,048 attempted random nonzero momenta/frequencies and six-component source configurations (reject a narrow neighborhood of the pole), with independent covariant contraction vs constrained Hamiltonian matching, and three gauge-symbol identities. It also evolves a truncated 22-state harmonic oscillator branch with RK4 (4096 steps), including both signs of constant C, for nine source/time cases. Errors versus closed echo below 1.2e−13, norm drift below 1e−14. No claim of exact RK4 unitarity: the analytic infinite-oscillator dynamics is unitary.

## An elementary reciprocal phase test and what remains

Promote two independent, static, conserved test source amplitudes to coherent binary registers. In each joint eigen-sector impose the same constraints with the appropriate total source. For source A pure density 1 and B pure transverse stress trace 1 at k=2, g=.1, the cross energy ΔE=−.0025. At t=π (one period), the common TT oscillator is exactly reset and all four source amplitudes have unit visibility, but the source-source conditional phase is .00785398163397448. Acting on |+>⊗|+> produces concurrence .003926980723806. Pure source phases can be removed locally; the cross phase acts back on conjugate source observables reciprocally. One may use longer commensurate dwells to amplify this phase. This benchmark does not derive dynamic stress operators, mobile charges, or a circuit implementing the underlying Gauss constraints. Gauge-fixed physical Hilbert spaces are identified here only for commuting stationary source labels; a microscopic model must supply the constraint-preserving dressing and canonical source updates.

The canonical repair is an actual local constrained-field benchmark, not a derivation of canonical GR from unrelated records, time counts, or W33. It requires the Fierz–Pauli local action and its linearized constraint structure. It neither selects g (Newton normalization) nor closes full nonlinear gravity. It sharpens the target for the information system: derive these constraint terms and their coherent phases from a reversible microscopic exchange, including all six conserved sources. Ordinary positive ground-state record susceptibility alone cannot pass the test.

Primary literature for the supplied canonical starting point and physical TT modes: [Henneaux and Troessaert, Asymptotic structure of Pauli–Fierz theory](https://doi.org/10.1088/1361-6382/abbe6e); [Henneaux et al., Prepotentials for linearized supergravity](https://doi.org/10.1088/1361-6382/aafd40); [Krasnov, A gauge-theoretic approach to gravity](https://doi.org/10.1098/rspa.2011.0638). The canonical gravitational formula is established physics; the project-specific contribution is its fusion with the record/phase discriminator and exact constrained cross-source tests.

## Compact-support obstacle for source motion

One can test a simple discrete version of this scalar constraint without quantizing the full canonical theory. On an infinite three-dimensional lattice write D_i=z_i−1 for commuting shifts on finitely supported fields (Laurent polynomials). The real linear scalar constraint is R=ΣD_i D_j B_ij with B=h−I tr h; trace reversal on symmetric tensors is invertible in d=3, B↦B−I tr B/2. Thus its image is exactly the ideal m² generated by all D_iD_j in the real Laurent polynomial ring, since all B_ij coefficients are free and the factor of two on off-diagonal entries is invertible.

The ideal m² is precisely the kernel of the quotient that retains the constant plus first derivatives around (1,1,1). Indeed each Laurent monomial z^r equals 1+Σ r_i D_i modulo m² (also for negative powers). For finitely supported source changes this means zero total charge and zero first moment. If the normalization is R=2gρ, this condition applies to Δρ equally for g nonzero. A single discrete hop, Δρ=z_i−1, has zero charge but nonzero dipole and cannot be obtained by changing h with finite support. Translating a dipole or a counterflow involves D_iD_j and is allowed: choose B_ii for i=j, or set both B_ij and B_ji equal to half the desired coefficient for i≠j, then invert trace reversal. The replay checks exact integer moments of all nine generators and three hops.

An exact matter update changing stationary scalar labels by one of these local generators can be accompanied by the corresponding canonical translation of h, generated by p. This leaves p unchanged, hence also the momentum constraint when current labels are unchanged. A single isolated mass hop cannot use such a finite-support constraint-preserving gate. This is a useful sharp acceptance test for the proposed native local exchanges. It is not a statement that matter is immobile in GR; gravitational dressing tails, dynamical constraints, boundary momenta, and noncompact field changes matter. On finite toroidal lattices the coordinate moments are not honest periodic observables, so the proof concerns infinite or unwrapped finite-support patches. See [Donnelly and Giddings on gravitational dressing and locality](https://doi.org/10.1103/PhysRevD.94.104038), and [Pretko on rank-two charge and dipole conservation](https://doi.org/10.1103/PhysRevB.98.115134). The result follows algebraically for this supplied discrete constraint; it does not establish a full discrete Dirac algebra.

