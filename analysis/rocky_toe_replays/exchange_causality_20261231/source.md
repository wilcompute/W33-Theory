# Recoil geometry for a calibrated sine-momentum source: exact reciprocity, noncompact charge rank, and a locality barrier

The previous pass established that a scalar's fixed central-difference momentum is exactly the integrated local energy flux, and that even a nonlocal analytic perturbative correction to that charge fails when an onsite quartic connects degenerate Umklapp states at ±pi/2. We now give a reciprocal compensating geometry-coordinate model that absorbs this exact sine-momentum difference, not merely the crystal momentum modulo a reciprocal lattice vector. The construction is positive-energy and works for all finite scalar states in the classical comparator; its quantum form is exact under the stated canonical oscillator and recoil variables. The coupling is quasi-local in physical space on bounded coordinate sets, NOT strictly finite-range. A stronger general obstruction explains why adding ordinary dispersive fields does not solve that locality problem by itself.

Related primary research: [Matveev, Andreev and Pustilnik, arXiv:1004.0375](https://arxiv.org/abs/1004.0375), illustrates Umklapp relaxation of phonon quasimomentum. Quasimomentum and actual mechanical momentum should not be identified without a supplied lattice embedding; see also [arXiv:1812.06577](https://arxiv.org/abs/1812.06577). Our conserved quantity is deliberately the previous Ward-calibrated lattice **sine** momentum, not an assertion that crystal momentum transfer in real materials equals that quantity. Repo searches for Umklapp rotor momentum returned no matching files; the immediately preceding source pass contains the fixed-charge and undressed perturbative obstructions.

## 1. A noncompact recoil coordinate restores conservation exactly

On a periodic ring of L sites, spacing a, let D=(T−T^{-1})/(2a) be the real central difference, T the forward shift. The nearest-neighbor quadratic scalar H0 and its momentum P0=−p^T Dq commute, as their translation-invariant quadratic forms commute with D. Introduce one real coordinate X and canonical conjugate Π, [X,Π]=i. X has dimensions of length in the comparison. For arbitrary matter potential V, in particular V=Σ q_j⁴/4, define

    H = H0 + Π²/(2I) + g W(X) V W(X)†,
    W(X) = exp(−i X P0),      C = Π+P0.

Then

    H_int'(X) = −i[P0,H_int(X)],
    [Π,H_int] = −[P0,H_int],

so [C,H]=0 exactly. Equivalently W† C W=Π, and W† H W=H0+gV+(Π−P0)²/(2I). Thus Fourier transformation of the recoil coordinate gives a direct integral of fixed-total-charge matter Hamiltonians

    H_c = H0+gV+(c−P0)²/(2I).

For positive I,g and positive H0,V, the last expression is nonnegative; its densely defined positive quadratic form gives a Friedrichs Hamiltonian in each finite-lattice oscillator sector. The conserved generator Π in the transformed representation is an ordinary direct-integral label. The original charge is therefore a genuine conserved combined quantity, not a change of the matter operator intended to evade the previous perturbative theorem.

Classically the potential is explicitly g Σ_j[(exp(XD)q)_j]^4/4. Its X force −∂_X H_int exactly opposes the matter central momentum derivative. This provides actual two-way backreaction with positive inertia. The exchange does not make matter momentum conserved separately.

## 2. Distributed recoil coordinates and local geometry elasticity

The preceding result does not require a rigid global geometry coordinate. Supply independent pairs X_j,Π_j at each physical vertex with nearest-neighbor geometry stiffness gamma>0:

    H_geo = Σ Π_j²/(2I) + gamma/2 Σ_j(X_(j+1)−X_j)²,
    H_int = g/4 Σ_j u_j⁴,     u_j=(exp(X_j D) q)_j,
    C = P0+Σ Π_j.

The geometry spring is invariant under simultaneous shifts of all X. Each dressed matter term separately obeys the same compensator identity with its corresponding Π_j, so the conserved combined C is exact. Explicit equations:

    qdot=p,
    pdot=−Kq−g R(X)^T u³,
    Xdot_j=Π_j/I,
    Πdot_j=−gamma (2X_j−X_(j+1)−X_(j−1))−g u_j³ (R(X)Dq)_j,

where K is the original positive scalar stiffness and R(X)_{jk}=(exp(X_j D))_{jk}. Local geometry moves independently; the geometry force uses the local X_j and its neighbors, with a matter smearing determined by that X_j. Numerical full interacting classical dynamics tests combined charge and energy, including nonuniform geometry motion. This is a supplied coordinate spring/compensator, not the derivation of a dynamical metric, covariant symmetric gravity source, or the nonlinear gravitational constraint algebra. Conservation of C and H is global; it is not yet the local staggered symmetric stress Ward identity in the coupled model.

## 3. Exact locality cost and controlled finite-range approximation

The conjugated q field is not supported at a single site. Since D=(T−T^{-1})/(2a), the Bessel generating function gives

    exp(XD) = Σ_(n in Z) J_n(X/a) T^n

with coefficients aliased modulo L on a finite ring. For finite X these coefficients have rapidly decaying tails in distance, but infinite support on the infinite ring for X≠0. In particular if this were a Laurent polynomial in T, its analytic continuation exp[(X/(2a))(z−z⁻¹)] could not have the actual essential singularities at z=0,infinity. Hence the exact dressing is not strictly finite-range.

An explicit finite-range replacement is the Taylor polynomial S_R(X)=Σ_(r=0)^R X^r D^r/r!, with operator error

    ||exp(XD)−S_R(X)|| ≤ exp(|X|/a)(|X|/a)^(R+1)/(R+1)!,

using ||D||≤1/a. This bound is uniform in volume for bounded X, but not uniform in unbounded recoil coordinate. It controls the ℓ² smearing of q, not the operator norm of the unbounded oscillator q itself. The approximate dressed interaction has finite range R per row; its exact charge violation can also be calculated, because

    D S_R(X)−∂_X S_R(X)=X^R D^(R+1)/R!.

For the distributed quartic with u_j=(S_R(X_j)q)_j this gives

    Cdot = g Σ_j u_j³ [X_j^R D^(R+1)q/R!]_j.

Consequently

    |Cdot| ≤ g ||q||₂ Σ_j |u_j|³ |X_j|^R/(a^(R+1)R!).

This is a quantified approximation, not strict exact locality. Numerical Bessel kernel comparisons and truncation residual controls verify both identities. The compensator thus trades the previous impossibility of a corrected matter-only charge for an actual reciprocal, quasi-local geometry model and an explicit locality budget.

### Why supplying another ordinary dispersive field cannot repair exact finite-range polynomial locality

Generalize the previous fixed P0 theorem. Suppose several fields, including geometry fields, transform independently under a translation generator, each Fourier variable having an analytic periodic charge symbol λ_s(k). Assume the vertex in these variables is a trigonometric polynomial (or analytic) after momentum elimination. For any n>=3 nonzero interaction vertex involving selected species s_1,...,s_n, exact conservation requires

    V(k_1,...,k_n) [Σ_i λ_(s_i)(k_i)] = 0,     k_n=−Σ_(i<n)k_i.

By analyticity, unless the vertex vanishes identically the charge sum must vanish identically. Taking mixed derivatives with respect to different independent k_i,k_j forces the full Hessian of λ_(s_n) to vanish. Periodicity then forces λ_(s_n) constant. Differentiating with respect to each k_i implies each other participating charge symbol is also constant. Thus no finite-range polynomial interacting vertex of degree≥3 can involve an ordinary independent additive sine-momentum field under this charge law, even if other participating species have different analytic dispersive charge symbols. Opposite charges for conjugate fields are included by letting them count as separate signed species. This is a fixed linear-additive charge theorem; it excludes neither nonlinear mixing of transformation variables, nonanalytic Fourier vertices from nonlocal band projection, extended constraints, nor a dynamical embedding with a fundamentally different generator. Quadratic bilinear mixing between matching opposite charge symbols remains possible, but does not give the needed local nonlinear reciprocal interaction.

The noncompact compensator deliberately violates the hypothesis of a strictly finite-range polynomial vertex and transforms X by translation, not an additional Fourier-linear dispersive charge. Its exact conservation is consistent with both no-go theorems.

## 4. Umklapp recoil in the exact fixed-C Hamiltonian

For a ring L divisible by four, the two states |+>=|2_(ka=pi/2)> and |−>=|2_(ka=−pi/2)> have equal scalar free energy 2 omega, omega²=m²+2/a², but P0 eigenvalues +2/a and −2/a. The quartic matrix element remains g 3/(4 omega²L) as before. In the fixed c representation the geometry recoils from Π=c−2/a to Π=c+2/a. Thus the **exact charge transfer is 4/a** regardless of geometry inertia or scalar quartic coefficient.

* If geometry starts at rest c=2/a, its energy rises by 8/(Ia²), detuning the formerly degenerate matter pair.
* If geometry starts with Π=−2/a, c=0, it can reverse to +2/a with the same recoil energy. The pair stays resonant, and matter momentum can transfer completely in the two-state projected comparator.

For equal diagonal matter self-energies and two-state off-diagonal coupling t, maximum transition probability is 4|t|²/(Δ²+4|t|²), Δ=[(c+2/a)²−(c−2/a)²]/(2I)=4c/(Ia), at time pi/sqrt(Δ²+4|t|²). The two-state calculation is explicitly a supplied projection, not an exact invariant two-state subspace of the interacting complete many-mode quartic model. The fixed-C Hamiltonian itself is exact. 16 two-state checks verify the detuning formula and opposite recoil. Full classical dynamics tests the unprojected quartic.

## 5. A compact-rank obstruction to storing the exact recoil

The geometry coordinate cannot generally be a single periodic variable. Period A would demand every allowed matter transition ΔP obey exp(i A ΔP)=1. Already at L=8, the transition (ka=pi/4,3pi/4) to its negatives has ΔP=2sqrt(2)/a, while ±pi/2 pair transfer is 4/a. Their ratio is irrational. Both quartic matrix elements are nonzero, so no finite A works.

A stronger exact rank theorem applies to L=2^s, s>=2. Take j=1,...,L/4, ka=2pi j/L, and incoming phonon momenta k,pi/a−k to the negatives. Incoming and outgoing total crystal momentum differ by 2pi/a, so these are ordinary allowed Umklapp vertices for the translation-invariant scalar quartic. Their sine charge transfers are

    ΔP_j = (4/a) sin(2pi j/L).

For j<L/4 the four modes are distinct; with ω_1,ω_2 the two positive free frequencies, the matrix element is 3/(2 ω_1 ω_2 L). The coincident pi/2 pair gives the earlier 3/(4ω² L). All are nonzero. Direct mode Fock checks include both cases.

The L/4 real sine values are rationally independent. Proof: let ζ be the primitive Lth root with minimal polynomial x^(L/2)+1. Multiply a putative rational linear relation among the sines by 2i; the numerator for index j becomes

    ζ^j−ζ^(−j) = ζ^j+ζ^(L/2−j).

The two basis exponents for j<L/4 are distinct from those for every other j, while j=L/4 gives twice a single basis vector. All exponents lie below L/2, so the cyclotomic basis is independent. The charge transfers therefore generate an additive subgroup of rational rank L/4. (For L=4 it has rank one.)

Suppose a compact M-torus recoil geometry has momentum charge Σ_r α_r n_r for integer n_r and fixed real α_r. To preserve exact total C and admit every above Umklapp transition, each ΔP_j must be an integer combination of these α_r. Their rational span has dimension at most M. Necessarily

    M >= L/4.

The lower bound grows without limit along these refinements. This is not a general impossibility of encoding charge in compact quantum geometry with non-additive generators; it is a rank bound for a fixed collection of ordinary compact rotors with additive momenta. A noncompact coordinate avoids the bound because its conjugate charge spectrum is continuous. Conversely, a size-dependent collection of compact angle coordinates for all independent sine basis charges can in principle absorb the corresponding transfers, but diagonalizing matter into those momentum charges is already nonlocal, and no local microscopic implementation follows.

The cyclotomic coefficient Gram matrix is diagonal with entries 2,...,2,4, providing exact rank certificates through L=512 (rank 128). This gives a distinctive connection to the previous noncompact winding-record route: the need for an unrestricted coherent charge store arises independently from nonlinear momentum exchange, not merely from a convenient choice of gravitational phase-space chart.

## 6. Replay and boundaries

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. Results contain 12 full reciprocal scalar+single-coordinate ODE runs; three full distributed recoil geometry ODE runs; 15 finite-range charge-residual controls; 60 kernel/truncation controls; eight exact cyclotomic ranks L=4,...,512; eight distinct/coincident quartic matrix-element controls; 16 two-state recoil controls. Numeric ODE errors check the exact analytic conservation law but do not prove continuum or hardware behavior.

The exact compensated charge and force are significant constructive steps; the required noncompact coordinate, its inertia, geometry springs and Bessel-dressed interaction are supplied, exact coupling is quasi-local rather than finite range, and the full interacting symmetric gravitational stress tensor is not obtained. No Newton coefficient or empirical particle scattering prediction is derived. A promising next test is deriving the dressing from a genuinely local extended configuration space or dynamical mesh with a different translation generator whose conserved physical stress can be calibrated against modular vacuum currents.
