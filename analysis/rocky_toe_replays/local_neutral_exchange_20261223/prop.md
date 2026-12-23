# Strictly finite-range reciprocal Maxwell–Wilson comparator with exact all-zone matching and speed bound

Continuation of [polar_fugacity_arithmetic/prop.md](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/polar_fugacity_arithmetic_20261222/prop.md). That pass obtained exact Maxwell–Wilson dispersion with a local action but nonlocal canonical electric inverse. Here the canonical Hamiltonian is strictly finite-range, ordinary Gauss transport is preserved even at nonzero compact gauge coupling, and an exact polynomial certificate establishes a uniform free group-speed bound. This is a constructed interacting Hamiltonian, not an interacting spectral-matching or continuum renormalization theorem. Primary literature context: Luo et al., [Improved lattice gauge field Hamiltonian](https://arxiv.org/abs/hep-lat/9804029) describes how improved Lagrangians yield infinite-range electric expansions; [Improved Hamiltonians for Quantum Simulations of Gauge Theories](https://doi.org/10.1103/PhysRevLett.129.051601) studies gauge-invariant improved Hamiltonians and quantum circuits. These results motivate, but do not establish, the polynomial construction below.

## 1. Remove the inverse canonical metric without losing exact common dispersion

Use the previous Wilson Hamiltonian H_W(k)=Σ α_i sin k_i + β Σ w_i/√3, with w_i=1−cos k_i, p_i=2 sin(k_i/2), Ω²=Σ p_i², and F=Σ sin² k_i+(Σw_i)²/3. Define the old diagonal nearest-neighbor metric

    G_i=1−w_i/2+Σw_i/6, Q=det G.

Then F=p^T G p and tr G=3. Every G_i lies in [1/3,5/3]. AM–GM gives Q≤1; concavity of log Q over w∈[0,2]^3 puts its minimum at a corner, where values (r active π coordinates) are 1,16/27,20/27,1. Thus Q≥16/27, and Q(0)=1. These are exact symbol bounds. Introduce an additional positive polynomial R=1−Ω²/24∈[1/2,1] (the reason for R is below). Supply the new matter generator and Maxwell Hamiltonian

    H_f'=R Q H_W,
    H_g=1/2 g² Π^T U Π + 1/(2g²) B^T V B,
    U=adj G, V=R² Q adj G, B=curl A.

U,V are positive polynomial diagonal convolutions; a conservative uniform lower bound is U≥I/9, V≥4I/243. Q has range three, R range one, U range two, V range seven, and H_f' range five in spatial graph distance. Magnetic plaquettes are ordinary. The exact free gauge constraint is p^T Π=0 (not p^T G E prescribed independently). There are two transverse propagating photon modes. On p⊥, restrict U to the positive real 2×2 matrix U_t. The curl C=|p|J there, with J the quarter-turn. Since V_t=R² Q U_t and U_t J^T U_t J=det(U_t) I, the two squared frequencies are

    ω² = R² Q |p|² det(U_t)
        = R² Q p^T adj(U) p
        = R² Q² p^T G p
        = R² Q² F.

The identity adj(adj G)=Q G was used. In the canonical equations the off-transverse component of dot A is pure gauge; projecting to A_t gives this dynamical matrix. The four-component fermion has exactly the same |E|=RQ√F, not an approximate match. R Q never vanishes, so the only free zero is k=0 and no new free doublers occur. At k→0, both speed slopes are 1. This is a *different* supplied polynomial free dispersion from the previous pass, not preserving its entire original F; it preserves the equality and IR speed of its two sectors. Canonical locality is now exact and no G^-1 inverse is used. Sample residual of transverse matrix identity 1.25e−14 across 12,341 momentum triples modulo permutations. Nonzero corners remain gapped, with common energies ≈0.5702225,1.1404450,1.7320508 for one, two, three active axes.

## 2. Exact uniform group-speed bound, and why R matters

The construction without R would have free group speed exceeding 1.1067 at some lattice momenta (sampled; unit speed defined by common infrared slope). This is not an acceptable inference that slope fixes the maximal propagation speed. The simple polynomial R above repairs the discrepancy while keeping positivity and locality. Here is a full exact rational certificate of |∇_k(RQ√F)|≤1. Write x_i=w_i/2∈[0,1], s=Σ x_i,

    F_n=3F=12 Σ x_i(1−x_i)+4s²,
    g_i=3G_i=3−3x_i+s,
    K=(6−s) ∏ g_i=162 RQ.

Because (dx_i/dk_i)^2=x_i(1−x_i), the desired inequality is equivalent at F_n>0 to positivity of

    P(x)=12·162² F_n − Σ_i x_i(1−x_i)[2 F_n ∂_i K + K ∂_i F_n]².

P has integer monomial coefficients, degree 12 in each variable. Convert to tensor Bernstein form on [0,1]^3 with a common integer denominator (product of three 12! factors); the coefficient formula  b_k=Σ_{j≤k} a_j ∏_i binom(k_i,j_i)/binom(12,j_i) is evaluated using BigInt. There is initially one negative coefficient, at index (1,1,1). Exact dyadic de Casteljau subdivision along the cyclic axes certifies all leaves except the origin box: 37 nodes, 18 leaves with all nonnegative Bernstein coefficients, remaining box [0,1/64]^3. At the origin, there are no negative coefficients through degree two and the three x_i² monomials each have coefficient 15116544. Every negative monomial of degree d≥3 on that box is bounded in magnitude by |a|·64^{-(d−2)} Σ x_i²; summing them consumes less than 0.085252 times the positive quadratic coefficient (checked by exact integer comparison). Hence all P≥0 including the origin, and the cone slope approaches 1. This is a global/free speed result, not a relativistic microcausality proof for continuous-time lattice Hamiltonians: a finite-range Hamiltonian generally has exponentially suppressed nonzero commutator tails outside its Lieb–Robinson cone, and interactions need not preserve the dispersion. The 12,341-grid independent derivative test found maximum sampled speed 0.9969188 with R and 1.1067917 without R (omitting k=0).

## 3. A local compact reciprocal Hamiltonian (not just free waves)

Let A_l∈U(1) angle, U_l=e^{iA_l}, Π_l integer angular momentum, [Π_l,U_l]=U_l. On a finite periodic spatial cubic lattice and each four-component CAR matter site define gauge-covariant T_i from ordinary links. Use S_i=(T_i−T_i†)/(2i), W_i=I−(T_i+T_i†)/2. The charged Wilson H_W(U) uses these instead of sin and w. Let \hat G_i=I−W_i/2+ΣW_j/6, \hat R=I−ΣW_j/12. At nonzero flux these operators do not commute across directions. Define the Hermitian K_op as the average of all 24 products of \hat R,\hat G_1,\hat G_2,\hat G_3 in every order. A concrete gauge-covariant hopping operator is (K_op H_W(U)+H_W(U) K_op)/2, of range five and exactly the prescribed RQH_W in a flat link background. The symmetrization is a supplied choice; no positivity of K_op at arbitrary flux is needed for Hermitian CAR hopping. The four-band single-particle operator is bounded on finite lattice, even for arbitrary flux.

For compact gauge dynamics retain the same positive finite polynomial U,V (scalar translation kernels on angle momenta and plaquette components, *not* charged covariant convolution). Choose the local gauge-invariant periodic magnetic potential

    H_B=(sin B)^T V(sin B)/(2g²) + c Σ_l (1−cos B_l)^2/g², c>0.

Here B_l is oriented elementary plaquette angle, with B_i components on corresponding normal-oriented faces. This is nonnegative; it vanishes precisely at zero compact plaquette curvature (flat connection), instead of leaving π-curvature spurious minima. Its harmonic expansion is exactly the previous V. The electric term g² Π^T U Π/2 is nonnegative and finite-range cross-link quadratic. Gauge fields remain genuine quantum rotors, not prescribed links: a matter hopping path shifts electric flux on every traversed link via [Π,U]=U. Each monomial in the symmetrized expansion is a finite-support Wilson path (and its reversed Hermitian partner) moving a charge between two endpoints, and its flux divergence matches the change of matter charge. The local Gauss operators commute termwise with the magnetic energy, electric energy, and matter path hops. The checker verifies endpoint-divergence identities for all 9,331 signed paths of length ≤5 (including repeated/backtracking paths). Ordinary charge mobility survives: since RQ≥8/27, the free nearest-axis sine coefficient projected onto sin k_i is strictly positive by integration of RQ sin² k_i (≥4/27 using normalized Brillouin measure). At least one finite-support charge path to the nearest neighbor has a nonzero coefficient.

Each electric term commutes with the others, each magnetic term commutes with the others, and finite range permits a finite number of support-colors for local hoppings. Thus symmetric product-formula steps built from these local gates preserve Gauss exactly and are unitary for arbitrarily chosen step size. This does not imply finite-step dispersion identical to the continuous generator, nor exact compact nonconfinement at finite coupling. The model has charged Dirac matter and neutral photon, and spin curvature and radiative corrections are not constrained to make their interacting spectra equal. A symmetric periodic magnetic potential has weak-background Hessian corrections starting quadratically in a uniform small magnetic flux, whereas charged Dirac Landau levels already have linear-in-|B| terms (continuum). Thus even in ordinary physics the desired equality is a free/kinetic or infrared-cone condition, not equality of excitation spectra in arbitrary gauge backgrounds.

## 4. Exact counterexample to unique electromagnetic response from a common cone

The canonical family above and its electric–magnetic kernel interchange U↔V share exactly the same two free photon frequencies and the same free matter frequencies. Both are positive, finite range, ordinary-Gauss, admit the same compact reciprocal construction, and obey the same global free group-speed bound. But a static unit test charge density ρ minimizes the electric quadratic energy with p^T Π=ρ. The Coulomb kernel (omitting the conventional 1/2 quadratic factor) is

    C_U(k)=g²/[p^T U^{-1} p]=g² Q/F,
    C_V(k)= R² Q C_U(k).

The ratio R²Q is nonconstant and ranges well below unity: at single-π and triple-π corners, exactly 100/243 and 1/4 respectively. Both have the same long-distance Coulomb leading coefficient and light cone; their finite-momentum charge responses differ. This is an explicit counterexample to inferring a unique microscopic electromagnetic law solely from identical complete free dispersion, locality, Gauss conservation and maximal group velocity. It is not evidence for a particular measured fine-structure constant. The kernel swap is a distinct Hamiltonian choice with normally electrically charged matter unchanged, not an electromagnetic dual relabeling of the same charged observables.

## 5. Replay and scope

Run `node prop.js` (filename as published; original durable note was dec23ac_prop.js). The V8 replay constructs the degree (12,12,12) exact polynomial with BigInt, performs the whole-cube positivity certificate (18 nonnegative Bernstein boxes + exact bounded origin box), checks both transverse eigenvalues and exact dispersion at 12,341 momentum points, verifies stated symbol extrema and all 9,331 signed-path divergence identities, detects the unmodified Q speed overshoot, and records distinct electrostatic corner responses. The code is standalone, no external packages. No full CI, nonperturbative compact simulation, or quantum many-body RG was run.

Next priority: couple the projected fermion and compact electric/magnetic kernels in a controlled weak-coupling renormalization calculation with separate electric/magnetic counterterms, test Ward identities and infrared velocity attraction, and search for a microscopic symmetry that chooses U rather than V or another polynomial deformation. Exact locality, gauge symmetry, causal free kinematics, and algebraic dispersion equality are now jointly constructive; autonomous dynamical selection and realistic chiral matter remain unresolved.
