# Polynomial joint compact-photon limit: a sharp transverse pole from finite records

The preceding compact correction-force packet established a volume-controlled Coulomb/recoil energy law and an exact mean recoil sum rule. The latter survived even when the magnetic Hamiltonian was switched off, so cannot itself establish a photon. Here we address the genuinely compact transverse spectral problem, rather than merely extrapolating the oscillator dispersion or the recoil sum rule. We prove a joint increasing-volume/strong-mixer scaling theorem for the nonlinear cosine Hamiltonian and a physically gauge-invariant magnetic sine observable, including a nonzero normalized spectral residue. This is a controlled **weak-compactness scaling**, not a proof of a photon at one fixed finite compact coupling, an interacting charged continuum, or the origin of the supplied graph and couplings.

Let L>=4 denote the cubic periodic spatial side, N=L³, and F=∂2 the exact oriented plaquette-to-edge incidence; B=∂1. The compatibility BF=0 is exact. The neutral integer electric configurations have Be=0. Since the plaquette updates preserve three independent integer electric winding records, take their zero-winding sector

    Lambda = im_Z F = {integer cycles with zero winding}.

Equality follows from H_1(T³;Z)=Z³. The Euclidean span V=im_R F has dimension 2N−2. We keep the winding sectors separate, not identify them with transverse propagating photons. All magnetic terms below are exact loop translations on Lambda. The infinite integer rotor Hamiltonian is

    H(S) = (U/(2S))||e||² + KS Σ_p [I−(T_p+T_p†)/2],

where U,K>0 are fixed coefficients, T_p translates by oriented face boundary F_p. For finite records, restrict every oriented link e_l to [-R,R] and use Dirichlet compression (blocked translations have zero off-diagonal entry and keep the diagonal plaquette cost). Thus all finite Hamiltonians are positive and local; every retained shift preserves integer Gauss and winding. The Hilbert space grows, but the Hamiltonian is not parabolic or externally dissipative. Literature on Hamiltonian compact/noncompact lattice QED emphasizes the distinction between compact Coulomb phase and confinement, e.g. Drell et al., [Phys. Rev. D 19, 619 (1979)](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.19.619). We supply a deliberately different, controlled polynomial scaling proof.

## 1. Fourier topology: a uniform single-chart theorem despite compactness

Fourier-transform the actual integer cycle lattice Lambda. Its dual angle torus is V/(2π Lambda*), where the dual lattice Lambda* consists of a in V with every integral cycle pairing integral. The electric operator becomes a Euclidean kinetic term −U/(2S)Δ_a. With b_p the principal value in [−π,π] of (F^T a)_p, its exact potential is KS Σ_p(1−cos b_p). Compactness is retained at this stage. In particular the periodic angle space includes nontrivial plaquette-wrap configurations; there is no globally imposed small-field approximation.

Here is a uniform small-magnetic-norm chart construction. Let ||b||<δ with δ<min(2π/sqrt(6),2π/L,π). Write

    F^T a = b + 2π k,   k an integer 2-cochain.

Every cube has six oriented faces. The closure ∂3^T F^T=0 and ||∂3^T b||_∞<=sqrt(6)δ<2π force the integer wrap k to be a closed 2-cochain. Every fundamental coordinate two-torus contains L² plaquettes, so the absolute flux integral of b over one plane is at most Lδ<2π. The corresponding exact integer period of k must vanish. Since H²(T³;Z)=Z³ with these three periods, k is an **integer coboundary**, k=F^T z for an integer edge cochain z. Replace the angle by a−2π P_V z, a legitimate lattice period (z pairs integrally with Lambda). The new representative has F^T a=b exactly. It is unique in V because F^T is injective there. Thus the entire sufficiently small wrapped-angle region is one flat Euclidean chart. There are no multiple small-norm hidden minima or leftover flux sectors in this region. The proof uses the actual integer closure and periods, not a statistical monopole exclusion. Outside this region compact winding and monopole configurations remain allowed in the Hamiltonian.

The unbounded noncompact harmonic comparator after rescaling y=sqrt(S) a is

    H_h = −(U/2)Δ_y + (K/2)||F^T y||².

For cubic periodic incidence, its curl eigenvalues are

    λ(k)=4 Σ_i sin²(k_i/2),  k_i=2π n_i/L,

with two transverse polarizations for each k!=0. Its oscillator frequencies are ω(k)=sqrt(UK λ(k)), and the first shell at the six smallest signed reciprocal momenta has 12 modes for L>=4. Let ω_1=2 sqrt(UK) sin(π/L). The harmonic ground energy E_h,0 is O(N) uniformly because all frequencies <=sqrt(12 UK). The first 12 one-photon levels sit at E_h,0+ω_1, and the next harmonic level is separated by at least (sqrt(2)−1)ω_1. Indeed the next spatial momentum shell has at least two unit reciprocal components (or a doubled single component), and all multiphoton energies are >=2ω_1.

