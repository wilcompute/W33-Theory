# Exchange-only interface phase compensation and the neutral exterior clock

Context checked: master bbf464b3bc53a5b4d7d937c48056ba8222fd5bd1 (Life 0.105), the preceding dual.md, interface.md and clock.md. Previously the bare partial swap carried a position-dependent vacuum-relative phase that explicitly broke chiral symmetry at a dimer wall. The exterior construction supplied an antifundamental and the reciprocal swap locked different dispersions but required a sector mixer. Here we construct precise exchange-only remedies for phase compensation and a genuinely SU(3)-invariant relative phase degree of freedom, and isolate the obstruction to confusing it with charge conjugation.

## 1. Signed exchanges cancel the microscopic phase without an added gate

Take two physical rails at each logical position i, all polarized in color 0 in the vacuum. Encode a single logical excitation of either color a≠0 as |i,a>=(|i+,a>−|i−,a>)/sqrt(2). For a neighboring pair i,j define native two-body swaps

    P=S_(i+,j+)+S_(i−,j−),  C=S_(i+,j−)+S_(i−,j+).

On the two encoded excitation positions, P=I+σ_x, C=I−σ_x; on the polarized vacuum both equal 2. Therefore

    H=(P−C)/2
    H|vac>=0, H|code>=σ_x.

Subtracting the parallel and crossed exchanges gives exactly the phase-compensated bond exp(iθσ_x) for arbitrary θ, preserving the code throughout the pulse. Remote logical excitation positions see zero as well. No identity/number phase gate is required; the sign of the supplied exchange couplings is essential to this continuous-time construction. The result extends to arbitrary d and to encoded antifundamentals, replacing each physical swap by the complete sum of cross-constituent swaps of the exterior blocks. The latter acts as (d−2)I+S on the anti-charge pair, so the identity constants cancel in P−C. Exact full four-qutrit tests for d=3 and both transported colors confirm the signed law and the positive-only comparator below. The complete cross-constituent dual/dual identity was checked as an 81-dimensional physical matrix.

## 2. Even strictly positive exchange can compensate at a resonant tick

Let R_i and R_j be the within-position two-rail swaps. Each has eigenvalue +1 on the polarized vacuum and −1 if its position is excited, +1 otherwise. Supply a matching layer and at a bond with angle θ∈[0,2π] choose positive native couplings

    K = θ P + (π−θ/2)(R_i+R_j).

Subtract its vacuum energy. On the logical excitation subspace at this bond the result is θσ_x−2πI, and elsewhere zero. Thus at fixed dimensionless duration one, the microscopic gate relative to the physical vacuum is *exactly* exp(iθσ_x). On the vacuum it is the identity relative to its own phase. Any spatially varying θ across a perfect matching now has the same subtracted phase −2π, so a dimerized interface needs no individually supplied compensating phase gates. A common duration error ε in a layer leaves −2πε as a uniform one-particle phase; it does not split spatial phases. For a three-layer symmetric frame with all durations multiplied by 1+ε, multiplying by exp(i6πε) restores exact chiral symmetry of the centered excitation walk (both half-layers remain identical). This common phase is physically observable relative to vacuum; independently varying bond timing is not covered.

There is also an exact sign obstruction: for a fully polarized vacuum and a sum of positive exchanges H=Σ J_ij S_ij, H−E_vac I=Σ J_ij(S_ij−I) is negative semidefinite. Its compression to any code is likewise negative semidefinite. A nonzero traceless exact continuous Hamiltonian σ_x is indefinite, and so cannot be realized with that sign constraint throughout time. Positive-only compensation above evades this through the resonant 2π phase, not by changing that operator theorem.

Eight interface ring comparisons across 8–64 cells and two angle pairs (0.35,1.05), (0.2,1.35), use the actual positive rail Hamiltonians in the physical one-excitation subspace, including all phase terms. The encoded evolution has negligible leakage and obeys ΓVΓ=V† to floating precision. The two centered zero-phase levels are exact to numerical tolerance in these balanced two-domain rings; this is a specially matched finite ring, not a general exact-zero assertion for arbitrary overlapping interfaces. Previous interface infinite-wall recurrence and its topological localization proof apply unchanged. Full physical 81-dimensional tests reach residual 3.6e−16. At common 3% timing error raw symmetry residual is order one because of the vacuum-relative shift, while after the known common phase shift it is below 5e−15. No externally applied phase gate is needed in either signed or resonant positive implementation, but prepared antisymmetric rail states, couplings and exchange schedule are supplied, not dynamically selected.

