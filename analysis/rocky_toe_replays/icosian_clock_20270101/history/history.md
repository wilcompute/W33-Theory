# Three velocity coordinates and two clock references: exact internal Lorentz geometry, common continuum clock and a finite-copy obstruction

Previous work found an exact onsite proper-time response in a one-dimensional Dirac exchange automaton, but also a finite-range higher-dimensional obstruction to continuing that identity over the whole lattice Brillouin zone. This pass takes a different route: the internal directional geometry of a four-component spinor itself provides **two** clock quadratures. Their norm gives proper-time rate in the continuum, independent of the chiral phase. We construct a shared autonomous reference coupling that reads this norm without first measuring or aligning the phase, derive exact relativistic velocity addition from a heralded spinor filter, and expose a fundamental obstruction to replacing the two references by a universally positive finite-copy clock probability.

We also reviewed parallel commit [f3a028783cb…](https://github.com/wilcompute/W33-Theory/commit/f3a028783cb78795980bf9fb4f244f60e79d8396), specifically its response on record counting, induced geometry and clock direction. Its rising motif-mask yields small conditional sign drift while unfiltered inverse generators tie; finite reversible equilibrium has zero currents. The results below likewise distinguish scalar clock rate from oriented clock phase. They give a coherent geometric direction reference, not a claim that an equal-weight history ensemble selects an absolute arrow.

## 1. Exact pure-spinor clock sphere

Let chirality and spin each be a two-state degree of freedom, and choose the five Hermitian anticommuting matrices

    α_i = τ_z ⊗ σ_i,  i=1,2,3,
    β = τ_x ⊗ I,
    γ = τ_y ⊗ I.

Here τ and σ are Pauli matrices in the chirality and spin factors. Units c=1. Define the expectation coordinates of a normalized pure four-component spinor ψ=(φ_+,φ_−):

    v_i = <α_i>,     c_1=<β>,     c_2=<γ>.

The two component spinors φ_± are unnormalized. Put p_±=||φ_±||² and r_±=φ_±†σ φ_±. For a pure spinor |r_±|=p_± and

    r_+·r_- = 2|φ_+†φ_-|² − p_+p_-.

Consequently

    |v|² = |r_+−r_-|² = 1−4|φ_+†φ_-|²,
    c_1+i c_2 = 2 φ_+†φ_-.

The exact universal pure-state identity is

    |v|² + c_1² + c_2² = 1.

Thus a relational proper-rate coordinate is D=|c_1+i c_2|=sqrt(1−|v|²). In a one-dimensional directional model the second clock component can vanish in a real positive-energy gauge, reproducing the earlier single onsite X clock. In three dimensions the two components encode the relative complex overlap of the two spin-bearing directional sectors. A chirality phase rotation leaves v fixed but rotates c_1+i c_2. The magnitude is independent of that reference phase; a fixed single reference generally is not.

The five-coordinate identity is the known second Hopf map S⁷→S⁴ in this choice of Clifford basis (see [Mosseri–Dandoloff](https://arxiv.org/abs/quant-ph/0108137), and [Yang monopole/Hopf connection](https://doi.org/10.1143/PTP.63.303)). Its project-specific interpretation here is three current coordinates plus two independent clock quadratures. For a point n∈S⁴, the projector P(n)=(I+n·Γ)/2 has rank two and obeys P Γ_i P=n_i P. Every unit spinor in this two-dimensional subspace therefore has the same five expectation coordinates. The fibre before removing global phase is S³; projectively it is CP¹. This explicitly identifies invisible internal spin freedom that leaves the clock norm and current unchanged. No identification with spacetime curvature is assumed.

Another exact relationship uses the internal chirality-spin concurrence C=2|det(φ_+,φ_-)| and chirality imbalance χ=p_+−p_-:

    |v|² = χ² + C²,
    D² + χ² + C² = 1.

For a spinless two-direction comparator C=0, retrieving the previous imbalance law. In the four-component model even zero imbalance can give nonzero velocity through chirality-spin entanglement. A maximally internally correlated spinor (|+↑>+|−↓>)/sqrt2 has χ=0, C=1, |v|=1, D=0. This is an algebraic statement about the **internal** tensor decomposition of the Dirac spinor, not a claim about spacelike entanglement. For a normalized boost of a rest spinor with spin polarization s, χ=v·s (helicity component) and C²=|v|²−(v·s)²; fibre states can differ in this internal bookkeeping while sharing the same proper clock rate.

For mixed states the sphere becomes a ball: |v|²+|c|²≤1 by convexity, not equality. An incoherent equal mixture of opposite lightlike currents has mean v=0, c=0. Substituting mean v into sqrt(1−|v|²) gives one, whereas the two coherent clock quadratures both vanish. A mean current cannot in general replace a relational clock distribution in a quantum ensemble.

The replay tests 512 random pure spinors, actual rank-two fibre projectors, fibre states and chiral rotations, and 100 mixed states. Maximum pure-state/overlap/concurrence residual 1.12e−15. The Clifford anticommutators are exact.

## 2. Exact finite-dimensional boost geometry, but not a deterministic quantum boost channel

For direction unit vector n and rapidity η, define the positive operator S=exp(η α·n/2). Normalize its output on a spinor. The norm factor is

    N=||Sψ||²=coshη+sinhη v_∥.

Using the Clifford anticommutation relations gives

    v'_∥=(coshη v_∥+sinhη)/N,
    v'_⊥=v_⊥/N,
    c'_1=c_1/N,  c'_2=c_2/N.

These are exactly the ordinary Lorentz velocity-addition formulas with boost parameter tanhη and sign set by the choice of active boost. In particular D'=D/N and the clock-pair phase remains invariant. The normalization factor has precisely the kinematic redshift needed to transform the internal current sphere. This relation does not supply the dynamical spacetime coordinate transformations or prove that an arbitrary lattice admits all these boosted momentum states.

There is a useful geometric counterpart. Write (c_1,c_2)=D(cosθ,sinθ), D²=1−|v|². The ordinary round metric of S⁴ becomes

    ds²_round = dv² + (v·dv)²/D² + D² dθ².

Restrict to fixed clock phase and rescale by D^(−2):

    ds²_rapidity = dv²/D² +(v·dv)²/D⁴.

This is exactly the positive hyperbolic metric induced on the unit timelike hyperboloid (γ_L,γ_L v) with γ_L=1/D, using Minkowski signature (−,+,+,+). Thus the clock norm is the conformal factor connecting this compact internal sphere slice to ordinary noncompact velocity geometry. The phase circle collapses at |v|=1. This is an exact relational geometry of velocity and internal clock components, not an identification of the round S⁴ with physical spacetime.

A physical finite-dimensional implementation of the normalized filter requires a flag. The Kraus operator K=exp(−|η|/2)S has operator norm one, so it can be implemented as one heralded outcome of a valid quantum instrument. Its probability is

    P_success=exp(−|η|)N.

There is no deterministic CPTP map sending every unknown pure spinor to that normalized filtered state. For example choose one state in the −1 eigenspace of α·n and a second state cosθ|−>+sinθ|+>. Their initial trace distance is sinθ; after η>0 the distance is sin(arctan(exp(η)tanθ)), strictly larger. Contractivity prohibits such a deterministic map. A physical relativistic boost acts on the larger position/momentum Hilbert space; this inside-spinor filter is a conditional operational comparator, not a replacement for that unitary representation.

Noncollinear filters also reproduce genuine Wigner rotation on the internal spin fibre. For two rapidities η_1,η_2 and axes n_1,n_2, write c_i=cosh(η_i/2), s_i=sinh(η_i/2). The left polar decomposition S_2S_1=H R has unitary R acting identically on both chirality sectors. Its spin matrix is the normalization of

    [c_1 c_2+s_1 s_2(n_2·n_1)] I
      + i s_1 s_2 (n_2×n_1)·σ.

The sign of the axis corresponds to the order of active filters. This is obtained directly by multiplying the two Pauli-boost blocks; multiplying the product by R† is Hermitian positive. The actual 256 random boost pairs satisfy both sequential velocity-addition predictions and this polar rotation formula (maximum residuals 2.11e−15 and 1.34e−15), success-probability residual 5.56e−16, conformal metric relative residual 1.26e−13.

## 3. The noncommuting clock fibre and two inequivalent transports

The rank-two projector bundle over the coordinate S⁴ carries the standard Yang-monopole Berry curvature. Define the anti-Hermitian curvature F=P(dP∧dP)P. In the above gamma ordering Γ_1…Γ_5=−I. The Clifford trace gives

    Tr P(dP)^4 = −(1/8) ε_{abcde} n_a dn_b∧dn_c∧dn_d∧dn_e.

The oriented tangent density is −3, hence integral −8π² on the unit S⁴. Using the topological-charge convention ν=−Tr∫(F∧F)/(8π²), ν=+1 (the sign of a mathematically defined second Chern class depends on the convention; magnitude one is the statement). We also evaluate F_12 and F_23 in 64 random tangent frames and obtain a nonzero commutator with Frobenius norm 1/sqrt2. Thus an oriented connection is naturally attached to the clock-current fibre, not merely a scalar histogram. The topology is the established Yang monopole; this reuses it as a concrete transport comparator for the two-clock state geometry.

A subtlety prevents immediately calling this physical spacetime spin transport. On the fixed mass-phase slice let S(v)=cosh(η/2)+sinh(η/2)α_n, F_0=(I,I)^T/sqrt2 the positive rest frame. The Euclidean-normalized frame F(v)=S(v)F_0/sqrt(γ_L) gives Berry connection

    F†dF = i (γ_L−1)/(2γ_L) σ·(n×dn).

On the other hand, the rotation component of the inverse-boost Maurer–Cartan form projected on the rest spin fibre is

    F_0† S⁻¹ dS F_0 = −i (γ_L−1)/2 σ·(n×dn).

The derivation follows by multiplying S dS and S⁻¹ dS; only identity and α_n α_dn terms survive the rest projection, and the identity term in the normalized Berry frame cancels the normalization derivative. These conventions give opposite signs and magnitude ratio γ_L. These are two different reference transports, the latter the rotational component associated with Thomas/Wigner transport; scalar proper-time rate alone does not specify which connection controls matter. We independently checked the local differential formulas at four rapidities with maximum finite-differential residual 2.31e−13. It is a controlled non-Abelian connection, not a derivation of Einstein gravity.

## 4. Exact multidimensional common continuum clock, with arbitrary chiral mass phase

Consider the standard supplied continuum Dirac Hamiltonian in this representation,

    H_c = p·α + m(cosθ β+sinθ γ),
    E = sqrt(|p|²+m²).

Since the five matrices anticommute, P_+=(I+H_c/E)/2 obeys

    P_+ α_i P_+ = (p_i/E) P_+,
    P_+ β P_+ = (m/E) cosθ P_+,
    P_+ γ P_+ = (m/E) sinθ P_+.

Thus across all positive-energy spin states and arbitrary chiral mass phases, the norm of the two internal clock quadratures is exactly m/E=sqrt(1−|p/E|²). A fixed β clock can even be zero for θ=π/2 despite an ordinary nonzero rest-calibrated proper rate. The two-axis reference is insensitive to the differing internal phase convention. In a finite-range lattice the earlier work showed that current and group velocity need not exactly coincide: this paragraph concerns the continuum Dirac Hamiltonian, not a claim that every lattice has exact universal dilation.

One can reconstruct both quadratures with two local Ramsey probes without using a first-order approximation of the readout. Initialize two independent reference qubits in +X. Apply exp(−ig β⊗Z_A) first, then exp(−ig γ⊗Z_B) to the same carrier. The first pulse induces the unconditioned carrier channel cos²g ρ+sin²g βρβ; since β and γ anticommute, the second quadrature's mean is reduced by cos2g. Therefore the actual Y pointer means are

    <Y_A> = sin(2g) c_1,
    <Y_B> = sin(2g) cos(2g) c_2.

The first pointer's marginal is unaffected by later operations on the other systems. At couplings with nonzero denominators, the calibrated ratio recovers c_1,c_2 exactly, hence the norm by convention-independent classical postprocessing. We verify this with 200 random carrier states/couplings, residual 1.14e−15. Ignoring the second-pointer disturbance can give errors above .4. This is estimation from ensembles, not an autonomous single-shot norm Hamiltonian. It motivates a coherent common reference that needs neither prior calibration of θ nor classical adaptive phase alignment.

## 5. A constructive autonomous two-axis reference clock

Supply an internal reference qubit with X_r,Y_r and one reciprocal time-independent coupling

    H_int = g(β ⊗ X_r + γ ⊗ Y_r).

Projecting to the positive-energy carrier gives

    H_eff = E I + g D(cosθ X_r+sinθ Y_r).

Starting the reference in |0_z>, its population transition is sin²(g D t) independently of the unknown mass phase. Equatorial phase rotates the coherence of the pointer but never changes its clock-count probability. This is a genuine coherent reference dynamics, rather than computing a square root by reading two separate mean values.

Even in the **full finite-coupling Hamiltonian** the reference population is exactly phase independent. The transformation exp(−i θ τ_z/2) on the carrier together with exp(−i θ Z_r/2) on the reference rotates their respective β/γ and X/Y pairs by the same angle. It changes the mass orientation but leaves the inner-product coupling invariant. The initial z-reference changes only by a global phase and the reference population observable is unchanged. Thus the time law is shared among all mass phases, within this supplied model. Its ideal proper-rate magnitude is the weak-coupling result; finite coupling introduces backreaction.

We can solve the finite-strength spectrum exactly. In a helicity sector, after gauging θ to zero,

    H = p τ_z + m τ_x + g(τ_x X_r+τ_y Y_r).

Here p is signed helicity momentum. Direct squaring gives

    H²=(E²+2g²)I + 2mg X_r − 2g² τ_z Z_r.

The last two terms anticommute, hence the two positive energies and their negatives are

    E_± = sqrt(p²+(sqrt(m²+g²)±g)²).

At rest E_+−E_−=2g exactly. The normalized moving spectral rate is

    r_g=(E_+−E_−)/(2g)
        = 2 sqrt(m²+g²)/(E_++E_−).

For p≠0,g>0, direct algebra gives r_g>m/E (opposite correction sign to the prior finite 1D onsite Ramsey clock). In fact putting s²=m²+g², comparison of squared rates reduces to the positive inequality
(m²E²+2g²p²)²−m⁴(E⁴+4g²p²)=4g²p⁴(m²+g²)>0.
The small-coupling expansion is

    r_g = (m/E)[1 + g² p⁴/(2m² E⁴) + O(g⁴)].

The bare initialized reference is not generally an exact superposition of only the two positive dressed energies at finite g, so the full population is not asserted to be a perfect sinusoid of r_g; numerical full unitary tests account for that mixing. Across 27 parameter choices and four mass phases apiece, positive/negative spectrum residual≤1.78e−15 and population phase spread≤2.43e−13. Example m=1.3,p=1.4,g=.002: ideal D=.6804510994, exact dressed frequency rate .6804513316, actual reference probability .499999335 at the ideal half-population time. This is a local continuous Hamiltonian clock with no pre/post phase choice or checkerboard schedule; its two-axis coupling and continuum Dirac carrier are supplied.

### Extending the common reference to the exceptional history processor

Replace X_r,Y_r by the normalized rank-spin quadratures A=(E_raise+E_raise†)/R and B=−i(E_raise−E_raise†)/R of the actual history processor from the previous poset/MPS work. We build these matrices directly from the exact history-flow amplitudes, not just an abstract qubit. In the positive-energy carrier subspace the internal clock generator is gD(cosθ A+sinθ B). Rotating by exp(−iθ r) on the history rank register changes its equatorial quadratures by the same angle and leaves rank populations and the initial empty data unchanged. Thus the phase invariance extends to the **full coupled carrier/history Hamiltonian**, including finite g. In the weak-coupling limit the initialized history state follows its original binomial rank clock with slowed rate gD.

We explicitly simulate the actual E6 27-history and the repaired 232-history processors alongside a helicity-resolved carrier with m=.7,p=1.1 (D=.53687549), three mass phases and three coupling choices. At g=.0005, 56-event final completion probability is .9999999632, half-transfer rank probability max error 2.88e−8, and between-phase population discrepancy below 8.66e−13. For E6 final completion .9999999422 and largest half-rank error 4.26e−8. The positive-energy approximation is not required for the exact phase invariance, only for the simple ideal binomial time law. The coupling to a large internal history generator is supplied algebraically; a physical spatially co-moving compiled implementation is still unresolved.

For a protected physical reference, encode its two levels in the prior [[3,1,2]]_3 qutrit code (third level unused), lift both noncommuting X and Y to any surviving two-share decoder, average available pair lifts before losses and retain only the intact pair after a declared loss. We simulate the actual 108-state carrier+encoded-reference Hamiltonian with this noncommuting reference coupling rather than just a phase gate. Across 54 arbitrary located-loss timing and mass-phase controls the full purification agrees with the encoded ideal to max norm residual 3.65e−15. No realistic circuit-level syndrome threshold is claimed; flags and direct supported interactions are supplied.

## 6. Why a single physical velocity qubit does not solve the reference problem

The map that would put an arbitrary Dirac carrier's velocity vector onto one ordinary qubit is

    Φ(ρ)=1/2 (I+Σ Tr(ρ α_i) σ_i).

It is positive on carrier states, because the expectations of anticommuting α_i have norm at most one. But it is not completely positive: restricting to negative chirality gives the universal qubit NOT map ρ↦Tr(ρ)I−ρ (Bloch inversion), whose normalized Choi eigenvalues are (−1/2,1/2,1/2,1/2). This is already a decisive physical-channel obstruction. See [Bužek–Hillery–Werner universal NOT](https://doi.org/10.1103/PhysRevA.60.R2626). Keeping the chirality flag makes the two spin sectors separately accessible, with current recovered as the signed difference of their expectations; silently discarding the flag and treating the output as one positive physical qubit is invalid. The finite-dimensional spinor carries an orientation reference.

There is a stronger no-go for a universally nonnegative finite-copy measurement of the proper-time-squared quantity

    p(ψ)=(1−|<α>|²)/4.

On N≥2 identically prepared pure copies the unique Hermitian operator restriction to the totally symmetric subspace with this expectation is

    Q_N = [I − (1/C(N,2)) Σ_{a<b} Σ_i α_i^(a) α_i^(b)]/4.

Uniqueness follows by expanding the homogeneous degree-(N,N) expectation polynomial in ψ and ψ*: equality on all normalized product vectors extends by homogeneity to all complex vectors, and each symmetric occupation matrix coefficient is uniquely specified. Contributions outside the symmetric occupied subspace cannot fix its positivity.

Decompose the symmetric N-particle space into n_+ and n_- chirality populations. Each sector has maximum-spin representations j_+=n_+/2 and j_−=n_−/2. The collective α operator is 2(J_+−J_−). For total spin K∈{|j_+−j_−|,...,j_++j_−},

    Σ_i (Σ_a α_i^(a))² = 4[2j_+(j_++1)+2j_−(j_−+1)−K(K+1)].

The eigenvalues of Q_N follow exactly by removing the N diagonal Pauli squares (3N). The most negative arises at nearly balanced chirality counts and minimal K:

    min Q_N = −1/[2(N−1)] for even N,
              −1/(2N)    for odd N.

Thus for **every finite N≥2** there is no positive observable implementing exactly this universal quadratic clock probability on arbitrary unknown pure Dirac spinors. This is independent of what physical processing or post-selection label is assigned to it; it is a restriction of the operator polynomial itself (postselected conditional ratios are not covered by this unbiased linear-expectation claim). A single copy cannot represent the nonlinear squared-mean function as a general linear expectation either.

The minimum remains the same on the entire tensor space: for fixed chirality counts, allowing smaller spin representations cannot increase the maximal (J_+−J_−)², hence cannot make a more negative eigenvalue. Also Q_N ≤[1+3/(N−1)]/4 ≤1. Consequently the positive clipped effect Q_N,+ is physically valid and differs from Q_N in operator norm by at most ε_N=−min Q_N. It yields a constructive approximate probability with bias≤ε_N, and corresponding clock-rate estimate 2sqrt(p) has absolute bias bound ≤2sqrt(ε_N)=O(N^−1/2). Relative precision near a null state can still be poor. This is an error bound on this particular approximate effect, not a lower bound asserting every possible biased estimator is optimal. For pure copies one may also use the minimal scalar positive shift and subtract its known offset in classical inference; negative per-shot scores need not be probabilities.

For the null example (|+↑>+|−↓>)/sqrt2, p=0 exactly, yet a two-copy clipped detector yields false probability .125; negative-probability spectral weight was .25 in the signed operator. This explicitly shows why the two quadrature reference, retaining orientation and measuring or autonomously coupling to its phase, is not equivalent to a scalar positive determinant-probability detector. We check all exact symmetric occupation spectra for N=2,...,10 and minimum eigenvalues through N=18 (largest symmetric dimension 1330); all agree with the exact rational angular-momentum formula. The obstruction is analytic for arbitrary finite N.

## 7. Replay and interpretation

Run `OPENBLAS_NUM_THREADS=1 python history.py > history.json` (NumPy/SciPy). The main replay covers exact Clifford identities, 512 Hopf pure-state samples, mixed-state deficits, 256 noncollinear boosts, full Wigner polar rotations, conformal metric, 64 curvature frames, Berry versus boost differential transports, 153 continuum mass-phase cases, 200 sequential two-quadrature Ramsey probes, 27 finite autonomous-clock settings each at four mass phases, 54 protected loss-time controls, actual E6/232 two-axis history processor evolutions, and exact finite-copy spectral checks. All tests passed.

The strongest unified result is the combination of (i) a pure internal geometric clock norm D from two phase references and three currents, (ii) its exact conditional Lorentz boost law and hyperbolic velocity metric, (iii) an actual phase-independent coupled reference/Hopf-history clock in the three-dimensional continuum, and (iv) rigorous quantum-channel and finite-copy positivity obstructions showing why simpler single scalar clocks fail.

The Dirac matrices, supplied continuum Hamiltonian, two-axis internal clock coupling and protected-history generator remain modeling assumptions. Uniform lattice continuum emergence beyond earlier obstructions, coupling of the clock phase to a dynamical Higgs or geometric field, physical spinor boost transport in the full momentum Hilbert space, universal coupling to gravity, and initial orientation selection are unresolved. Neither the Yang-monopole connection nor the conformal velocity sphere is identified with physical Einstein curvature. This is an exact operational shared-clock construction within its specified dynamics, not a completed TOE.
