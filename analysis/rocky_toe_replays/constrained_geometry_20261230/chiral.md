# Uniform finite-strength mirror obstruction and exact pole/zero tradeoff

**Intake.** This advances the ten-mode, five-charge sextic atom in Rocky frame_selection_20261229 and our prior reciprocal_frames_20261229/chiral result at 37ecda5. Parallel Pass 13145 constructs self-made direction maps and a simple Wilson wall (Kaplan-type result); Pass 13146 checks random quartic terms for eight-Majorana symmetric gapping (established toy) and Standard Model anomaly arithmetic. Neither establishes mirror removal across the whole momentum torus. The question here is whether the seven hidden doubler modes found in the infinite-strength orbital clipping are merely an artifact of a finite-volume, infinitely strong limit. We obtain quantitative spectral concentration at finite large interaction, with constants uniform in tangential volume **and** slab thickness. This is not a no-go against every finite-strength interacting chiral theory.

Primary literature: Kaplan's domain-wall approach https://arxiv.org/abs/hep-lat/9206013; Gurarie on Green zeros and bulk-boundary correspondence https://arxiv.org/abs/1011.2273; Golterman and Shamir on gauging propagator zeros https://doi.org/10.1103/PhysRevLett.132.081903. Green-function zeros alone do not establish successful mirror elimination or unitarity. Here we use signed addition/removal spectral measures directly, not an assumed self-energy or a topology inferred only from a Green zero.

## 1. Exact spectral transfer identity: a large mirror-orbital gap forces a hidden pole

Recall Wilson slab length L, tangential momentum p, M(p)=sum_j(1−cos p_j), and plus null mode f_n∝M^n after deletion of minus n=L−1. For spin eigenvalue ε=±|sin p|, normalized plus creation d† and corresponding last-minus Fourier creation b† satisfy [H,d†]=ε d†+g b†, g=M f_{L−1}; this is exact when the interactions contain only even last-minus operators. It holds at arbitrary strength for the actual Fock Hamiltonian, with classical links fixed to identity. At all eight TRIM ε=0. At p=0 g=0, the desired d† is conserved. At the other seven nodes g>0; g approaches sqrt(M²−1) as L grows with M=2,4,6. The exact bare signed Lehmann measure ν_d is normalized (CAR), as is ν_b. In every energy transition from a ground state, matrix elements obey the commutator, including for removal events with signed negative energy. Thus as measures, for g≠0,

    ν_b(dω) = (ω−ε)² ν_d(dω)/g².

This strengthens a second-moment identity into an exact entire-spectrum transfer relation. In particular at a hidden TRIM ε=0, ν_b({0})=0 and

    Z_d ≡ ν_d({0}) = 1 − g² ∫_{ω ≠ 0} ν_b(dω)/ω².

If an interaction creates a **hard** gap Δ_b>|g| for the original minus probe, this forces an exact residual plus zero pole with weight at least 1−g²/Δ_b². Thus making that orbital genuinely very massive cannot by itself decouple the hidden opposite-wall branch. A successfully gapped d mode must be accompanied by sufficiently weighted low-energy b transitions, not necessarily a b pole; if Z_d=0, its inverse second moment must equal 1/g². This implication is finite-strength, no strong-coupling expansion or PH assumption. It says nothing when b has tiny but nonzero low-frequency weight (which can dominate the inverse moment). The exact p=0 target pole is exempt because g=0.

## 2. Actual local strong-coupling excitation density, uniformly in volume

H=R sum_x A_x+H_bulk+V, where A_x is the exact ten-mode sextic atom shifted to its unique E=−2sqrt2 ground, ground projector P_x, excited projector Q_x=I−P_x. Its gap δ=2sqrt2−2 is exact (previous packet). H_bulk is the free clipped slab on all other modes. V contains all quadratic terms with at least one last-minus endpoint; no additional interaction on plus. For positive R all individual A_x≥δ Q_x. Use an even periodic cubic tangential lattice with N sites (extent≥4 avoids repeated bond labels; repeating terms for smaller extents also gives the norm estimates). Translation averaging a ground density matrix is harmless and gives p_exc=<Q_x> independent of x.