## 3. Exterior-neutral octet carries a genuine internal phase that is not color charge

The prior exterior anti-charge embeds a qutrit conjugate in two fundamental constituents. Combine with one further fundamental. Three physical qutrits decompose exactly as

    3⊗3⊗3 = 10 ⊕ (8⊗C²) ⊕ 1.

Equivalently, the dimension-16 mixed Young-symmetry sector is two copies of the SU(3) adjoint. Pair exterior projectors P^-_ij=(I−S_ij)/2 include the unique totally antisymmetric singlet P_1. Their octet parts A_ij=P^-_ij−P_1 are each rank eight. For distinct ij and kl, direct S3 group algebra gives

    A_ij A_kl A_ij = A_ij/4.

The three exterior choices are nonorthogonal, not three distinct superselected species. They are the three rank-one directions of a two-dimensional standard S3 multiplicity representation, tensored by the octet. On the 27-dimensional full Hilbert space use C=(S_12+S_23+S_13)/3 and

    X=(S_23−S_13)/sqrt(3), Z=S_12−C, Y=iXZ.

The central class sum acts +1 on the fully symmetric decuplet, −1 on the singlet and 0 on both octets. Consequently X,Y,Z are exactly Pauli operators on the octet multiplicity, zero on singlet/decuplet, and satisfy X²=Y²=Z²=P_8, XY=iZ and cyclic identities. This is an actual native SU(3) commutant rather than a relabeled color state. The rank counts 10+16+1, Pauli identities, three pair overlaps, and commutation with all eight collective su(3) generators are checked explicitly.

Start in the fully SU(3)-invariant density A_12/8, with multiplicity Z=−1 and no off-diagonal phase. The supplied exchange pulse exp(−iπX/4) yields Y=+1 exactly; both input and output still commute with every collective su(3) generator. Hence a relational phase can be prepared and observed without choosing a color reference or carrying a coherent color-charge battery. The sign and duration of the pulse remain supplied. Positive-only exchanges also realize this *exactly on the full physical space* at dimensionless unit duration: add (2π/3)(S_12+S_23+S_13) to θX, with θ=π/4. The added term commutes and exponentiates to the identity in all three sectors. All three physical coefficients are positive: 2.0943951, 2.5478449, 1.6409453. Full-matrix residual 5.6e−16. This supplies an intrinsic color-neutral multiplicity phase, a candidate internal sector for prior reciprocal mixing, not a derivation of a common physical time parameter or of interacting chiral gauge dynamics.

## 4. Charge conjugation itself cannot be a neutral reciprocal swap

For an actual fundamental and antifundamental on direct-sum sectors, the SU(3) center acts as C=diag(ζ I_3,ζ^−1 I_3) with ζ³=1. An invariant mixer must commute with C; the distinct center phases force its off-diagonal blocks to vanish. The naïve full reciprocal swap has commutator operator norm |ζ−ζ^−1|=sqrt(3), verified exactly to numerical precision. Adding an invariant auxiliary state and an invariant joint unitary and demanding exact auxiliary return independent of input leaves the effective operation invariant, so cannot implement that bare charge swap. This does not forbid charge-compensating auxiliaries, changing total charge assignments, or conditional mixing. It cleanly distinguishes the neutral octet multiplicity clock, where both copies carry the same SU(3) action, from forbidden naked fundamental-to-conjugate mixing.

The three remedies therefore address distinct gaps: doubled antisymmetric rails cancel the problematic scalar phase using native pair exchanges; a neutral exterior multiplicity supplies two internal phase sectors with native reciprocal rotation; and actual opposite color charge requires conservation-compatible compensation. An autonomous combined propagation/mixing network with genuinely dynamic gauge-link variables, unselected clock orientation and local interacting relativistic matter remains open. Neither the compensated domain wall nor the neutral phase implies a unique fundamental physical light cone or physical TOE.

Primary context: exchange-only encoded universality, DiVincenzo et al. https://doi.org/10.1038/35042541; Bacon et al. https://arxiv.org/abs/quant-ph/0112013; chiral quantum walk frames Asbóth and Obuse https://arxiv.org/abs/1303.1199. Replay clock.py with NumPy/SciPy; standalone assertions passed.
