# Refinement generates genuine memory: exact finite lower bounds, passive compression, and reciprocal gravitational work

## Scope and relation to previous work

The previous packet `nonlinear_clock_and_covariant_matter_20270102/gravity/refinement.py` showed that flat embedded Whitney refinement preserves the injected Hodge energy while changing the physical spectrum. In particular, a 1→4 insertion has magnetic coarse/interior cross block zero and kinetic cross block generically nonzero. This pass asks whether that hidden susceptibility can be represented by a *fixed finite number* of new local clock registers, whether the memory has a controlled finite approximation, and what energy and strain coupling it contributes.

Repository searches at master 5b611a46 included `Whitney refinement`, `Hankel Whitney`, `Schur Pachner`, `refinement memory`, and `Schur oscillator`. Related precedents include `analysis/toe_20261203_auxiliary_pachner_null.py`, `analysis/rocky_toe_replays/relational_vacuum_compensation_20270101/pachnerrepair.md`, `analysis/2026-12-02m_three_axis_refinement_memory_preconditioning.md`, `analysis/toe_20261213_joint_perfect_memory.py`, and `analysis/toe_20261213_graph_perfect_action.py`. None of those search excerpts supplied the embedded Whitney Krylov rank certificates, finite-frequency energy envelope, or continuum cube calculation below. Primary literature context: [Dittrich and Steinhaus, Time evolution as refining, coarse graining and entangling](https://arxiv.org/abs/1311.7565), discusses perfect discretizations and nonlocal dynamics; [Boffi, Fernandes and Gastaldi, Edge finite elements for the approximation of Maxwell resolvent operator](https://www.numdam.org/item/M2AN_2002__36_2_293_0/), establishes relevant convergence under element hypotheses; [Bauer, Pauly and Schomburg, Weck's Selection theorem](https://arxiv.org/abs/1809.01192), provides the Maxwell compactness context. This is standard Whitney/Maxwell finite-element physics conditional on a supplied Euclidean geometry, not a derivation of quantum or nonlinear gravity.

## 1. Fixed boundary, increasing hidden memory

Start with T=conv(0,e1,e2,e3) and keep its six boundary edge coordinates forever. Repeat strictly interior 1→4 moves, each time replacing a selected tetrahedron by four. No surface triangulation, continuum domain, deficit angle, volume or background metric changes. After m moves there are 4+m vertices and 6+4m edge cochains, with 3+m independent Gauss gradients. Thus the physical space has exactly 3+3m coordinates. The injected original three physical coarse fields are the rotations

    A_Ω(x)=Ω×(x−centroid).

Every such field is orthogonal to every fine gradient: subtract an affine extension of its boundary nodal values, for which the remaining hat combination vanishes at the boundary; integrate by parts using div A_Ω=0 and the vanishing mean of A_Ω. The coarse Whitney field restricts exactly to each fine tetrahedron. Every raw new edge vector has zero outer tangential trace, and the original curl is constant. Stokes then gives zero magnetic cross coupling. All these are exact, independent of insertion positions.

Select three of the four new radial edge cochains per insertion, omitting the edge from the new vertex to the smallest-index old vertex in its parent. The omitted edges form a forest ending at original vertices; together with coarse boundary gradients they can be gauged away. Orthogonalize the remaining raw edge vectors B against all fine gradients G, using the actual mass M:

    B_phys=B−G(G^T M G)^−1G^T M B.
    A=B^T K B, D=B_phys^T M B_phys, C=R^T M B_phys,

where R has the three injected rotation cochains. In the physical frame,

    M_total=[[M_c,C],[C^T,D]],    K_total=[[K_c,0],[0,A]].

M_total and K_total are positive definite, because gradients were removed on a contractible domain. The exact frequency kernel is

    S(λ)=K_c−λM_c−λ² F(λ),    F(λ)=C(A−λD)^−1 C^T, λ=ω².

The prior packet evaluated this at one insertion; the present packet evaluates its exact realization complexity.

Let H=A^−1/2 D A^−1/2>0 and Z=A^−1/2 C^T. Then

    F(λ)=Z^T(I−λH)^−1 Z.

The coefficients are matrix moments F_j=Z^T H^j Z. The block Hankel matrix [F_(i+j)] is the Gram matrix of [Z,HZ,H²Z,…]. Its stabilized rank r is exactly the dimension of the reachable and observable space (H is symmetric); a finite rational realization with fewer than r states cannot have that Hankel rank. Equivalently each positive pole contributes the rank of its positive semidefinite residue. Multiplication by λ² does not cancel a pole at finite nonzero λ. In Laplace variable s, λ=−s², each independent oscillator's two conjugate imaginary poles requires two real first-order state coordinates. This statement is about time-independent linear realizations and full frequency response, not arbitrary nonlinear state encodings.

**Exact finite rank certificate:** assemble all integrals from rational barycentric gradients and reduce modulo prime 10007 after computing each exact rational volume sign. Build (A^−1D)^j A^−1 C^T by modular inverses and Gaussian elimination. At each of the eighteen nested mesh depths m=1..18, the final rank equals the full hidden dimension 3m. A nonzero minor over the prime field is a nonzero rational minor, because denominators and necessary pivots are invertible in the verified construction. Similarity by A^1/2 gives exactly the rank of the real Gram construction above. This lower bound is therefore not a floating eigenvalue tolerance.

| Interior insertions | Original physical observables | Minimum hidden oscillator coordinates | Minimum auxiliary real-time first-order states |
|---:|---:|---:|---:|
| 1 | 3 | 3 | 6 |
| 2 | 3 | 6 | 12 |
| 6 | 3 | 18 | 36 |
| 12 | 3 | 36 | 72 |
| 18 | 3 | 54 | 108 |

At m≥2 each Krylov step adds exactly three independent directions until saturation. At m=1 the instantaneous C rank is two but the second Krylov step reaches the third oscillator; counting cross rank alone underestimates memory. All injected coarse mass/stiffness blocks remain identical (also checked modulo 10007). Each found maximal minor is rational in the vertex parameters within the corresponding combinatorial refinement, so full reachability holds on an open dense set of its admissible rational placements. This is an exact finite family certificate, **not a proof for every arbitrarily deep 1→4 hierarchy**, and no uniform mesh regularity is claimed. The increasing aspect ratio is a limitation of this specific hierarchy.

Schur elimination composes exactly: minimizing the same quadratic form over two sets of interior variables consecutively or jointly is the same algebraic operation (all indicated inverses must exist). Numerical checks at m=1,2,4,6,8,12 yield maximum sequential-versus-direct residual 1.45e−16 in the tested basis. This is a consistent boundary-response transport on the same refined geometry; it is not equality of physical responses between different geometries or move orderings ending in different meshes.

## 2. How to compress without inventing negative energy

The full memory may be large, but there is a controlled passive approximation. Set V_l to an orthonormal basis of span(Z,HZ,…,H^(l−1)Z). Define

    F_l(λ)=Z^T V_l [I−λ V_l^T H V_l]^−1 V_l^T Z.

This retains at most 3l hidden oscillators; it is literally the original positive mass and stiffness quadratic forms compressed to a subspace, so it has no negative-energy modes or invented anti-damping. It exactly matches F Taylor moments 0 through 2l−1, since for products H^i and H^j with i,j<l the relevant Krylov powers are captured, and symmetry gives the degree 2l−1 mixed term as well. In the positive-resolvent region λ<1/μ_max, μ_max=||H||, Galerkin is a minimizer of the positive linear solve. Projection error gives

    0 ≤ F_1(λ) ≤ F_2(λ) ≤ … ≤ F(λ)

in Loewner order. A uniform relative matrix bound follows directly from a polynomial trial solution. For 0≤λ<1/μ_max use the truncated Neumann series in λH, relative error in the (I−λH) energy norm at most (λ μ_max)^l. For λ=−ξ²<0 use Richardson iteration with α=(1+ξ² μ_max)^−1, whose residual contraction is ρ=ξ² μ_max/(1+ξ² μ_max). Squaring the relative energy error gives

    0 ≤ F−F_l ≤ ρ^(2l) F,
    ρ = λ μ_max for 0≤λ<1/μ_max,
    ρ = ξ² μ_max/(1+ξ² μ_max) at λ=−ξ².

These are deterministic bounds and do not assume a numerical eigenvalue fit. The finite floating checks compare actual matrices, monotonicity and these bounds for both real frequencies below the first pole and Euclidean frequency, with the exact rank certified independently above. At m=12, λ=0.7/μ_max, the 9-auxiliary (3 Krylov steps) relative Frobenius error is 1.75921e−4; the 15-auxiliary (5 steps) error is 8.25918e−7, versus 36 exact hidden oscillators required. At λ=−0.7/μ_max the corresponding errors are 1.18128e−6 and 1.84932e−10. The relative numerical values depend on basis and are not uniform limits with m. The exact Loewner bound is basis covariant.

Thus fixed finite approximate low-frequency memory can work without declaring the real hidden modes absent. Only the exact frequency response requires the full rank.

## 3. An analytic infinite-memory continuum comparator

The finite rank tests are not the sole evidence. On the unit cube impose the source-free Maxwell natural boundary condition n×curl A=0 and the normal-zero, divergence-free Gauss sector. For each positive n,m the normalized exact transverse mode with k_z=0 is

    u_nm = 2/sqrt(n²+m²) ·
           (m sin(nπx)cos(mπy), −n cos(nπx)sin(mπy),0),
    λ_nm=π²(n²+m²).

It is divergence-free, normal-zero at every face, and satisfies the stated natural curl condition. Let f=(−(y−1/2),x−1/2,0) be a coarse rotational record, and P its true transverse L² projection. As u is transverse, <P f,u>=<f,u>. Direct one-dimensional integrals give

    ∫ sin(nπx) dx=(1−(−1)^n)/(nπ),
    ∫ (x−1/2)cos(nπx) dx=((−1)^n−1)/(n²π²).
    <P f,u_nm> = 16/(π³ n m sqrt(n²+m²))   if n,m odd,
                 0                            otherwise.

All integrals are over [0,1]. Taking n=1 and every odd m gives infinitely many **distinct** poles with strictly positive squared residues

    λ_(1,m)=π²(1+m²),
    |<P f,u_(1,m)>|²=256/[π^6 m²(1+m²)].

Other modes degenerate at the same λ can only add nonnegative spectral residue, not cancel it. The projected scalar resolvent <P f,(T−λ)^−1 P f> therefore cannot be rational with finite pole count or be represented by a fixed finite time-independent linear Markov model. The script checks 24 exact trigonometric integrals and seven coefficient examples (including parity zeros). This true continuum argument establishes an infinite hierarchy for a well-defined coarse observable on a different flat domain; it does not invoke convergence of the preceding nested tetrahedral meshes or identify electric charge with these modes. No finite-observation hidden dimension bound here implies a restriction on arbitrary nonlinear encodings or general relativity.

## 4. The physical energy and strain force are envelope derivatives of the same kernel

This test uses a fixed edge-coordinate frame, so a varying interior geometric parameter η changes the actual mass/stiffness without silently changing coordinates. Let L(λ,η)=K(η)−λ M(η), including all fine edge coordinates (interior gradients harmless away from λ=0 when internal L is invertible). Prescribe boundary x and solve stationary linear interior y; write q=Q x,

    Q=(I,−L_ii^−1L_ib)^T, S=Q^T L Q.

The interior rows of LQ vanish and the boundary rows of Q are the identity. Consequently Q derivatives cancel from first response derivatives:

    S_λ=−Q^T M Q,
    S_η=Q^T(K_η−λ M_η)Q,
    Q^T KQ = S−λ S_λ.

For a real harmonic boundary amplitude x, total cycle-averaged electric plus magnetic stored energy and reciprocal generalized strain force are therefore

    Ē = (1/4)x^T(S−2λ S_λ)x,
    f̄_η = −(1/4)x^T S_η x.

For a free eigenmode with Sx=0 the energy reduces to −λ x^T S_λ x/2>0. Thus the memory derivative is not a numerical inconvenience; it is the missing positive normalization of the retained oscillator response. Dropping frequency dependence changes energy, and dropping strain dependence changes the reciprocal force. The usual static Hodge alone cannot supply these.

On the fixed old tetrahedron insert an interior vertex (.1+η,.2,.3). Exact symbolic Whitney local differentiation and rational Schur checks at λ=.2,.5,1,3 verify the entire identities, with nonzero strain force on the three original coarse rotations despite the original M_c,K_c being independent of η. For example λ=1 gives trace of additional stored energy 1.0163074e−6 and trace of induced strain force −1.9346961e−6 in the rotation basis; λ=3 increases their magnitudes to 9.6044292e−6 and −1.7810208e−5. Signs of individual strain components are not universal, and this trace is basis dependent. The experiment is a driven boundary response, not an undriven vacuum energy or gravitational wave.

Finally let η actually vary in time, keeping the fine edge frame fixed. The real time action L_time=1/2 qdot^T M qdot−1/2 q^T Kq gives

    M qddot + Mdot qdot + Kq=0,
    E=1/2 qdot^T M qdot+1/2 q^T Kq,
    dE/dt = −ηdot (qdot^T M_η qdot − q^T K_η q)/2.

The bracket is exactly minus the energy transfer per unit geometric velocity, i.e. the reciprocal generalized force obtained by varying the *same* action. Ten independent nontrivial rational moving-geometry checks give exact cancellation. This avoids neglecting either Mdot or the stored auxiliary energy. If one chooses a time-varying physical basis rather than the fixed edge frame, its connection terms must be retained; the fixed-frame calculation deliberately does not derive nonlinear gauge constraints in that frame.

## Replay and kill criteria

`python refinement_memory.py` replays the 18 exact modular rank certificates, the six numerical spectra/Schur and passive error controls, and the exact continuum mode integrals. `python refinement_stress.py` independently replays the symbolic geometry derivative, all four rational harmonic matrix identities and ten reciprocal dynamic-work controls. Dependencies Python 3, NumPy, SciPy, SymPy. Frozen JSONs are generated beside the scripts.

A missing modular rank, negative spectral residue, failed positive error inequality, or nonzero envelope/work residual would directly falsify the corresponding certificate. No fit of a gravitational coefficient or photon speed occurs. These results show why a local scalar source based only on instantaneous coarse records cannot generally enforce exact refinement covariance: the relevant response, energy and force require hidden causal memory or an equivalently nonlocal action. They also supply a constructive frequency-controlled way to approximate that memory rather than hypothesizing arbitrary corrections.

Next: include geometry kinetic and gauge variables in the same reduced action and derive an actual finite clock/constraint algebra, not merely an energy identity. Test composition of the retained auxiliary response operators under Pachner moves with distinct final triangulations, and derive a quantitative consistency regime where the omitted memory can be bounded in the physical metric itself. Nonlinear gravitational refoliation, two interacting tensor polarizations, universal stress-energy coupling and Newton's constant remain unproved.

## 5. Stronger finite gravity obstruction: independent local lapse constraints generate the entire quadratic algebra

This final test attacks the actual discrete constraint problem, not just the passive response. In the fixed physical Gauss quotient above let q be the full 3+3m matter configuration, p=M_total qdot its canonical momentum. Each fine tetrahedron c contributes positive local physical matrices M_c,K_c with sum M_total,K_total. Its true share of the conserved energy is

    H_c(q,p) = 1/2 p^T M_total^-1 M_c M_total^-1 p + 1/2 q^T K_c q.

Here the global inverse is important: p is canonical, not the local velocity. The full sum equals the exact positive field energy. Now generously supply an independent ideal clock (T_c,P_c) in each cell and propose a minimally parametrized normal constraint C_c=P_c+H_c. They are not first class in general, because their brackets are the actual exchange-energy currents {H_c,H_d}, and C_c=0 merely sets the clock momenta, leaving arbitrary matter q,p. Could we repair this by declaring those energy-current brackets to be additional constraints?

The Poisson algebra of homogeneous quadratic forms is isomorphic (up to a conventional sign in correspondence) to sp(2N) for N physical matter coordinates. The flow matrix for each H_c is

    X_c = [[0,M_total^-1 M_c M_total^-1],[-K_c,0]].

The script independently assembles each local Hodge, projects all Gauss gradients, and obtains the exact matrices modulo 10007. It extends the span of generators by repeated matrix commutators; in a separate computation it starts *only* with the pairwise commutators [X_c,X_d] and repeatedly brackets with X_c. This is the derived ideal generated by the energy-current constraints and their consistency conditions, not an ordinary arbitrary enlargement.

| Physical geometry | N | Independent clock counts | Nonzero initial pairwise brackets | Full generator rank | Current ideal rank |
|---|---:|---:|---:|---:|---:|
| 1→4 centroid | 6 | 4 | 6/6 | 78 | 78 |
| 1→4 offcenter | 6 | 4 | 6/6 | 78 | 78 |
| 1→4 asymmetric | 6 | 4 | 6/6 | 78 | 78 |
| Two nested 1→4 | 9 | 7 | 21/21 | 171 | 171 |

The symplectic Lie dimension is N(2N+1); each modular rank is a rigorous rational lower bound (all projected matrices and inverses verified at the prime). Since that lower bound saturates the exact ambient symplectic dimension, the real current ideal is the **whole** sp(2N). The actual positive total H=sum H_c lies in the real linear span of current consistency conditions, although we did not initially impose H=0. A surface on which every derived consistency condition vanishes therefore has H=0, hence q=p=0. The independent local lapse clocks have erased every nontrivial physical Maxwell field, even with all the true auxiliary modes retained. The centroid decoupling of one coarse transfer kernel does not repair this separate local-constraint obstruction.

This is more than noncommuting local Hamiltonians: requiring arbitrary independent clock lapse functions and *no extra transforming geometry or shift generators* forces the current ideal. Declaring all currents zero removes the physical modes rather than producing Einstein's normal/tangential algebra. It does not rule out a genuinely dynamical metric/shift, clock-dependent many-body compensators, collective constraints, nonlocal perfect actions or a finite nonlinear gravitational algebra with different elementary constraints. But it excludes the tempting shortcut from local positive exchange-energy clocks to independent refoliation constraints in this native physical Whitney comparator.

Replay: `python local_constraint_ideal.py` (imports the accompanying `refinement_memory.py` assembly; all four exact full-dimension ranks and local decomposition identities are checked, frozen results in `local_constraint_ideal.json`).