Variational trial: product of atomic singlets and a clipped bulk ground state. Every term in V has zero projected expectation due to odd atomic operators on at least one site (each atom is even). Therefore ground energy ≤E_bulk, and since H_bulk≥E_bulk,

    R δ N p_exc ≤ −<V>.

A local even term v involving one or two atoms has P_S v P_S=0 for the joint ground projector P_S. If s=<1−P_S>, positivity of density and Cauchy-Schwarz bound

    |<v>| ≤ ||v||[2 sqrt(s(1−s)) + s] ≤ ||v||(2 sqrt(s)+s).

For a single atomic endpoint s=p_exc, and for two distinct atoms s≤2p_exc. Bound the sum of norms per tangential site of the one-end and two-end terms by B1=60 and B2=15. Specifically the plus-minus M term has onsite coefficient 3 and six neighbor coefficients −1/2, ten independent spin-flavor channels, giving 30+30; the last-minus tangential sin term has three positive directions, hopping matrices of singular values 1/2 in ten channels, so 3×5=15. A Hermitian hopping block with singular values s_i has norm sum_i s_i in Fock space (diagonalize two-site one-body block). The last-minus column has no farther normal-layer bond. Consequently

    (Rδ−B1−2B2) p_exc ≤ 2(B1+sqrt(2)B2) sqrt(p_exc),
    sqrt(p_exc) ≤ A(R) ≡ min[1, 2(60+15 sqrt2)/(Rδ−90)]

when Rδ>90; otherwise use 1. Unlike a bound using ||V_total||, this is independent of N and L: compare to E_bulk, not zero, to avoid an extensive thickness cost. It is rigorous for the actual local model, including correlations and arbitrary degenerate ground density after translation average.

## 3. Local dressed operator and low-frequency spectral concentration across the whole torus

Let A=A_x, P=P_x, Q=Q_x, S=A^+ (inverse on excited subspace), and b_x† any normalized spin-flavor creation in that atom. Introduce odd X_x† and r_x†,

    X_x†=S b_x† P − P b_x† S,
    r_x†=Q b_x† Q.

Then [A,X_x†]=b_x†−r_x† exactly, and ||X_x†||≤1/δ because its two blocks map disjoint orthogonal subspaces. The CAR give operator inequality {r_x,r_x†}≤Q_x (insert P+Q in the CAR; the omitted terms are positive). Define ||O||_ρ²=<O†O+OO†> in ground density ρ; distinct-site odd operators anticommute. Translation Fourier sums are normalized by 1/sqrt N. Therefore ||r(p)†||_ρ≤sqrt(p_exc), ||X(p)†||_ρ≤sqrt2/δ.

The remaining boundary commutator Y_x=[V,X_x†] is odd and supported on x and nearest neighbors (atomic and plus). Terms disjoint from x atom commute, and sum of norms of touching terms is bounded by B1+2B2=90. Hence ||Y_x||≤180/δ. Its support overlaps at most 25 such translated supports (distance≤2 cubic graph: 1+6+18). For any p, use the zero anticommutators on disjoint supports and 2||Y_x||||Y_y|| bounds on the rest:

    ||Y(p)||_ρ ≤ 180 sqrt(50)/δ.

Neither H_bulk nor other atoms contribute to [H,X(p)†]. The corrected creation

    D† = d† − (g/R) X(p)†

satisfies the exact identity

    [H,D†]−εD† = g r(p)† − (g/R)(Y(p)−ε X(p)†).

Thus its residual satisfies

    ||[H,D†]−εD†||_ρ ≤ C(p,R)
      = |g|[ A(R) + (180 sqrt50 + sqrt2 |ε|)/(Rδ) ].

