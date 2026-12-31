# Physical source calibration and the resonant obstruction to exact interacting momentum

The previous winding-causal packet identified a mismatch between the staggered tensor derivative symbol and the physical scalar energy flux. This pass repairs the identification in a specified cubic scalar regulator, connects the resulting source to actual vacuum relative-entropy dynamics, and finds a stronger obstruction to extending that repair to interacting matter. It does not derive a metric, universal Newton coupling or nonlinear Einstein dynamics.

**Reconciliation.** Repo search uncovered earlier exact free-scalar symmetric staggered stress and quartic obstruction in [Dec02h scalar source verifier](https://github.com/wilcompute/W33-Theory/blob/b8f19b84931a83cbeacc23274721c844ccf7b2be/analysis/toe_20261202h_tensor_scalar_stress.py), and the normal-normal bracket in [Dec22 fixed scalar](https://github.com/wilcompute/W33-Theory/blob/b8f19b84931a83cbeacc23274721c844ccf7b2be/analysis/rocky_toe_replays/recursive_seven_stable_bundle_20261222/gravity.md) and [Dec30 record waves](https://github.com/wilcompute/W33-Theory/blob/b8f19b84931a83cbeacc23274721c844ccf7b2be/analysis/rocky_toe_replays/record_waves_20261230/gravity.md). The free identities below are independent controls of that foundation, not claims to first discovery. The additions are (i) modular time-derivative recovery of the physically conserved, oriented central momentum, (ii) a finite-range all-polynomial obstruction to preserving it, and (iii) an Umklapp degeneracy obstruction to dressing the charge even by nonlocal perturbative corrections. Parallel Pass13158 (478bfd5) selects the turn via matter clock phase conditional on light carrying it; its own G and common-speed assumptions remain. Here a concrete regulator supplies a calibrated source but shows an interacting obstruction independent of any supplied gravitational turn coefficient.

External context: [Eisler et al., Entanglement Hamiltonians for non-critical quantum chains](https://arxiv.org/abs/2007.01804), exact half-chain oscillator CTM normalization used in the preceding source pass; [Boguslavski, Lappi and Peuron, Conserved energy–momentum tensor for real-time lattice simulations](https://arxiv.org/abs/2312.02726), different Yang–Mills system demonstrating the general importance of site placement and finite-spacing conservation. The latter does not establish the scalar results below.

## 1. Local exact calibrated source (free comparator)

Use a periodic cubic lattice with spacing a, continuous time, canonical vertex fields q,p and H=Σ[p²/2+m²q²/2+Σ(D_i q)²/2], each positively oriented bond counted once. Let D_i be the staggered nearest-neighbor difference, A_i the corresponding two-endpoint average, both toggle the i-coordinate offset by half a cell (relabelling sites modulo translations). Denote u_i=D_i q. The equations are qdot=p, pdot=ΣD_i u_i−m²q. Use lattice sum convention without an overall cell volume; a common volume factor can instead be absorbed in the canonical normalization.

Define the following ten components in d=3:

    rho = 1/2 [p²+m²q²+Σ_j A_j(u_j²)]
    S_i = −(A_i p) u_i
    T_ij = (A_j u_i)(A_i u_j)
          + δ_ij/2 [p²−m²q²−Σ_k A_k(u_k²)].

Here rho and T_ii are on vertices, S_i on i-links, T_ij (i≠j) on ij-faces. Both diagonal and off-diagonal stress terms are strictly local. T_ij=T_ji. Products involving p in the quantum case are symmetrized; real quadratic Weyl symbols obey the exact classical linear-flow law under the quadratic Hamiltonian.

The elementary link identity is D_i(fg)=(A_i f)D_i g+(D_i f)A_i g. Exact conservation follows:
 
    rhodot + Σ_i D_i S_i = 0,
    Sdot_i + Σ_j D_j T_ij = 0.

For momentum, D_j[(A_j u_i)(D_j A_i q)] equals
u_i D_j² A_i q + A_j[(D_j u_i)(D_j A_i q)].
The latter term is D_i A_j(u_j²/2) because the staggered differences commute. Kinetic and mass terms cancel by the elementary product rule. Energy continuity follows from the endpoint allocation of the spring energy. No division by momentum or nonlocal projection is involved. These components therefore cancel the variation of the linear metric-source coupling against the free spin-two staggered displacement (on the matter equations, up to temporal boundary terms) on exactly the same placements used in the preceding staggered_spin2 pass.

### Distinguish source charge from derivative symbol

One plane wave with frequency omega=sqrt(m²+Σ[2 sin(k_i a/2)/a]²) has energy-flux/energy ratio

    P_i/E = ∂omega/∂k_i = sin(k_i a)/(a omega).

Consequently the normal-ordered one-quantum momentum charge associated with this exact local stress is sin(k_i a)/a, *not* 2 sin(k_i a/2)/a. Both converge to k_i at low momentum. This is the correct finite-spacing assignment for the chosen energy-current convention, removes the previous specific source calibration contradiction, and explains why lattice Ward conservation is possible despite equal free cones alone not forcing it. The charge generates a continuous **central difference** flow q' = −D_i^central q, p'=−D_i^central p, not a literal derivative on the pointwise scalar algebra or a unique physical microscopic translation symmetry.

With any supplied onsite V(q), the endpoint energy allocation gives the exact smeared normal bracket

    {H[N],H[M]} =
      −Σ_(i-links) [(A_i N)D_i M−(A_i M)D_i N] S_i.

Indeed the potential terms cancel and the two differentiated kinetic products reduce to the displayed wedge of endpoint lapse values. This is a matter normal-normal identity, not the full field-dependent gravity bracket. The numerical controls test arbitrary quartic as well as quadratic onsite potentials. Linear gauge-source coupling may be included in a reciprocal Hamiltonian, but matter equations then change and exact conservation of the *free* source need not survive beyond leading order in metric perturbation. No such full nonlinear invariance is claimed.

## 2. Actual vacuum modular records recover the conserved momentum, including its sign

Use unit lattice spacing for this section and the infinite normal direction of the previous Gaussian vacuum result; transverse directions are finite periodic. In a transverse Fourier sector k_t the effective mass squared is mu=m²+4Σ sin²(k_t/2). The exact CTM half-chain modular generator is K=beta(mu) K_B+const, beta(mu)=4 EllipK(−mu/4), where K_B is the affine weighted physical half-chain Hamiltonian. Fourier decomposition acts independently within each transverse plane, so no operation mixes degrees of freedom across the normal cut. For real q,p the complex Fourier pairs equivalently describe independent real sine/cosine sectors with the usual unitary transform normalization.

For a coherent displacement of the vacuum, covariance and marginal entropy do not change; the relative entropy of that sector at cut b is therefore exactly

    R_b(k_t) = beta(mu) [
       Σ_(x>=b) (x−b+1/2)(|p_x|²+mu|q_x|²)/2
       + Σ_(x>=b) (x−b+1)|q_(x+1)−q_x|²/2 ].

The internal normal spring is indexed by its left endpoint. The crossing spring at b−1/2 has zero affine weight; the expression does not insert the full lattice density across the cut. For profiles supported strictly to the right of the cut at the instant of observation, one can equivalently use the weighted full energy density because the crossing spring and its derivative vanish. Then discrete energy continuity and summation by parts give the exact finite-spacing identities

    E = Σ_(k_t) [R_b(k_t)−R_(b+1)(k_t)]/beta(mu),
    P_normal = Σ_(k_t) dR_b(k_t)/dt / beta(mu).

For general rapidly decaying profiles the far-left-cut limit gives these identities with vanishing boundary corrections. The tests use compact instantaneous displacement profiles only, not compact propagation support in continuous time. The second equation is new here: the **time derivative of a properly calibrated vacuum information record recovers the signed physical energy current/momentum**. The entropy itself is invariant under reversing momenta for a fixed coordinate displacement, but its instantaneous time derivative flips. This recovers the same P that obeys the staggered linear stress Ward identity, not merely a fitted continuum Lorentzian momentum. Rest mass inferred from E and P still depends on physical cone/calibration and the continuum limit; high-momentum lattice modes do not share a continuum Lorentz invariant dispersion. This reconstructs integrated normal charge about the supplied flat cut; it is not full local spatial stress tomography, a gravitational force recipe or a universal G. It requires the sector-resolved calibrator, not a single unresolved planar scalar entropy. It also is not an extension through the pure transverse factors of the seven-binary-edge model.

Numerical example L=4 transversely, m=.15, cut b=2: physical P=−.4705037433321, calibrated modular derivative −.4705037433320, naive 2pi-normalized derivative −.1403528273685. Thus the direction is recoverable from actual micro-vacuum modular records, whereas a wrong normalization significantly biases magnitude. 27 cuts in three transverse sizes recover E and P to at most 2.73e−12 absolute error; the CTM coefficient is the established infinite-chain result, evaluated on finite-support profiles, not the exact finite-interval reduced density matrix.

## 3. A stronger interaction no-go for the fixed central charge

For general onsite V, energy continuity remains exact, but

    d/dt Σ S_i = Σ_x V'(q_x)(D_i^central q)_x.

All quadratic contributions cancel on the periodic grid. In particular on a ring with q=(0,1,2,2,...), p=0, V=m²q²/2+g q⁴/4, at a=1 the derivative is −3g. If fixed energy density/current are demanded as above, any symmetric divergence stress would imply total momentum conservation, contradiction. Requiring vanishing for all configurations forces V' affine: take three consecutive cyclic constant blocks with values x,y,z. The condition reduces to the oriented determinant of the three plane points (x,V'(x)), (y,V'(y)), (z,V'(z)) being zero. This recovers the earlier quartic obstruction and generalizes its exact onsite condition.

### All finite-range polynomial interactions are excluded under the fixed charge

Stronger: no nonzero translation-invariant polynomial interaction of degree n>=3, of finite range R, commutes with this same fixed free momentum on an arbitrarily large periodic lattice. This holds for any finite number of canonical species and any q,p mixed homogeneous polynomial (or quantum Weyl symbol on the oscillator core).

Proof: translation invariance enforces sum k_j=0 modulo 2pi/a at each Fourier vertex. The continuous central-difference generator acts on every q and p Fourier component with the same signed symbol i sin(k_i a)/a. Thus each symmetrized degree-n coefficient V(k_1,...,k_n) must satisfy

    V(k_1,...,k_n) Σ_j sin(k_(j,i) a) = 0.

After eliminating k_n, the coefficient is a trigonometric polynomial in n−1 momentum tuples because the interaction has finite range. The sine sum is not identically zero for any n>=3: e.g. one direction has angles pi/3, pi/3, −2pi/3 and any remaining angles zero. Therefore it is nonzero on a nonempty open set, and analyticity forces the entire vertex coefficient to vanish. Degree sectors cannot mix because the generator is linear in q,p. In contrast degree two is allowed since the two momenta are opposite. Symmetrization within repeated species is understood, so identically vanishing Fourier coefficients correspond to a zero summed interaction rather than an arbitrary unsymmetrized representative.

Finite-size certificate: if every offset has magnitude at most R, eliminating k_n bounds each Laurent exponent by 2R. Multiplication by the sine sum increases that bound to 2R+1. Hence on periodic side L>=4R+3 the vanishing Ward polynomial on all sampled momenta implies vanishing identically by exact discrete Fourier inversion, because its exponents are distinct modulo L. This suffices for the stated finite-lattice obstruction too, independent of n. Shorter rings with aliasing or volume-dependent supports are not covered. We verify exact modular-prime coefficient ranks for 32 one-dimensional controls n=2,3,4,5, ranges 0..3, one or two species, 1399 columns. Each n>=3 Ward matrix has full column rank (up to 540× columns), and degree two annihilates identically. Nonzero full-size minor mod prime 1000003 is an exact integer rank certificate, not a floating-point rank estimate.

This is a substantial limitation on building a reciprocal interacting theory by simply reusing the free calibrated stress momentum. Finite range, exact continuous symmetry with this fixed generator, and nonzero local polynomial interactions cannot coexist. It does **not** exclude literal discrete translations, deformed charges, extended geometry/field content, nonlocal interactions with resonant support, or continuum Ward recovery with corrections.

## 4. Resonant Umklapp prevents even perturbative dressing of the momentum in a test model

Can the charge simply be modified as P(g)=P_0+g P_1+... when a local interaction V is added? For the ordinary positive onsite quartic, the answer is no on any periodic one-dimensional lattice L divisible by four, even without a locality assumption on P_1.

Use oscillator modes k a=+pi/2 and −pi/2 of identical frequency omega=sqrt(m²+2/a²). The normalized two-phonon states |+>=|2_k>, |−>=|2_−k> have exactly the same free energy. Their central momenta differ by 4/a. They have the same *discrete* total lattice translation phase because the net crystal momentum changes by a reciprocal lattice vector; this is a legitimate Umklapp process.

With V=Σ q_x⁴/4, q_x=(a_k exp(ikax)+a_k† exp(−ikax)+...)/sqrt(2 omega L), the term (a_−k†)²(a_k)² acquires phase exp(4ikax)=1 on all sites. Expanding with combinatorial coefficient six and normalized Fock matrix element two gives
 
    <−|V|+> = 3/(4 omega² L).

The first-order conservation equation is [H_0,P_1]+[V,P_0]=0. But between the degenerate states the first term vanishes identically for any well-defined P_1 matrix element, while the second has magnitude

    |<−|[V,P_0]|+>| = 3/(a omega² L) > 0.

Thus no differentiable perturbative family of conserved continuous momentum operators through the free calibrated P_0 can exist here. This obstruction is entirely independent of the locality of the correction, and would persist for any interaction with a nonzero matrix element in this particular mismatch of degenerate free charges. It is a statement on the common oscillator domain through the used order; no assertion about every possible exact nonperturbative charge or continuum limit is intended. A charge constructed by diagonalizing the interacting Hamiltonian need not tend to the free central momentum across these resonant sectors. At low physical momenta under refinement these zone-scale states are not fixed finite-energy scattering states, so the result is not a continuum Lorentz violation claim.

24 direct two-mode Fock matrix controls verify the full-model matrix element (all contributing monomials must occupy exactly these four factors; other vacuum modes cannot contribute to this off-diagonal transition). For L=8,a=1,m=.2, omega=1.4282856857, the matrix element is .04595588235, and the first-order Ward residual .18382352941. This is a sharper obstruction than a mere free-source mismatch: correcting the charge perturbatively fails even with arbitrary nonlocal operator freedom in this interacting comparator. A fully dynamical geometry that can carry compensating momentum, or a different microscopic interaction/charge algebra with no such resonant mismatch, is now a concrete target.

## 5. Replay

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. The JSON records 108 free Ward controls on d=1..3 periodic lattices (maximum residual 3.98e−13), 108 linear metric-source gauge-variation controls (7.28e−12), 324 normal-normal bracket controls on three onsite quartic weights (9.10e−13), 186 plane-wave current checks, 12 onsite obstruction cases, 27 modular derivative reconstructions, 32 polynomial rank certificates, and 24 Umklapp matrix checks. The exact rank certificate uses integer coefficient elimination over a prime; ordinary floating residuals are numerical checks of the analytic derivations. Neither a supplied flat regulator nor a vacuum memory record derives the actual gravitational coupling or full TOE.
