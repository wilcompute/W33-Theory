# A transverse pole without a trap: dilute unbound reciprocal charges

The preceding localized-matter result used a position-dependent dipole phase for a charge in a bounded contractible trap, controlling a soft oscillator through a small commutator. It could not take the trap diameter comparable to the entire spatial volume. Here we remove localization by a different exact argument: split a single low Fourier oscillator off in its angle coordinate, keep every other oscillator in its electric momentum representation, and use a **sign-free hybrid diamagnetic comparison**. This gives a nonperturbative soft oscillator occupation and magnetic spectral-width bound for unconfined distinguishable mobile charges on growing open cubic boxes. We transfer the bound to the finite nonlinear compact-record model in a conservative polynomial scaling. This advances the explicit unbound-charge direction, but is not a fixed-finite-coupling proof or a finite-density fermion plasma result.

Positivity and diamagnetic comparisons are well-established ideas in Pauli–Fierz theory, including the energy comparison via functional integral in [Hiroshima, Representations of Pauli–Fierz type models](https://www2.math.kyushu-u.ac.jp/~hiroshima/ozawa.pdf). Our argument is a direct elementary modulus inequality for the actual lattice Peierls translations in a partially Fourier-transformed representation, not a claimed new general diamagnetic theorem.

## 1. Open box, no trap, exact reciprocal integer charge motion

Take the ordinary open cubic box with L³ vertices, all nearest edges and square plaquettes. It is a contractible cubical complex; H_1=H²=0 over integers. Thus every integer cycle is an integer face boundary Lambda=im_Z F, where F is the oriented edge/face incidence; B F=0 for vertex-edge incidence B. There are no toroidal winding conditions, magnetic periods, or chart seams to confound unbounded charge motion across the full box.

Consider n_c mobile distinguishable charges (alternatively bosonic particles with sign-free hopping is admissible with a row-degree bound), with bounded physical magnitudes q_a and a neutral compensating source arrangement. For each configuration of their positions choose integer reference flows e_v with the total source divergence. Each oriented matter hop of charge integer Q_a translates the crossed electric link by exactly ±Q_a. It changes the source divergence by exactly the corresponding difference of vertex charges. Different reference paths differ by integer cycles; since the box is contractible these all lie in Lambda. Thus all nearest-neighbor matter motion across the **entire** box is compatible with the integer Gauss-constrained Hamiltonian, not restricted to a small trap. There are no imposed fermion CAR signs or complex external background phases. Arbitrary real diagonal matter interactions or source potentials may be included, with the energy bounds stated below.

Use the same positive electric and magnetic loop Hamiltonian

    H_C = U/(2S)||e||² + KS Σ_p [I−(T_p+T_p†)/2]
          + V_matter − Σ_hops h_a (source-changing shift + adjoint).

The hard local record cutoff |e_l|<=R is Dirichlet compression. For h_a bounded, its matter hopping operator has norm at most 6 Σ_a h_a (uniform in volume per finite particle), including finite contractions. A charge Q_a/sqrt(S)->q_a yields the exact local Peierls phase exp(i q_a y_l) in the rescaled transverse chart, as in the previous packet. Here all site coordinates are allowed and no external matter localization assumption is made. A source-configuration constant C_v is its optimum longitudinal Coulomb cost; using reference paths of length O(L) per charge bounds it by O(n_c² L) at bounded q_a. This is O(L³) even for n_c=o(L). Additional diagonal potentials can be arbitrary for the Gaussian theorem; for transfer to compact finite records assume, after an irrelevant constant shift, they are nonnegative and bounded by O(L³). Their use is not required to localize matter.

The noncompact Gaussian comparison is

    H_G = U||P||²/2 + K||F^T y||²/2
          + C_v + V_matter(v)
          − Σ_(allowed a,l) h_a (|v'><v| exp(i q_a y_l)+h.c.).

The coupling is genuinely reciprocal, since the same Hamiltonian changes the matter position and acts on the quantized transverse field. All other transverse modes remain included below.

## 2. Select the soft transverse standing wave on an open box

The path graph with L vertices j=0,...,L−1 has normalized first nonconstant vertex eigenvector

    v(j)=sqrt(2/L) cos[π(j+1/2)/L],
    λ_p=4 sin²(π/(2L)).

Its normalized edge gradient is d(j)=(v(j)−v(j+1))/sqrt(λ_p), j=0,...,L−2, with ||d||=1 and sup |d|<=sqrt(2/L). On the three-dimensional product box, form three edge product modes with d along one edge direction and v on the other two coordinates. Each unit edge-direction mode has divergence √λ_p times the common vertex product. Thus any unit three-vector polarization e with sum e_i=0 gives a normalized divergence-free edge mode u. There are two orthogonal real polarizations, e.g. (1,−1,0)/√2 and (1,1,−2)/√6. The cubical product Hodge identity gives (B^T B+F F^T)u=3 λ_p u, so

    F F^T u=λ u,  λ=12 sin²(π/(2L)),
    ||u||_∞<=sqrt(8/N),  N=L³.

This is the open-box standing wave corresponding to wavevector components (π/L,π/L,π/L). Its frequency is ω=sqrt(UK λ)=Θ(1/L), and Lω->π sqrt(3UK). It is deliberately not called the very lowest box mode; it has **two** clean transverse polarizations, a useful common-speed test. Our proof works for any normalized soft transverse mode of wavelength order L and sup amplitude O(N^-1/2), not just these product modes.

## 3. Exact hybrid diamagnetism isolates the soft oscillator without localization

Select one soft coordinate A=u·y and its conjugate P_A. Represent A in ordinary real coordinate space; Fourier transform every **other** oscillator to its electric momentum representation. The transverse free Hamiltonian is exactly an orthogonal sum, so

    H_G = H_soft+H_rest(A),  H_soft= U P_A²/2+Kλ A²/2.

For a fixed A, each charged matter transfer in H_rest(A) shifts the remaining electric coordinates by a real vector, and multiplies the shift by exp(i q_a u_l A) with unit modulus; all hopping strengths remain −h_a. In the electric representation of the remaining oscillators, their kinetic terms are ordinary positive definite gradient forms with real coefficients and their electric potentials are real multiplication. Thus replacing every configuration-component wavefunction by its modulus cannot increase the A=0 form; the gradient inequality and elementary real-part bound

    Re[ exp(i phase) ψ̃*(p) ψ(p+s) ] <= |ψ̃(p)| |ψ(p+s)|

give, for every fixed A and any vector,

    <ψ,H_rest(A)ψ> >= <|ψ|,H_rest(0)|ψ|>
                    >= E_rest(0)||ψ||².

This does not compare two arbitrary magnetic backgrounds; the positivity of the **A=0 electric-shift** representation is the key. If fermion exchange signs, frustrated link phases, or other positivity-breaking interactions are present, the last inequality no longer follows by this route. The argument retains the reciprocal matter interaction with all other modes exactly.

Consequently the full interacting operator satisfies the form inequality

    H_G >= H_soft + E_rest(0).

A matching upper ground-energy trial uses the soft harmonic vacuum times any ground vector of H_rest(0). Let

    D_A = sup_A || ∂²_A H_rest(A) ||
        <= max_configuration Σ_allowed hops h_a q_a² |u_l|²
        <= 48 Σ_a h_a q_a² / N.

The first bound is the row-sum estimate for the twice differentiated hopping; all other terms have zero derivative with respect to A. Taylor's theorem with uniform second-derivative norm, and the even soft vacuum, kill the linear term regardless of its expectation in the rest ground. Since its variance is U/(2ω),

    E_rest(0)+ω/2 <= E_G <= E_rest(0)+ω/2 + D_A U/(4ω).

Define epsilon=D_A/(Kλ)=O(n_c/L) at bounded hopping and physical charge. Writing b for the soft annihilation operator, H_soft=ω(b† b+1/2), gives a particularly simple **all-state** low-energy bound:

    <ψ,b† b ψ> <= epsilon/4 + η/ω

for every normalized state of full energy at most E_G+η. No assumption of a spectral gap for the charged matter, no small hopping or small physical charge, no localization or dipole approximation, and no truncation of hard transverse oscillators is made. This is stronger in scope and simpler than the prior bounded-trap commutator argument. At fixed finite charge number epsilon tends to zero as volume grows. It even permits n_c=o(L) under the uniform row bound, though this is dilute and not finite density.

## 4. Sharp magnetic pole and sum-rule cross-check

Let f be the real normalized face right singular vector for u: Ff=√λ u. The harmonic magnetic probe M=√λ A creates oscillator quadrature m_0(b+b†), with

    m_0²=ω/(2K).

For an arbitrary exact interacting ground Ω the above occupation bound supplies ||b Ω||²<=epsilon/4. Because the matter hopping and all other terms depending on A commute with A,

    [H_G,M]−ω M = −2ω m_0 b.

This is exact even though H_G contains all reciprocal Peierls couplings. Thus

    ||M Ω||² = m_0² [1+O(sqrt(epsilon))],
    ||(H_G−E_G−ω)M Ω||² <= m_0² ω² epsilon.

The first relation follows from ||b†Ω||²=1+||bΩ||² and the triangle inequality; the second from the commutator. The full normalized probe spectral measure therefore has RMS deviation about ω bounded by O(ω sqrt(epsilon)). Equivalently, any relative frequency window of width r around ω captures at least 1−O(epsilon/r²) of its weight. The nonzero normalized residue and scaled frequency pole follow even if the many-body spectrum has additional soft matter excitations or a continuum-like sequence near ω.

A second independent proof in spectral moments is useful for connection to prior photon sum rules. In the full electric representation, a constant external force −s A is removed by translating A by s/(Kλ), leaving constant Peierls phases on hopping shifts. Their modulus inequality gives

    inf spec(H_G−sA) >= E_G−s²/(2Kλ).

The usual variational resolvent/spectral argument then gives m_(−1)(A)<=1/(2Kλ) (use the ground-state perturbation trial with the inverse restricted to a finite positive spectral interval and pass monotonically to the limit; the same inequality forbids a ground-state projection of A in a real ground). The exact double commutator gives m_1(A)=U/2. Because [H_G,A]=−i U P_A, the third moment is m_3(A)=U² m_1(P_A)<=U²(Kλ+D_A)/2, since [P_A,[H_G,P_A]]=Kλ+∂²_A H_rest. For energy-weighted spectral probability ν_j=ω_j |A_(j0)|²/m_1 and Z=(ω_j/ω)² we obtain

    E_ν Z <= 1+epsilon,  E_ν Z^(-1)<=1,
    E_ν [(Z−1)²/Z] <= epsilon.

For any δ in (0,1), ν(|Z−1|>=δ)<=epsilon(1+δ)/δ². Ordinary magnetic spectral weight also concentrates: E_ν Z^(-1/2) lies between (1+epsilon)^(-1/2) and 1 by Jensen and Cauchy-Schwarz, which fixes its total leading residue. The occupation route in Section 3 avoids any differentiability or nondegeneracy hypothesis; this spectral-moment alternative clarifies why the static susceptibility and first/third moment jointly force the pole, in contrast to the earlier recoil sum rule alone.

## 5. Transfer to interacting nonlinear compact finite records along a conservative polynomial scaling

We now retain **all** compact cosine nonlinearities in the finite record Hamiltonians, rather than switch to the Gaussian model at fixed L. We use the stronger polynomial powers already developed in the localized extension, with a much simpler interacting-ground comparison:

    S=L^32,    R=ceil(L^76),    δ=L^(-8),
    Q_a=nearest integer to q_a sqrt(S).

These sufficient exponents are not optimized or computationally practical. They establish a controlled polynomial joint weak-compactness limit, not fixed compact coupling. For any fixed finite number of mobile charges (and the extension n_c=o(L) below), the full trap-free joint Hamiltonian has positive field form after a bounded hopping shift, and low ground energy O(N). If no trap is inserted, the source paths of length O(L) and matter position dimension may grow with the box; the localization estimates do not depend on matter-space dimension.

### A. Contractible compact chart and ground comparison

Fourier transform the actual integer cycle lattice Lambda in every source-configuration sector. Principal face angles b=wrap(F^T a) with ||b||<δ have integer wraps k with integer cube coboundary zero: each cube has six faces, and sqrt(6)||b||<2π. Since the open box is contractible, every closed integer 2-cochain is an integer coboundary. Subtracting its legitimate angle period lifts this entire region to a unique Euclidean chart in im_R F. No global harmonic or flux-period assumption is needed on this contractible box. Outside this shrinkage region the Hamiltonian still allows all magnetic wraps. The local source-twist phase removes the source twist and maps the exact reciprocal matter hopping to exp(i q_a y_l), y=sqrt(S)a; all such multiplication phases commute with the scalar angle cutoffs.

Use χ_cut,ζ_cut with χ²+ζ²=1 supported inside/outside the principal magnetic chart as before. Their gradients in physical y coordinates are O(1/(sqrt(S)δ)) uniformly from ||F||<=√12. The prior IMS argument gives angle norm loss O(N/(Sδ²)) and ground energy-form error O(Nδ²+N²/(Sδ²)+1/(Sδ²)). Applying a radial electric cutoff to the low infinite rotor form loses norm O(SN/R²); its energy normalization error is O(SN²/R²). Plaquette shifts have norm O(1); charge hops shift a link by O(sqrt(S)), so the finite electric cutoff adds O(S N/R² + n_c S/R²) form error. This also applies when the matter space grows because hopping norm is O(n_c) and the positive shifted field form controls the electric second moment. With the chosen exponents, N being L³, the total ground comparison error is O(L^-10).

Map the angle-localized hard-cutoff compact ground Ψ to the actual Gaussian Hilbert space, obtaining x. It has

    ||x||²=1−O(L^-13),   <x,(H_G−E_G)x>=O(L^-10).

The complementary compact component has positive shifted energy O(L^-10) from the localized harmonic lower bound and IMS identity. The new all-state occupation bound needs no near-ground spectral projector or gap assumption:

    ||b x||² <= epsilon/4 + O(L^-10)/ω = O(n_c/L)+O(L^-9).

Thus its full soft magnetic quadrature norm tends to m_0 and its Gaussian soft commutator defect at frequency ω is O(m_0 ω sqrt(n_c/L)).

### B. Compare the exact compact sine and commutator, including hard boundaries

Use the actual gauge-invariant sine probe M=√S f·sin b, with its Dirichlet compression M_R. On the chart M differs from M_h by O(δ²√N) in norm on x, by the magnetic potential form bound. Its exact derivatives are

    ∇_y M=F diag(cos b) f,
    ||∇_y M−Ff||<=C δ²  (on chart),
    ||∇_y M||<=C everywhere,
    Δ_y M=−4M/S.

The factor 4 is the squared length of each ordinary plaquette boundary. All hopping matrix entries and magnetic potentials are multiplication operators, so commute with this scalar probe. Its kinetic commutator is −U(∇M·D_y+(Δ M)/2), including the sector covariant derivative. Inside the chart its discrepancy from the Gaussian commutator is O(δ²√N) plus the small cutoff derivative O(1/(sqrt(S)δ)). Outside the chart, the complement form bound controls the covariant gradient norm and the probe norm by O(L^-5), using ||sin b||²<=2Σ(1−cos b). Thus the interaction does not introduce another large term in the magnetic commutator.

The boundary correction for a hard electric cutoff follows from the actual ground's positive electric moment: its norm within O(Q_max+1) of any omitted transition boundary is O(sqrt(SN)/R). Off-diagonal Hamiltonian norm ≤C S N+C n_c and probe norm ≤C sqrt(S N). Only off-diagonal terms cross the cutoff, so comparing [H_R,M_R] on Ψ to P_R[H_C,M]Ψ yields error bounded by C S²N²/R=O(L^-6). The probe itself loses at most O(SN/R) in norm on compression. These are conservative uniform operator estimates, not assumed exact translation across hard electric boundaries.

Consequently, for any fixed finite positive number of mobile charges,

    ||M_R Ψ||² = [ω/(2K)] [1+O(sqrt(n_c/L))],
    ||(H_R−E_R−ω) M_R Ψ|| = O(m_0 ω sqrt(n_c/L)),

up to the smaller polynomial localization errors given explicitly above. The result follows by the exact finite-ground identity [H_R,M_R]Ψ and the just-derived Gaussian occupation estimate, rather than identifying a many-body eigenstate by perturbing an isolated free photon shell. It remains valid at n_c=o(L) with the stated bounded charge/hopping and pair-reference-flow bounds. No finite-density assumption or matter gap enters.

The actual finite compact magnetic spectral measure thus has relative RMS width O(sqrt(n_c/L)), and for any fixed finite n_c it converges on the wavelength-scaled frequency axis:

    L Σ_j |<Ψ_j,M_R Ψ>|² δ_(L(E_j−E_R))
        -> (π sqrt(3 U/K)/2) δ_(π sqrt(3 UK)).

Both open-box transverse polarizations n=(1,1,1) obey this result, giving the same field wave speed sqrt(UK). In this precise dilute sign-free setting, **no bounded trap is needed** for the mobile matter. The charge hopping h and reciprocal physical charge q_a remain nonzero throughout the weak-compactness scaling.

## 6. Explicit boundaries

The proof of the hybrid ground lower bound requires that all remaining field/matter shifts have nonpositive real off-diagonal hopping at zero selected soft-coordinate value in the electric representation. Exchange signs in a general fermionic many-body problem or arbitrary fixed magnetic flux backgrounds can make the modulus argument compare to a *different* Hamiltonian. A single fermion (no exchange signs) or distinguishable sign-free charges are covered; a general finite-density plasma with fermionic statistics is not. The sufficient charge count n_c=o(L) is much smaller than fixed nonzero spatial density; it is not claimed necessary. The previous dipole-polariton example shows that at extensive density collective response can renormalize the photon speed. The matter kinetic coefficient h remains free, so equal relativistic matter and photon cones are also not derived. The large polynomial record scaling changes the bare compact coupling U/(KS²)→0. In particular field cosine fluctuations at fixed S need not be confined to the shrinking magnetic chart, and this argument does not prove a sharp fixed-coupling compact Coulomb pole.

## 7. Executable controls

Replay `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python unboundpole.py > unboundpole.json` (NumPy/SciPy). The actual open cube product mode is constructed on all edge coordinates; exact incidence BF=0 and divergence-free/curl eigenvector residuals are checked for both polarizations. The first numerical family includes a charge position on every vertex of a 3D growing box (not a small trap). It couples all reciprocal nearest-neighbor hops to the normalized soft mode, represented by a finite oscillator truncation. This one-mode stress comparator deliberately cancels the static Coulomb potential and supplies the degree diagonal to expose an unpinned near-uniform matter band; arbitrary diagonal potentials are allowed in the analytic theorem. It checks the actual ground soft occupation versus epsilon/4, the full magnetic spectral moment by explicit sparse matrix action, and the normalized participation fraction 1/(N Σ p_v²) near one for delocalized matter. All other photon modes are retained in the proof but not in this finite stress comparator.

At h=1.2,q=2 fixed, the Gaussian mobile control gives the following quantitative comparison:

| L | epsilon | actual soft occupation | epsilon/4 bound | magnetic relative RMS | normalized residue | matter participation fraction |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | .200000 | .000796395 | .0500000 | .0579362 | .949048 | .999573 |
| 6 | .170184 | .000209035 | .0425460 | .0292945 | .974332 | .999777 |
| 12 | .101567 | .0000596097 | .0253916 | .0155428 | .987001 | .999799 |
| 16 | .0782597 | .0000354643 | .0195649 | .0119692 | .990203 | .999801 |

The numeric ground energy excess above the uncoupled soft vacuum at L=16 is .00170024, below the exact upper bound .00664310. Near-unit participation fraction is an explicit delocalization result in this supplied matter-band comparator, not extrapolation from a localization analysis.

The second numerical family uses the actual nonlinear compact open cube with all plaquettes, every charge position and every permitted nearest-neighbor Gauss-preserving link shift. It also explicitly cancels the graph-Coulomb source diagonal and adds the matter degree diagonal to avoid imposed binding. Full magnetic moments are measured with the exact finite plaquette sine operators rather than inferred from selected low levels. This is a small graph model with freely available cube positions, not a finite-volume execution of the enormous polynomial record powers. Across four compact cube cutoffs the verifier enumerates 508,098 physical source-position/link basis states and 705,435 exact forward charge shifts. At S2,Q1,R4, participation fraction .999999986 and relative magnetic residue .691645 accompany central frequency 2.333862. At S4,Q2,R4 the finite hard cutoff distorts the full mean-square width (1.61463). Increasing the cutoff to R5 reduces that mean-square error to .451357, giving central frequency 2.446881 versus harmonic 2.449490, relative residue .838182 and participation fraction .999999672. This is direct evidence of both untrapped charge transport and a compact probe moving toward the predicted field oscillator; not proof of a sharp photon at the finite model parameters. No finite-coupling physical pole theorem is inferred from those spectra.

## 8. A fixed-compact-coupling bound which survives without a harmonic limit

There is a separate exact finite-record statement not requiring S to grow or any magnetic localization. Let a real normalized transverse profile u be supplied on a connected graph, and apply an external phase t q_a u_l only to the matter hop along l, with the inverse phase on its adjoint. All existing plaquette terms and electric costs are unchanged. Write H_C(t) for this exact compact Hamiltonian on any finite hard-cutoff Gauss sector, where t=0 is sign-free. The ground energy F(t) is minimized at t=0 by entrywise modulus diamagnetism, because all original off-diagonal electric and matter shifts are negative real and inserting unit phases cannot improve their real-part energy. A real H_C(0) ground may be chosen, so its expectation of the first derivative vanishes. As the second derivative norm is uniformly bounded by D_A<=48 Σ_a h_a q_a²/N for the same cubic mode, the trial in this fixed ground gives

    0 <= F(t)−F(0) <= (D_A/2) t²

for every real t, at every finite S and R, with no level-isolation assumption. Hence any existing static curvature of this **matter-only external transverse phase response** lies between zero and D_A. For the wavelength-L mode its ratio to the bare noncompact magnetic stiffness Kλ is O(n_c/L). This is a genuine uniform dilute-charge response control at fixed compact coupling, although it cannot establish the full dynamical photon pole or the pure compact magnetic stiffness itself. The external probe has not changed the magnetic plaquette Hamiltonian; interpreting it as the full electromagnetic response would be incorrect. For the actual finite hard-cutoff cube the verifier additionally tests three nonzero external phase values against this bound.