For the (not necessarily CAR-normalized) dressed signed spectral measure ν_D, its second moment about ε equals the square of this residual norm, and hence is bounded by C². Since d† belongs entirely to plus and X† is odd and belongs to minus, cross anticommutators vanish: total ν_D mass≥1. This also yields a bound for the **actual bare plus mode** d, not only the dressed composite: project both creation/removal transition vectors to |ω−ε|≥η, use triangle and ||D†−d†||_ρ≤sqrt2 |g|/(Rδ),

    ν_d(|ω−ε|≥η) ≤ min(1, [C(p,R)/η + sqrt2 |g|/(Rδ)]²).

For any fixed window η this is O(R^(−2)), uniformly in N,L and the entire torus because |g|≤6 and |ε|≤sqrt3. At p=0 the original exact pole is unchanged. At **all seven hidden TRIM**, it proves a quantitative upper bound on the local spectral gap of the corrected mirror mode at finite large R, ≤C(p,R), independent of tangential volume (with the zero-gap alternative counted as weight at zero). The original plus orbitals have the earlier exact variance g², even as their measure tends weakly to δ_ε, since rare high-energy spectral weight can carry the second moment. For L=32, R=10^6, η=0.1 the conservative tail bounds are about 0.000901,0.004503,0.01051 for M=2,4,6 respectively. No thermodynamic limit must precede strong coupling for this bound. At any fixed R the theorem does **not** imply an exactly massless mode, as its spectral gap may be nonzero and small. It excludes a uniform O(1) mirror gap along R→∞ in this clipping design, and identifies why a truly heavy minus-only freeze cannot be the desired repair.

## 4. Executed independent controls

The standalone script reconstructs the ten-mode CAR and exact sextic atom from the supplied five charges, diagonalizes all charge/parity blocks, verifies the ten Liouvillian identities and positive compression decomposition, and computes ||X_x|| directly. Maximum identity residual 1.61e−15. It checks the full Wilson slab commutator at all TRIM plus 50 extra random momenta for L=2,4,8,32, 464 wave/spin cases, residual at most 1.14e−15. The compact frozen output gives all 32 TRIM coefficients and conservative bounds.

For a genuinely finite-strength *interacting* local control (not the full spatial slab), couple both free spin channels of one charge −1 spectator to the actual ten-mode sextic atom. This is a 4096-dimensional 12-mode Fock problem solved by every charge/parity block with actual CAR, not a quadratic self-energy surrogate. For g=√3,√15,√35 and eight finite R values (24 cases), independently form signed Lehmann measures, verify all sum rules and dressed residual moment, and compare measured atomic leakage and bare spectral tails with the analytic local version of the bounds. In this comparator the two hopping channels give B1=2g, B2=0, single support, and the code uses the directly computed X norm. At g=√35, R=300: p_exc=5.4921e−5; bare variance 35; dressed variance 0.0057639; bare tail outside 0.1 =5.49094e−5; smallest numerically visible |ω|=8.4061e−6. At R=3000, bare tail 5.48812e−7 and dressed variance 5.76251e−5; the conservative local tail bound is 0.55065, while the smallest visible energy is approximately 8.4e−9 (near precision limits). The binwise spectral-transfer sum-rule checks passed across all 24 cases. This explicitly illustrates a gap collapsing and spectral weight returning, even as the original atomic excitation energy grows. These finite numbers are numerical; the general volume-uniform inequalities are analytic.

Replay OPENBLAS_NUM_THREADS=1 python chiral.py (NumPy/SciPy). No full repository suite, physical hardware, finite-density gauge dynamics or complete spatial many-body diagonalization. The finite-strength bound and transfer relation apply when the entire interaction remains confined to last-minus and the hopping is fixed background-free Wilson. New interactions overlapping plus or multiple layers can evade this theorem; a candidate repair must show the actual full spectral weight and inverse moments everywhere on the Brillouin torus, not merely suppress the old mirror b pole. The next concrete route is an overlap-spanning distributed interaction that does not act like deleting one orbital rank, together with low-energy multi-body gauge response, and an independent check of positivity of the resulting spectral measures.