## 2. Uniform quantitative spectral comparison using compact localization

The standard harmonic approximation near a nondegenerate well uses IMS localization; see, e.g., Helffer, [Semi-classical analysis and applications](https://www.imo.universite-paris-saclay.fr/~bernard.helffer/syrieoctobre2005.pdf). Here the number of oscillators grows with L and the first gap closes, so one must keep the volume dependence of the errors.

Choose an angle cutoff χ which equals 1 on ||b||<=δ/2, vanishes at ||b||>=δ, and has a companion ζ with χ²+ζ²=1. Both can be chosen smooth, with squared gradients bounded by C/δ² independently of volume because the physical operator norm of F is <=sqrt(12). They are zero/constant before the principal angle discontinuities, so defined smoothly on the full compact torus. On the chart,

    (1−δ²/12) ||b||²/2 <= Σ(1−cos b_p) <= ||b||²/2.

Outside the inner chart, the exact potential obeys V_comp>=KS c δ², since 1−cos x>=2x²/π² on [−π,π]. For every normalized low-energy state of compact energy E<=C_0 N, the lost angle-cutoff norm obeys

    ||ζψ||² <= C N/(S δ²).

The IMS identity for the kinetic term gives a total energy-form cutoff correction <= C/(S δ²). The localized χ state, embedded in the harmonic space, therefore has a Rayleigh quotient bounded above by

    E + O( N δ² + N²/(S δ²) + 1/(S δ²) ).

Here the second term includes dividing by the retained norm; all constants depend only on fixed U,K and the fixed number of low levels, not L. The lower harmonic potential comparison is valid throughout the support. Min-max yields a compact lower spectral bound by the corresponding harmonic eigenvalues minus this error. Conversely apply the same geometric flux-norm cutoff to harmonic low-energy eigenvectors in y coordinates, localize in the chart, and extend by zero on the compact angle torus. Markov and IMS estimates give the same loss bound and form error; the cosine upper bound supplies the compact upper spectral comparison. Both arguments apply to the whole span of the first fixed number of eigenvectors, so degeneracies do not obstruct min-max. In particular the first 14 eigenvalues (ground, first 12 modes, next level) are uniformly controlled. No volume-dependent Gaussian perturbation expansion is used.

### Finite link records

The finite Hamiltonian is a compression of the infinite rotor form, so its eigenvalues are bounded below by the corresponding infinite values. For an upper bound, multiply the low infinite-rotor spectral subspace by a smooth radial electric cutoff which is 1 for ||e||<=R/2 and 0 for ||e||>=R. This fits inside the actual hard per-link cutoff. Positive magnetic energy implies <||e||²><=2SE/U=O(SN), so the discarded norm is O(SN/R²). In the exact discrete IMS form each plaquette shift changes ||e|| by at most 2; since there are 3N plaquettes the additional form error is O(K S N/R²). The energy normalization error is O(S N²/R²). This gives a uniform finite-record upper spectral bound. No approximation of the integer Gauss or winding constraints is made.

A concrete sufficient polynomial joint scaling is

    S=L^13,    δ=L^(−5/2),    R=ceil(L^11).

Then angle norm loss is O(L^-5), angle harmonic error N δ²=O(L^-2), angle normalization error N²/(S δ²)=O(L^-2), angle IMS error O(L^-8), and electric cutoff normalization error S N²/R²=O(L^-3). Consequently

    |E_j^finite(S,R) − E_j^harmonic| = O(L^-2)

for each fixed j including the entire first shell and the adjacent level. The first photon gap is O(L^-1), so this absolute error is parametrically smaller than it. The finite rotor ground is unique for sufficiently large L by this separation, even if the finite compressed plaquette graph had disconnected high-energy sectors. Twelve lowest excitations consequently lie at

    ω_1 + O(L^-2),     L ω_1 -> 2π sqrt(UK),

with the rest of the excited spectrum separated on this scaled frequency axis. This is a joint polynomial-volume result, not a fixed-graph limit with an unquantified diagonal sequence.

For general exponents δ=L^(−p), p>2, the angle proof requires S>>L^(7+2p), R²>>S L^7 to make the spectral errors o(1/L). The concrete powers above are sufficient conservative values, not optimal exponents. The physical microscopic ratio between electric and magnetic coefficients is U/(K S²) and tends to zero extremely rapidly; the result is explicitly *not* a finite-coupling compact photon pole theorem.

## 3. Gauge-invariant sine probe has a nonzero sharp spectral residue

Spectral gap alone is not sufficient: the chosen observable must carry nonvanishing normalized weight. Let f be a real unit plaquette right singular vector for any first-shell Fourier mode, F f=sqrt(λ_1)u with u unit. The exact local plaquette magnetic probe is the scaled sum

    M_f= sqrt(S) Σ_p f_p sin b_p,

or its finite-record compression. It uses gauge-invariant oriented plaquette operators only. In the harmonic chart it becomes M_h=f^T F^T y=sqrt(λ_1)u^T y. Its harmonic vacuum creates precisely one oscillator quantum in the first shell, of squared norm

    m_0² = (1/2) sqrt(U/K) sqrt(λ_1) = ω_1/(2K).

We now show that this residue survives in the compact finite model rather than assuming the harmonic state. Embed the angle-cutoff of the compact finite ground ψ_0 into harmonic space; call this x_0. The spectral and form bounds above give

    ||x_0||²=1−O(L^-5),
    <x_0,(H_h−E_h,0)x_0> = O(L^-2).

The harmonic gap is ω_1=Θ(L^-1), hence the norm of the excited component r of x_0 is O(L^-1/2). More importantly, the occupation of the selected harmonic mode in r is at most O(L^-2)/ω_1=O(L^-1). Its creation and annihilation operators therefore give

    ||M_h r|| <= m_0 (sqrt(<r,n r>)+sqrt(<r,n r>+||r||²))=O(L^-1).

Here n is that one oscillator's number operator. The localized compact ground applied to the harmonic magnetic probe is m_0 times the target one-photon vector plus O(L^-1) in norm. On the chart the sine-linear error obeys

    ||sqrt(S)(f·sin b−f·b) χψ_0||
        <= δ² sqrt(S)||b χψ_0||/6 = O(δ² sqrt(N))=O(L^-7/2).

For the complement ζψ_0 the total compact energy form is O(L^-2): subtract the localized energy lower bound E_h,0||χψ_0||²−O(Nδ²) from the whole ground-state energy upper bound and use IMS. The exact inequality ||sin b||²<=2 Σ(1−cos b_p) gives ||ζ M_f ψ_0||=O(L^-1). This controls the full compact probe vector including the regions where the harmonic chart is invalid.

For completeness the first-shell projection, not just its norm, is controlled as follows. Map the entire compact first-shell eigenspace (dimension 12) into the chart by χ. Norm and mutual inner products differ from their originals by O(L^-5). Their harmonic ground overlap is O(L^-1/2) by orthogonality to the compact ground and the previous ground-state comparison. Their harmonic energy expectation is bounded above by E_h,0+ω_1+O(L^-2), so the positive separation to the second harmonic shell implies their weight outside the harmonic first shell is O(L^-1), counting their already bounded ground contamination. The twelve mapped vectors therefore span the twelve-dimensional harmonic shell with projection error O(L^-1/2), by finite-dimensional Gram control. The overlap of the compact probe with these mapped vectors differs from the full compact overlap by the complement term, bounded by ||ζψ_j||·||ζ M_f ψ_0||=O(L^-7/2). The probe may be compressed onto the hard finite electric cutoff without changing its inner products with any finite-model eigenvector and its total norm cannot increase.

Let P_1 be the actual compact finite first-shell spectral projection. These estimates give

    ||P_1 M_f ψ_0||² = [ω_1/(2K)] [1+O(L^-1/2)],
    ||(I−P_1) M_f ψ_0||² = o(L^-1).

In particular the spectral measure on rescaled frequencies L(E_j−E_0), multiplied by L, converges to a nonzero single pole (across the unresolved finite shell splitting):

    L Σ_j |<ψ_j,M_f ψ_0>|² δ_(L(E_j−E_0))
       -> π sqrt(U/K) δ_(2π sqrt(UK)).

The statement holds for each real unit first-shell magnetic polarization; in a translation-eigenmode basis the six momenta each admit two transverse polarizations. The width of the first cluster on the L-rescaled frequency axis is O(L^-1); outside residue vanishes by the form/observable estimate. This is a spectral weight theorem in the actual compact nonlinear finite-record Hamiltonians along the stated scaling. The limiting photon is free: the proof controls and suppresses compact nonlinearities, not demonstrates survival of a finite interaction.

## 4. Relation to the reciprocal correction force and static charge

The prior geometry/dynamics result gave uniform static source-energy corrections O(Um/S) and reciprocal one-hop recoil errors O(U|Q| sqrt(m)/S+Um/S). With m=3L³ and Q~sqrt(S) q_phys, the present S=L^13 makes those errors O(L^-10) and O(L^-5), respectively, along the same scaling exhibiting the transverse pole. There is no need to enforce the exponentially expensive exact Jacobian-annihilating charge. These results concern the infinite rotor, and the same electric-cutoff estimates give O(L^-3) additional static low-energy spectral errors at R=L^11 for fixed physical unit charges. The latter do not alone control every hard-cutoff sudden-hop operator error.

In any fixed static source sector write the Fourier cycle operator as a twisted angle torus plus its exact longitudinal offset. A source-dependent phase removes the twist on the compact localization chart, so the angle proof and local magnetic residue comparison are uniform in that twist. On a periodic torus, keep a chosen zero-harmonic winding class of the shifted cycle basis and its constant harmonic electric energy separately; the same comparison works in the boundary-loop lattice Lambda. For reference source flows of point pairs with Q=O(sqrt S), choose an integer tree path length O(L); its squared norm is O(SL), and the longitudinal/harmonic components of that reference flow are bounded by this. Thus electric cutoff loss remains O(SN/R²) because N=L³ dominates L, after subtracting their source constants. These facts allow the transverse pole construction with static charged backgrounds and the explicit harmonic electric record retained. They do not establish a photon pole with a mobile interacting chiral matter field at fixed physical hopping: the finite-volume transverse gap tends to zero, and the prior isolated-band charged Feshbach estimate cannot be made uniform at fixed h. Static twists and mobile quantum source dynamics must not be conflated.

## 5. Executable controls

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photonlimit.py > photonlimit.json (NumPy, SciPy, SymPy). Builds the literal periodic cubic vertex/edge/face/cube incidences, checks ∂1∂2=∂2∂3=0 exactly, compares the full curl spectrum with the Fourier prediction on L=2,3,4, and verifies unit Smith invariants of the integer face-boundary lattice on L=2,3. It also reconstructs small principal-angle charts after large integer shifts and checks the plane periods and wrapping closure. An explicit nontrivial magnetic flux sheet is included: one xy-period unit at every z slice, closed but not exact; its compensating wrapped magnetic field has norm 2π/sqrt(L), and is outside the proof's shrinking chart. This demonstrates why ignoring global magnetic periods would have been invalid.

Actual compact sine-probe spectra are independently computed by sparse exact integer electric basis enumeration on the 2x2 periodic two-dimensional zero-winding control (cycle rank 3) and a genuine open three-dimensional cube (cycle rank 5). All blocked transitions retain their positive diagonal energy. The recorded first-shell weight fraction includes all omitted higher-level spectral weight through the full norm of the probe vector, not merely the fraction in a diagonalized truncated low spectrum. On the two-dimensional periodic control the two-dimensional first shell was recovered stably with a larger Krylov eigensolver. On the open cube exact degeneracy can cause the sparse returned list to miss a degenerate partner; the recorded sum over that first returned shell must be regarded as a selected-subspace weight, not an independently certified complete eigenspace. We therefore compute the **full** magnetic probe spectral mean-square error to the harmonic frequency directly, without relying on the eigensolver returned excited-state multiplicities:

    epsilon_M = ||(H−E_0−ω_h) M_f ψ_0||² / ||M_f ψ_0||².

The fraction of full spectral weight in [ω_h−a,ω_h+a] is at least max(0,1−epsilon_M/a²) by the second-moment inequality. This uses actual full sparse matrix action on the magnetic probe; the levels/residue are numerical controls, not rigorous floating-point interval enclosures.

| control | S | full magnetic frequency mean | mean-square error to harmonic 2 | lower full weight in half-width .5 |
|---|---:|---:|---:|---:|
| periodic 2D | 2 | 1.93997 | .704512 | 0 |
| periodic 2D | 8 | 1.95537 | .0501322 | .799471 |
| periodic 2D | 16 | 1.97547 | .0127736 | .948906 |
| periodic 2D | 32 | 1.98719 | .00322975 | .987081 |
| open cube | 2 | 1.94603 | .704631 | 0 |
| open cube | 4 | 1.92901 | .207928 | .168287 |

For the periodic 2D S=32 control the returned pair has spectral gap 1.986585 vs harmonic 2, accounts for .9998753 of the total magnetic weight, and carries .980009 of the harmonic residue. Its full-spectrum bound inside ±.25 is .948324. The cube S=4 full-spectrum bound inside ±1 is .792072 without assuming that any degenerate eigenvector was recovered. The nine finite controls enumerate 263,101 integer states. The exact periodic cubic geometry checks give curl ranks 14,52,126 at L=2,3,4; Smith unit ranks 14,52 at L=2,3; Fourier error <=1.78e−14 and lifted principal-angle residual <=1.01e−14. These small-geometry controls corroborate the mechanism without pretending to diagonalize the astronomically large L^13, L^11 record spaces. The increasing three-dimensional volume result is analytic; the saved scaling factors explicitly omit unknown fixed prefactors and are not finite-L interval certificates. No physical TOE, observed coupling, fixed-finite-coupling compact Coulomb phase, or interacting relativistic matter continuum is established.
