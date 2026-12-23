# Electromagnetic self-duality obstructs exact local Wilson matching; controlled approximate escape and Ward-screening discriminator

Continuation of [prior finite-range reciprocal Maxwell–Wilson packet](https://github.com/wilcompute/W33-Theory/tree/master/analysis/rocky_toe_replays). Read current master daf701e121430647c74fe49c3719522864a9acd1. Prior construction used ordinary gradient p_i=2sin(k_i/2), w_i=1−cos k_i, G_i=1−w_i/2+Σw/6, Q=det G∈[16/27,1], R=1−Σp²/24∈[1/2,1]. Its canonical electric and magnetic matrices were U=adj G and V=R² Q adj G. Both photon polarizations and a four-component Wilson spinor RQ H_W had identical squared energy R²Q²F. Swapping U,V preserved dispersion but changed static response. We now test whether electric–magnetic self-duality actually selects their kernels. Literature primary sources: [Anosova et al., Phase structure of self-dual lattice gauge theories in 4d](https://doi.org/10.1007/JHEP06(2022)149), [Self-dual U(1) lattice field theory with a θ-term](https://arxiv.org/abs/2201.09468), and [Gauss's Law, Duality, and the Hamiltonian Formulation of U(1) Lattice Gauge Theory](https://arxiv.org/abs/1806.08797). Genuine compact duality requires proper electric/magnetic sectors, not just equality of quadratic kernels.

## 1. Exact no-go for *any* conventional Wilson r>0

Suppose a real ordinary cubical Maxwell Hamiltonian is self-dual in its normalized quadratic fields, meaning its positive Hermitian electric and magnetic symbols coincide U(k)=V(k) (constant common unit rescalings allowed). Impose cubic rotation covariance, finite-range Laurent-polynomial kernels, and two degenerate physical transverse frequencies. On a symmetry axis k=(t,0,0) the little group C4 acts as planar rotation by π/2 on the transverse plane in the usual staggered basis. On a body diagonal k=(t,t,t) the little group C3 acts by 2π/3. In either case the transverse restriction U_t commutes with that rotation, so U_t=aI+i bJ, where J is the real quarter-turn and a>|b| for positivity. Curl on the same plane is i|p|J up to convention; it commutes with U_t. The physical squared frequencies are |p|²(a±b)², so their assumed degeneracy forces b=0. (An extra parity-even real symmetric assumption would already give b=0.) Consequently frequency divided by |p| must be the scalar Laurent-polynomial transverse symbol a(t). The usual staggered phase differences between perpendicular electric link components cancel on both test lines. Even allowing rational rather than Laurent-polynomial kernels would still imply the quotient squared is a square in C(z), z=e^{it}.

Take conventional Wilson H_r=Σ α_i sin k_i + β r Σw_i, r>0. Its squared energy is F_r=Σ sin²+r²(Σw)². Allow arbitrary nonzero finite-range scalar mass/hopping multiplier L(k) of the entire spinor; it cannot change a square/non-square obstruction. On the axis and body diagonal respectively,

    F_r/|p|² = 1+(r²−1)(1−cos t)/2,
    F_r/|p|² = 1+(3r²−1)(1−cos t)/2.

For any a>−1/2, 1+a(1−cos t)=(−a z²+2(1+a)z−a)/(2z). If a≠0 its numerator has two distinct nonzero simple roots (discriminant 4(1+2a)>0), so no rational square. Multiplication by L(t)^2 cannot remove their odd valuations. Therefore an exact shared self-dual finite-range dispersion requires r=1 on the axis and r=1/√3 on the body diagonal. Contradiction. Assumption: L does not vanish identically on either line, necessary for retaining the ordinary nonzero spectrum there. This is a stronger obstruction than the specific previous choice r=1/√3. It does not rule out non-Wilson spinor polynomials, noncubic kernels, matching only in the infrared, extra degrees of freedom or exponentially local non-polynomial canonical dynamics. It also does not prove compact confinement or physical Lorentz breaking.

## 2. Finite-range self-dual gauge comparator with certified light-cone speed and exponentially accurate matter matching

A useful controlled escape is U=V=R adj G, now truly equal normalized free quadratic kernels. On p⊥, C=i|p|J and the 2×2 identity A J^T A J=det(A) I for real symmetric A gives

    ω²=R² p^T adj(adj G) p = R² Q F,

where F=F_{1/√3}. This model has no inverse kinetic operator, range ≤3 for both kernels, two transverse modes, and positive spectrum only vanishing at k=0. It is precisely compatible with exponentially local H_*=R√Q H_W; exact finite-range matter matching is excluded in the conventional Wilson scalar class by section 1. Finite-range positive polynomial approximation is straightforward. With u=1−Q≤11/27 let

    P_n(Q)=1−Σ_{j=1}^n c_j u^j, c_1=1/2, c_{j+1}=c_j(j−1/2)/(j+1),
    H_n=R P_n(Q) H_W.

P_n≥√Q≥sqrt(16/27), so no additional free zeros or doublers and slope 1 in the infrared, because Q(0)=R(0)=P_n(1)=1. Its range ≤3n+2. Since c_j≤1/2, the tail is bounded by δ_n=(27/32)(11/27)^(n+1). Uniform energy mismatch ≤√12 δ_n. Derivative of tail in u is ≤ δ'_n = (1/2)[(n+1)(11/27)^n/(1−11/27)+(11/27)^(n+1)/(1−11/27)^2]. The earlier bound Q≥16/27, G_i≥1/3 gives |∇Q|≤3√3, and |∇(R√F)|≤√3+1/2. Hence uniform group-velocity error ≤(√3+1/2)δ_n+18δ'_n. No extra light degrees are needed. On 2,924 nonzero momentum triples per n, respective maximal sampled energy errors for n=2,4,8,16,32 were .0055313, .00042899, .000004987, 1.4860e−9, and 8.88e−16. Analytic uniform bound for n=32 is 3.9515e−13; corresponding group-velocity excess bound is 1.7004e−10.

The self-dual photon itself has an **exact global free group-speed bound 1**. Adapt the prior exact Bernstein method. Let x_i=w_i/2∈[0,1], s=Σx, M=(27Q)(3F) an integer polynomial, K=6−s. Then ω=K√M/54. Multiplying the desired |∇_k ω|²≤1 by 4·54² M gives the integer polynomial

    P(x)=4·54² M−Σ_i x_i(1−x_i)(2 M ∂_i K+K ∂_i M)².

Certificate uses degree (12,12,12) Bernstein transform, 37 recursive nodes, 18 nonnegative Bernstein boxes, and the residual origin box [0,1/64]^3. Positive pure quadratics at the origin have equal coefficient; every negative monomial of degree d≥3 is bounded by |a|64^{−(d−2)}Σx² there. Exact BigInt comparison shows these consume ≤0.084214 of the positive quadratic coefficient. Thus P≥0 throughout the cube. This is a free group-velocity result, not strict microscopic commutator causality. The approximate spinor group bound converges to the same value with the proved tail.

## 3. Compact self-duality is not obtained by simply setting U=V

In a standard electric compact rotor formulation, angular momentum Π_l has discrete unbounded integer spectrum, while a periodic magnetic observable sin B_l is bounded with continuous spectral values. No unitary can exchange those two operators because the spectrum and boundedness are invariant under conjugation. In a full Villain lift one can include integer magnetic flux and dual electric/magnetic source operators; there are established exact Euclidean dualizations of such extended models. Ordinary electrically charged Wilson matter alone does not include its magnetic dual, so a unitary self-duality of the interacting theory cannot be inferred from a coincidence of two Gaussian spatial kernels. The proper compact charge matching problem under electric–magnetic duality and possible θ-dependent response remains an additional model choice. In conventional charge normalization, equal minimally quantized electric and magnetic charges (Dirac quantization q_e q_m=2π) would conditionally imply q_e²=2π, not the observed electromagnetic coupling. The internal geometry, charge normalization and presence of appropriate dynamical magnetic sectors would all need derivation. No numerical fine-structure prediction follows from the free U=V choice.

## 4. Independent interacting response discriminator: exact density spectral sum rule and static polarization

Even without an exact dynamical self-duality mechanism, can interacting matter respond so as to remove the previous U↔V freedom? Consider the prior strictly finite-range common dispersion matter H'=RQ H_W in a periodic spatial L³ lattice, with antiperiodic matter momenta (avoid the isolated zero), negative bands filled (two states per momentum). This gives finite zero-temperature free fermion determinant and conserved local gauge-path charge. Let d(k)=(sin k_1,sin k_2,sin k_3,Σw/√3), n=d/|d|. The occupied/unoccupied projectors (I∓n·Γ)/2 give exact interband density transition weight

    W(k,q) = Tr[P_−(k)P_+(k+q)] = 1−n(k)·n(k+q) ≥0.
    Δ(k,q) = E(k)+E(k+q).
    χ(q,iω) = (2/L³) Σ W Δ/(Δ²+ω²).

Thus χ(q,0) is the positive susceptibility obtained by second-order Rayleigh perturbation by a real static scalar probe (minus the quadratic ground energy shift). This expression includes both orientations of the particle-hole transition via the symmetric momentum sum. The coefficient of 1/ω² obeys the exact energy-weighted f-sum identity

    f(q)=(2/L³)Σ WΔ
        = L^(−3) ⟨ [ρ_−q,[H,ρ_q]] ⟩
        = L^(−3) Σ Tr[P_−(k)(H(k+q)+H(k−q)−2H(k))].

The path-gauged generator is finite range and reciprocal: differentiating oriented Wilson paths by each link angle and summing the lattice divergence telescopes to the endpoint phases e^{iqx}−e^{iqy}. This constructs the exact longitudinal continuity Ward relation [H,ρ_q] for that finite-range coupling. The f-sum identity has no reference to gauge electric/magnetic coefficients U,V, so it cannot by itself select them. Moreover the scalar factor RQ reduces energies (0<RQ≤1) but leaves projectors W unchanged. Hence χ(q,0) increases and f(q) decreases compared with unscaled Wilson, strictly for nontrivial q with active transitions. At L=32, q=(π,π,π), χ=.5400143445, 1.56605494 times unscaled, while f falls to .64802257 of unscaled. q=(π,0,0) gives χ increase factor 1.43938322, f ratio .67961254. Across all cases the direct energy double-commutator and spectral calculation agree to maximum 8.27e−14 per site. This is exact quadratic response of the whole *free* matter sea, not a fitted susceptibility or assumed density of states.

Now couple to the two prior Gaussian static Coulomb kernels, C_U(q)=g²Q/F and C_V=R²Q C_U. Integrating out the free fermions to quadratic order in the static scalar potential gives the screened comparison C_eff=C/(1+Cχ). This is a one-loop/static Gaussian (RPA) effective response; it is not exact at finite field amplitude, finite coupling when fermions themselves are fully interacting, nor real-time interacting photon dispersion. However the response cannot make the two kernels equal: their ratio becomes

    C_eff,V/C_eff,U = m(1+C_U χ)/(1+m C_U χ),  m=R²Q.

For any finite χ≥0, 0<m<1 gives strict m≤ratio<1. The density probe Ward identity is common to both, exact free pole matching is common to both, yet even with the explicit sea polarization the two physical static responses differ. At triple-π q, bare ratio=.25, dressed at g=1 ratio=.2583438533; at single-π q, bare ratio=.4115226337 and dressed=.4357034099. This is a controlled perturbative discriminator. Strong-coupling screening may change all parameters and cannot be inferred from this Gaussian comparator. These numbers are dimensionless regulator responses, not experimental couplings.

## 5. Verification and limitations

Standalone Node prop.js constructs exact BigInt Bernstein and origin polynomial certificates for the self-dual photon; samples all 2,924 ordered nonzero momentum representatives for each of five approximation degrees; computes density spectra, f-sum checks and static screening comparators at L=8,16,32 and four momenta each using exact analytic band projector weights. V8 run completed, no external packages or full repository CI. The exact self-duality obstruction is algebraic (simple-root valuation under cubic little groups), not a sampled optimization. The constructive escape is strictly finite range for every n, not claiming finite-range *exact* equality for standard Wilson. A compact self-dual microscopic model including magnetic source states and a new non-Wilson finite-range spinor may be a promising next direction. Neither gauge covariance, free dispersion, global group-speed bound nor charge Ward constraints suffice to select the prior metric pair. No realized interacting TOE, full renormalization theorem or observed constants are claimed.
