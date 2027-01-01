# From Cayley charge protection to induced Wilson loops and a candidate common cone

## Prior work and precedents

The preceding `exchange_cayley_20270101/gauge` packet constructed the charge-conserving doubled Cayley parent and exact uniform charged mode and coupled all eight chart modes to compact links. It retained a supplied magnetic Wilson term. The `reciprocal_cover_20270101/gauge` acoustic-band result involved heavy free determinants and a modified Villain model, not the actual protected Cayley vacuum. Our native fermionic dense-band control found a plasma obstruction. A Windows `git grep` of origin/master for pi-flux, flux phase and vacuum polarization found earlier pi-flux tight-binding comparators: e.g. `2026-11-04_two_e8_glue_h4_w33_nogo_pi_flux_photonic.md` and `microscopic_polar_exchange_20261222/gauge.md`, `polar_gauge_compactification_20261222/gauge.md`. These supplied a sign pattern or tuned velocities rather than deriving pi flux from this interacting vacuum. Searches through recent replay packets confirmed the difference with existing link and Cayley models. We explicitly do not claim novelty for the well-known pi-flux lattice Dirac band itself, nor the phenomenon of QED infrared velocity matching.

Relevant primary precedents: [Fidkowski–Kitaev](https://arxiv.org/abs/0904.2197) (Majorana interaction), [Kogut–Susskind](https://doi.org/10.1103/PhysRevD.11.395) (Hamiltonian gauge links), [Hermele, Fisher, Balents](https://arxiv.org/abs/cond-mat/0305401) (weak-coupling emergent photons from ring exchanges), [Hayami et al.](https://arxiv.org/abs/1305.5031) and [Otsuka et al.](https://doi.org/10.1103/PhysRevB.102.155152) (3D pi-flux Dirac models), [Isobe–Nagaosa](https://arxiv.org/abs/1205.2427) (velocity RG in 3+1D electrodynamics), [Samuel](https://arxiv.org/abs/2208.03001) (geometric scalar in Born–Oppenheimer projection). These establish context, not a proof of the project-specific model.

## 1. Exact shortest Wilson loops from the interacting Cayley vacuum

The prior signed-quartet parent after physical charge twirl has H_T spectrum -24,-12,-8,0,4 and exactly commuting strong uniform c_0=(sum c_i)/sqrt(8), where all eight chart orbitals satisfy ordinary CAR. The full chart-matched hopping on a supplied graph separates **exactly** into uniform c_0 hopping and seven transverse modes c_perp, at fixed compact link angles A. They are even operators on orthogonal modes and commute. At bare electric coefficient zero the gauge angle remains an operator, but is static: all link-angle multiplication operators commute with the Hamiltonian. The local interaction acts trivially on c_0. For a fixed total transverse charge 3 times site count and empty or separately controlled uniform sector, the t=0 transverse vacuum is the unique product of env3 states. The conserved total transverse charge rules out degenerate products involving the other local zero-energy env4 vacuum, because an env2 site would be required; every orthogonal product has energy at least 12 higher. The env4 complement works by particle-hole symmetry.

We verify without numerical eigenvectors using exact Gaussian-integer projector numerators:
- On env3, <g|d_i† d_j|g> = (3/7) P_perp, <g|d_i d_j†|g> = (4/7) P_perp, d_i=c_i−c_0/sqrt(8).
- Every d_i|g> lies exactly in removal shell +16 and d_i†|g> in addition shell +12. Thus every unfinished directed path costs 28 per connected component. On env4 the density and two gaps interchange.

Take a simple oriented cycle C_L, L>=3. The first winding-sensitive term of its fixed-angle transverse vacuum energy arises at order L. This is because gauge covariance requires net flow on edges to be a divergence-free current, and winding number 1 around this cycle requires minimum L hops. The same reasoning identifies the coefficient of an individual elementary cycle harmonic embedded in a larger graph at order L. Folded perturbation diagrams with intermediate vacuum returns cannot wind in L hops because a proper subset of the directed edges cannot have zero divergence. At finite volume the isolated transverse product vacuum remains analytic for sufficiently small t uniformly in angles by the norm bound ||V||<=8 times edge count and local gap12; this does not imply a volume-uniform series radius.

In a shortest forward winding each edge fires once. For a given chronological ordering, let r sites experience outgoing before incoming; 1<=r<=L−1. Every site is visited twice. Once both events have occurred, a site can be projected onto its original ground component when evaluating the final vacuum overlap: no later operation touches it, and the onsite resolvent preserves its excited eigenspaces. At intermediate times the unfinished sites remain in the exact charged shells. If S is the set of fired edges, the energy denominator is 28 times the number of connected path components of S. Global CAR grouping gives sign (-1)^(r−1), the sign of a cyclic permutation of the r originally occupied one-mode sites in the associated occupancy ordering. This grouping is independent of the local transverse orbital label; local pairs contract to p P_perp or (1−p)P_perp with p=3/7. Their cyclic contraction is Tr(P_perp^L)=7. Thus the amplitude numerator for each ordering is (-1)^(r−1) 7 p^r(1−p)^(L−r).

The weighted number of histories is exactly

    A(L,r) = binom(L,r) binom(L−2,r−1).

Proof: pin one edge time at zero and integrate all other real times. Splitting by chronological orders converts consecutive time gaps into the product of inverse connected-component counts and the factor 28^(-(L−1)). Instead split by signs of adjacent cyclic differences: choose r negative differences and L−r positive ones. Both sets' absolute sums equal u, since cyclic differences add to zero. The coordinate map from all edge times relative to the pinned edge to all but one difference has determinant magnitude one. The negative and positive simplex volume factors are u^(r−1)/(r−1)! and u^(L−r−1)/(L−r−1)!; their common integral against exp(-28u) gives binom(L−2,r−1)/28^(L−1). Multiply by the number binom(L,r) of sign patterns. The permutation sign and occupation factor are constant within each sign pattern. Independently the sum over r equals binom(2L−2,L−1) (central binomial / Pascal).

Therefore the exact leading term is

    -t^L C_L(p)/28^(L−1) (W_C + W_C†)
    C_L(p) = 7 sum_{r=1}^{L−1} (-1)^(r−1) binom(L,r) binom(L−2,r−1) p^r(1−p)^(L−r).

A sign change of p to 1−p gives C_L(1−p)=(-1)^L C_L(p). On env3:

| Loop length | C_L | Minimum-flux preference of this harmonic |
|---|---:|---|
| 3 | 36/49 | 0 |
| 4 | -528/343 | pi |
| 6 | 2232/2401 | 0 |

This is not a fixed positive Wilson coefficient: the sign and magnitude are calculable consequences of the same matter vacuum, CAR and cycle length. On env4 the odd-loop preferred flux reverses. Two triangular zero-flux constraints enforce zero perimeter flux and therefore compete with the isolated square harmonic preference. On a cubic lattice all elementary pi-square constraints are compatible, e.g. U_x=1, U_y=(-1)^x, U_z=(-1)^(x+y) on even periodic extents. That is a nontrivial candidate vacuum relative to which the uniform carrier is relativistic. The shortest-loop coefficients do not establish absolute minima at all couplings, a selection between spatial graph families, or an all-orders interacting vacuum.

Verification: exact local projectors, 46,230 explicit CAR history permutations through length8, subset weighted counts through length16, closed rational coefficients through length32. `induced_loops.py` constructs the actual chart matrices and verifies local shells and Gram identities rather than supplying p and the excitation denominators to fit the result. The signed native forms and local charge twirl are copied prior dependencies.

## 2. Reciprocal electric response and quantum geometry

Without bare electric kinetic energy the full Hamiltonian commutes with every link U, so matter elimination cannot generate true electric motion: an effective theory can be represented as a direct integral over A with all multiplication observables preserved. This is an exact conserved-algebra obstruction, independent of plaquette coefficients. A nonzero κ E^2 or other genuinely conjugate generator is required.

For finite nonzero κ, choose normalized transverse ground |g(A)> on a finite graph wherever it is isolated and smooth. The exact compression of the kinetic operator to wavefunctions f(A)|g(A)> is

    κ sum_l [(−i∂_l−B_l)^2 + g_ll],
    B_l=i<g|∂_l g>,
    g_lm=Re(<∂_l g|(1−|g><g|)|∂_m g>).

Signs of B depend on the convention of the connection, here chosen with E=-i∂. This follows from the norm-squared of each derivative and is a quadratic-form identity, not a proof that the ground bundle is dynamically invariant. The uniform charged carrier remains in the same projected operator with the same A-dependent hopping and shared physical Gauss constraints.

In the small-t expansion each virtual transverse charge transfer has weight 12/7 in each direction and energy 28. Distinct physical links have distinct charge defects on simple graphs; the two directions have opposite A derivatives. Hence

    g_ll = (3/686)t^2+O(t^3),     g_lm=O(t^3) (l!=m),
    B_l = O(t^3) in the vacuum-parallel gauge.

The dynamical electric susceptibility has the same virtual excitation origin. In a single-link gauge orbit |g(A)>=e^(i A (Q_L−3))|g(0)>, the Berry connection is zero in the symmetric env3/env3 ground, and the quantum metric is exactly Var(Q_L). Let b=(Q_L−<Q_L>)g, D=H−E_g on the orthogonal complement. The paramagnetic current is iDb up to sign. The diamagnetic term is 2<b|D|b>. The complete finite-frequency transverse-gauge-orbit kernel obeys exact Ward relations

    K(0)=0,
    K(ω) = -ω^2 <b|[(D−ω)^(-1)+(D+ω)^(-1)]|b>,
    I_ind = lim_{ω→0}[-K(ω)/ω^2]=2<b|D^(-1)|b>.

Euclidean response is positive. At leading order D=28 on b, yielding I_ind = (3/9604)t^2. This equals 2g_ll/28 at leading order. The small-κ electric energy correction from adding that inertia to 1/(2κ) is κ_eff=κ−(96/7)t²κ²/28³+..., consistent with the earlier virtual-link diagonal-energy result.

The actual two-cell neutral full matched model has C(16,6)=8008 Fock states and all 32,032 nonzero physical hopping entries exactly preserve Gauss (E=Q_L−3). Select total uniform occupation zero using a commuting penalty strictly zero in the target sector; no rotor cutoff. For six t=.0125–.5, exact static gauge orbit variance, Fubini–Study overlap second difference and κ energy derivative agree. At t=.0125, g_ll/t²=.00437319503 vs 3/686=.00437317784; I_ind/t²=.000312371376 vs 3/9604=.000312369846. Evaluated all 18 finite-frequency Ward controls at ω=1,3,5 using separate current and charge resolvents; residuals <1e-10.

## 3. The square-loop magnetic vacuum and the origin of a relativistic carrier

For a supplied cubic nearest-neighbor graph the heavy Cayley environment's leading square term selects pi flux (not zero). The uniform charged mode already present in the exact full matched Hamiltonian sees precisely these signs. No extra spinor hopping channels or Wilson mass are inserted. Ordinary magnetic translation with two doubled coordinates has four sublattice sites. In its Bloch basis

    H(k) = -2t (cos k_x X⊗I + cos k_y Z⊗X + cos k_z Z⊗Z)
    E(k) = ±2t sqrt(cos² k_x+cos² k_y+cos² k_z), each twice.

The three gamma matrices anticommute and square to identity. Their central chirality operator iΓ_xΓ_yΓ_z has ±1 eigenspaces of dimension2, so each fourfold node contains opposite chirality Weyl blocks. There are two such nodes in the reduced Brillouin zone: kx=ky=pi/2 modulo pi, kz=±pi/2 modulo 2pi. Their isotropic linear cone velocity is v=2t in lattice units. This is vectorlike, not the observed chiral spectrum. The lattice and half filling are supplied, compensated by appropriate total integer background if Gauss is imposed.

At half filling in the static model, pi flux also beats zero flux for the *uniform carrier* sea, even without the heavy environment. Sign-average Jensen gives

    E_sign |s_x a_x+s_y a_y+s_z a_z| <= sqrt(a_x²+a_y²+a_z²),

strict whenever at least two a_i are nonzero. The right side is the pi dispersion magnitude divided by 2t, while the sign average of the left side equals the normalized zero-flux magnitude. Integration (or even twist grids symmetric under cos sign changes) proves strict energy improvement over the zero flux comparator. At L128, env-independent uniform-sea energies per physical site/t are -1.1938011331 vs -1.0024242392. This does not prove minimization over arbitrary flux states or matter-induced pi selection at fixed compact coupling. Geometry selection, local integer charge background, fermion doubling and dynamical gauge effects remain.

## 4. Heavy-loop-only common speed obstruction and an infrared escape

The square term induces stiffness K_4=(33/235298)t^4 around pi flux, since its energy is -2 |C4| t^4/28³ times cos of the shifted flux. A supplied bare electric coefficient κ gives quadratic photon velocity sqrt(2κK_4) and two transverse oscillator polarizations (cubic curl symbol). If κ/K_4 is bounded in a weak-coupling small-hopping limit, the ray-like photon speed is O(t^4) whereas the protected carrier cone speed is O(t). Their ratio scales O(t^3); matching by simply increasing κ takes us outside that compact weak-coupling scaling. The problem closely parallels the known spinon/photon scale disparity in quantum spin ice.

The crucial difference from a dense Fermi band is that this half-filled carrier has only two Dirac points and no finite-area Fermi surface at zero energy. Its own transverse particle-hole response is therefore not negligible in the infrared. For q along z, take x current J_x=2t sin(k_x) Γ_x; n=(cos k)/||cos k||, m similarly at k+q. For the filled valence and empty conduction bands the transition weight is

    w(k,q)=4t² sin² k_x (1−n_x m_x+n_y m_y+n_z m_z),
    δ(k,q)=2t (||cos k||+||cos(k+q)||).

Direct trace of band projectors gives the weight. At zero temperature the Euclidean paramagnetic response per magnetic Brillouin measure/physical site is χ=∫ 2δ w/(δ²+ω_E²). The lattice diamagnetic term cancels χ(0,0) in the thermodynamic limit by periodic integration of the occupied-band second derivative. We subtract the finite-grid D−χ(0,0) twist curvature using identical momentum sampling. This is not imposing the absence of plasma at finite density; the nodal vacuum has vanishing Drude stiffness by that continuum BZ identity and absence of Fermi surface.

Analytic leading log: write v=2t and momentum p measured from either Dirac node. For q=0, the coefficient of ω_E² in χ(0,0)−χ(0,iω_E) is [1/(2v)] (1−p̂_x²)/|p|³. The angular average is 1/(3v). The radial measure is d³p/(2π)³, giving 1/(6π² v) times log cutoff/IR scale **per node**. For q along z, expand χ(q,0) to second order for |p|≫q. Writing a=p̂_x² and c=p̂_z, the second-order dimensionless coefficient of χ is -5 a c² + (3/2)c²+(3/2)a−1; its angular average is -1/3. Thus χ(0,0)−χ(q,0) has coefficient v/(6π²) log per node. The odd expansion term integrates to zero. Separating an annulus O(q)≪|p|≪1 from the inner O(q) ball and the regular lattice outside shows the inner/outer corrections are bounded after division by q², as are the lattice-gradient corrections to the annular coefficient. These estimates establish the leading logarithms with the same v. In particular for N_D=2 nodes:

    K(q,0)/q² = N_D v/(6π²) log(Λ/q)+O(1),
    K(0,iω_E)/ω_E² = N_D/(6π²v) log(Λ v/ω_E)+O(1).

The dimensionless coefficients in O(1) depend on the regulator. In units t=1, predicted logarithmic slopes are .06754746 and .01688686. The 384³ physical-cell midpoint quadrature (4-site magnetic Bloch matrix analytically integrated, not 384³ exact many-body simulation) gives measured q-doubling slopes .06546511 and .01638059. The ratio K(q,0)/K(0,i vq) rises .80685 -> .89859 across q=pi/8 to pi/96. Both fitted slopes lie within 4% of the annular prediction, with finite-grid twist residual 4.617e-6 at L384. Thus the uniform charged Dirac sea supplies a candidate induced common cone in the leading infrared logarithm, without tuning the bare scalar velocity coefficients to agree. The established mechanism of emergent velocity matching in anisotropic QED uses interacting RG; ours is only the one-loop/free-carrier lattice response.

Important scale obstruction remains: if bare electric coefficient κ=O(t^4) so the *heavy loop* sector is weakly coupled, the Dirac logarithm must exceed bare inertia 1/(2κ) divided by N_D/(6π² v). This requires log(Λ/q)≫3π²v/(N_D κ)=O(t^-3). Thus the crossover can be exponentially distant; no promise of a physical common speed follows.

## 5. Actual subthreshold poles in the stated Gaussian reciprocal comparator

The transverse retarded inverse kernel combines the heavy induced stiffness, bare κ, and full nonzero-q free Dirac particle-hole transitions:

    D_R^-1(q,ω)=K_4 [2 sin(q/2)]² + K(q,0) − ω²/(2κ)
                 − ∫(2w/δ) ω²/(δ²−ω²).

The static term K(q,0) uses the infinite-volume Ward subtraction estimated on the same finite mesh. Below the conservative continuum threshold 2t sin q, every δ is greater than or equal to that threshold: minimize |cos kz|+|cos(kz+q)|. The kernel is strictly decreasing in ω² and any zero below that bound has positive pole weight -1/(∂D_R^-1/∂ω²). At L192 and q=pi/48 all four κ controls produce a root below the *continuum* bound, not just the finite-mesh gap. t=1:
  κ=.02: ω/q=.09966253,
  κ=.2:  ω/q=.31163523,
  κ=2:   ω/q=.89021385,
  κ=10:  ω/q=1.46492698.
The threshold divided by q is 1.99857. Pole root residuals <1e-10 across 16 controls; all weights positive. The second transverse direction is identical by cubic axis symmetry. This is an interacting-*response* Gaussian/RPA pole, not a nonperturbative interacting compact photon. The t=1 and κ values are dimensionless comparative controls, not a jointly controlled weak-hopping/weak-gauge limit. Neither full compact gauge dynamics nor self-consistent fermion dressing is simulated by these poles. In the true hypothesized common-cone regime the interacting vacuum might confine, generate a fermion mass, or change the background. The local pair coefficients, spatial graph, half filling, gauge variables/electric term, integer backgrounds and projected Gaussian comparator remain supplied.

## Replay

Run `python induced_loops.py`, `python quantum_metric.py`, `python pi_flux.py`, `python rpa_pole.py` from this directory (NumPy, SciPy, SymPy). Each writes the corresponding frozen JSON. `cayley_u1.py` and `cayley_winding.py` are copied prior dependencies, not counted as new replay modules. All four modules passed server-side. The results connect the *same* microscopic chart hopping and Cayley vacuum to: signed magnetic loops, a pi-flux relativistic vectorlike carrier, quantum-geometric electric susceptibility, and a candidate leading-log common cone with two transverse Gaussian poles. They do not derive a local autonomous exchange schedule, prove a fully dynamical compact phase, remove mirrors, select observed matter content or prove a TOE.
