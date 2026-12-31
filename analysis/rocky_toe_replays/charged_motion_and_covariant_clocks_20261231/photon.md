# Nonperturbative elementary magnetic polarization hops: Gaussian sandwich for photons and charged currents

## Scope, prior work and latest parallels

Jan01j obtained an infrared-uniform second-order coefficient for ordinary elementary record-sheet dipole hopping in an integer-record Villain lift; Jan01k proved an all-orders acoustic theorem restricted to photon-transparent coexact clusters and closed-sheet shifts. Here we retain actual elementary opposite-unit magnetic charges and prove a nonperturbative spectral response bound by adding an independent integer *physical polarization* record. This is an enlarged, different Hamiltonian, not a proof for the earlier unrestricted gauge-equivalent sheet Hamiltonian or the compact cosine rotor. Latest substantive parallel 84f93d8 Life v0.139 incorporates the restricted all-orders result; 6e29d574 Pass13166 gives independent protected-force, clock and constitutive tests. Parallel 7ea9958 ordinary compact Wilson Monte Carlo is still finite Euclidean evidence, not this Hamiltonian.

Primary background: [Sulejmanpasic and Gattringer, Abelian gauge theories on the lattice with(out) monopoles](https://arxiv.org/abs/1901.02637), [Anosova et al., Phase structure of self-dual lattice gauge theories in 4d](https://arxiv.org/abs/2203.14774), and [Regev–Stephens-Davidowitz, An inequality for Gaussians on lattices](https://epubs.siam.org/doi/10.1137/15M1052226) for established Gaussian-lattice theta techniques. The positive-definite-weight domination argument below is proved directly. Repo searches "polarization record", "Gaussian domination", "Bessel transfer", "monopole string" found no directly matching proof title. Not an exhaustive originality claim.

## 1. Actual local elementary pair creation with a physical string record

Use the prior integer-gauge lift (a,n0)~(a+2πm,n0−Cm), with spatial gradient B, curl C and divergence D, CB=DC=0. In the zero n0 background class solve the gauge redundancy into the noncompact transverse coordinate x=a_T+2πC^+n0. Now introduce an **independent physical integer face polarization r_p**. It is not transformed by integer gauge and is not identified modulo exact sheets. The invariant field b=Cx+2πr, monopole charge q=Dr. Consider

    H=U||E_T||²/2 + K||Cx+2πr||²/2 + μ||r||²/2
                       −h Σ_p (T_p+T_p†),    T_p:r_p→r_p+1,

with U,K,μ>0 and h≥0. Before gauge solving, all these terms are local in a,n0,r. The conserved electric Gauss sector is maintained. A local shift at fixed x creates ±1 magnetic charges on the two neighboring dual cubes, and changes local b_p by 2π. The same operator moves/annihilates elementary charges under further consecutive shifts. Unlike transparent coexact hops, it changes the oscillator field at fixed record by a genuine displacement. There is no restriction to fixed magnetic charge or to separated photon and magnetic tensor factors.

The physical price of the new μ term is important. A record r is a physical polarization string, not a gauge-equivalent Dirac sheet. A state with a fixed unit magnetic pair at separation d has a core energy ≥μd/2 because any integer flux flow connecting those charges has squared norm at least d. That is a classical record-string cost, not a theorem about all dynamical screened charges. The added μ||r||² term is a supplied local energy on this physical memory; it could not be assigned invariantly to the previous n0 itself. The record is unbounded integer information. No microscopic finite-memory realization or real magnetic deconfinement claim is made.

## 2. Exact Gaussian domination with positive-definite record hopping

The following finite-dimensional statement is useful beyond this model. For real A>0 and a real, even positive-definite function F on Z^N (symmetric positive Fourier measure), F≥0, define a normalized record distribution

    P(r) ∝ exp(−r^T A r/2) F(r).

Then for every real s,

    <exp(s^T r)> ≤ exp(s^T A^-1 s/2),
    exp(−s^T A^-1 s/2) ≤ <exp(i s^T r)> ≤ 1.

Proof: by Bochner Fourier representation on the lattice, F(r)=∫ exp(iθ⋅r) dρ(θ) with ρ an even positive measure. For any real displacement u, Poisson summation writes ∑_r exp(−(r−u)^T A(r−u)/2)F(r) as a positive weighted integral of phases exp(iu⋅ξ), with ξ=θ+2πk and weight proportional to exp(−ξ^T A^-1 ξ/2). Its real part is at most the u=0 sum. Completing the square proves the real moment bound. For the imaginary characteristic function, Poisson instead translates ξ→ξ+s in this dual Gaussian. Dividing by the unshifted sum yields exp(−s^T A^-1 s/2) times the average exp(−s^T A^-1 ξ). The normalized dual measure is even, so Jensen (or cosh≥1) gives the lower bound. Positive characteristic and upper 1 follow. In particular Cov(r)≤A^-1.

Apply this to the actual Trotter Euclidean path integral of H on finite periodic volume and imaginary-time circle β. At N_t steps δ=β/N_t, continuous oscillator kinetic is a Gaussian path-difference term. Record hopping heat kernel is I_(r'−r)(2hδ); each sequence of temporal increments gives a factor F(r_path)=∏_(p,t)I_(Δr)(2hδ). It is nonnegative and positive definite on the entire integer path lattice: each I_m is a Fourier coefficient of exp(2hδ cosθ)>0, composing with the temporal difference homomorphism preserves positive definiteness, and products preserve it. Zero h gives the limiting delta function. The Schur complement after integrating continuous x paths is

    A_r = δ(μ+4π²K) I − B_xr^T G0 B_xr ≥ δ μ I.

Here G0 is the Gaussian free-photon path covariance, B_xr=δ 2πK C up to coordinate ordering. Positivity follows either by completing squares or because the original action includes the independent positive μr² term. Thus the lemma applies at every time discretization, and its inequalities persist in continuum time and β→∞ limits. The finite-volume H is bounded below with compact resolvent: x transverse nonzero modes plus r have a confining positive quadratic form, and hopping is bounded at finite volume. Standard Trotter/path-integral convergence for smooth quadratic plus bounded hopping (and real linear sources relatively bounded by the quadratic) justifies the finite-volume limits; all bounds below are already uniform in spatial volume.

## 3. Nonperturbative all-frequency photon sandwich at every h

Conditional on each r path, x is exactly Gaussian with covariance G0 and mean −G0 B_xr r. Therefore covariance satisfies

    G0 ≤ Cov(x) ≤ G0+G0 B_xr A_r^-1 B_xr^T G0 = G_eff.

The last expression is exactly the Gaussian covariance obtained by replacing the integer record and hopping with a continuous Gaussian auxiliary variable and integrating it. This produces

    K_eff = K μ/(μ+4π²K)>0.

For normalized transverse eigenmode f of C^T C, eigenvalue λ>0, the zero-temperature imaginary-frequency response is bounded as

    1/(ν²/U+Kλ) ≤ χ_x(iν) ≤ 1/(ν²/U+K_eff λ).

This is an exact all-h inequality for actual elementary record dipole hopping. The bound is independent of the numerical size of h because it uses positive-definite hopping weights, not a finite-volume expansion. This also applies to the full time/mode matrix before Fourier projection.

Canonical [H,x_f]=−iU E_f and m1(x_f)=U/2 imply

    χ_E(iν)=1/U−ν² χ_x(iν)/U².

It follows that the *electric* spectral response is squeezed between two acoustic propagators:

    K_eff λ/(ν²+U K_eff λ) ≤ χ_E(iν) ≤ Kλ/(ν²+UKλ).

At ν=s√λ both endpoints are positive constants independent of L. This directly proves the desired volume-uniform acoustic spectral-weight condition, without reconstructing the complete photon spectrum. Integrate χ_E/π over ν≥0 to obtain

    (1/2)sqrt(K_eff/U) sqrtλ ≤ Var(E_f) ≤ (1/2)sqrt(K/U) sqrtλ.

Quantum Fisher is four times the variance for pure ground state. In particular m_-1(E)=1/(2U) exactly (also follows by shifting E with e^(is x_f)), and m1(E)=Kλ/2 by the magnetic double commutator. The prior moment-band theorem therefore guarantees O(sqrtλ) spectral weight in an acoustic band of suitably fixed constants. One can also bound relative spectral concentration directly: introduce probability dν_E=dμ_E/(ω m_-1), y=ω/sqrt(UKλ). Then Eν_E y²=1 and Eν_E y≥sqrt(K_eff/K)=r_*. Thus Eν_E(y−1)²≤2(1−r_*), and for δ>0 probability outside |y−1|≤δ is at most 2(1−r_*)/δ². At μ≫4π²K this supplies strong uniform quantitative near-cone concentration, but at fixed finite μ does not prove a delta-function pole or exact single speed.

The result survives arbitrary elementary unit charge hopping amplitude h in this positive-weight model. As μ→0, K_eff→0 and the lower theorem degenerates. No inference to the ordinary compact cosine or original unrestricted gauge-equivalent sheet follows. This is the exact missing stabilizing ingredient of the constructive model: unbounded but energetically costly physical polarization memory.

## 4. Spacetime Wilson functional: genuine dynamical charged-current response bound

The same lemma is stronger than a static susceptibility estimate. For any real spacetime transverse current J, Gaussian integration conditional on the integer path gives

    <exp(i J⋅x)>= exp(−J^T G0 J/2) <exp(−i J^T G0 B_xr r)>.

Using the previous characteristic inequality yields the exact Wilson sandwich

    exp(−J^T G_eff J/2) ≤ <exp(i J⋅x)> ≤ exp(−J^T G0 J/2).

This is valid for arbitrary temporal sources, including approximations to localized temporal Wilson insertions. Each transverse factor of an integer charged matter worldline current is bounded by two explicit Gaussian photon influence functionals, nonperturbatively in magnetic dipole hopping. Longitudinal electric Gauss projection contributes its separate Coulomb cost, which remains exactly U q^T(B^T B)^+q/2 in the static zero-harmonic source choice because the electric norm splits orthogonally and the transverse/record potential is unchanged. For finite torus harmonic quantization the appropriate harmonic sector must be included.

For a charge-q local spatial Wilson hop, taking its transverse link form factor at equal time gives

    exp(−q² σ_eff²/2) ≤ <W_l^q> ≤ exp(−q² σ_0²/2),
    σ_(0 or eff)² = sqrt(U/K_(0 or eff))/(3V) Σ_(k≠0)1/sqrtλ(k).

By three-dimensional shell counting as in Jan01j, this sum per volume is bounded, so the lower charge-q hopping overlap is strictly positive uniformly in volume. This excludes vanishing bare-to-dressed overlap for the projected single-hop process at fixed parameters, not all possible infrared behavior of interacting charged particles. In a basis of static source positions with same transverse vacuum, the first-order projected hopping is the bare t times this Wilson expectation (with fixed harmonic/background treatment). The actual full charged band can still mix with low-energy excitations; a uniform finite-t projection theorem is not obtained.

An independent two-position charged-motion comparator retains one transverse mode and an integer polarization record. Let W=e^(ic x), with c=.35 a supplied single-mode projected link coefficient of unit charge and degenerate static position energies. A local hop tW couples the two matter positions. Degenerate perturbation gives symmetric/antisymmetric splitting 2t<w> and second-order common lowering −t² <Q Wψ,(H−E0)^−1 QWψ>, Q projecting off photon-record vacuum. Parity x,r→−x,−r gives exact reduced finite-grid matrices H±t W P; diagonalizing them tests both coefficients at finite hopping. At λ=.25, μ=10,h=1, U=K=1 the calculated overlap is .9402941 and self-energy coefficient .2260485. At t=.005 splitting/(2t)=.9402733 and mean-energy lowering/t²=.2261220. This is actual reciprocal motion in a projected one-mode/two-position model, not a full cubic-lattice interacting charged self-energy. It demonstrates why the Wilson influence is physically relevant rather than simply a field-only moment.

The same exact Gauss coupling permits charged matter and photon to feel each other. It does not force a common dressed cone; matter bare mobility is an independent parameter, and the photon response can lie between sqrt(U K_eff) and sqrt(UK) even though the static longitudinal Coulomb coefficient U is unchanged. A universal-cone equality requires determining the charged on-shell self-energy and native symmetries; we have not solved that.

## 5. Independent controls and replay

Six positive-definite Trotter path-integral cases (N_t=2,3,4, two parameter sets with up to13^4=28561 integer paths), integrating continuous oscillator paths analytically, check the covariance sandwich and 48 real/imaginary source generating inequalities. The Gaussian upper matrix equals the explicit K_eff kernel to numerical precision. These finite truncated path sums check the analytic lemma, which holds on the untruncated lattice.

Nine direct one-mode position-grid/record Hamiltonians with λ=1,.25,.0625, h=.25,1,3, μ=10, up to3715 states, verify Fisher bounds and 36 frequency response comparisons with controlled numerical tolerance for the finite-difference derivative. At λ=.0625,h=3, record variance .02797577 shows genuine quantum record fluctuation. E variance .1189841 lies between .05619557 and .125; at ν=.25 the response .4749501 lies between .1681282 and .5. The electric moment m1(x)≈.498804 differs slightly from exact .5 due to coordinate-grid discretization, explicitly retained. These are independent finite controls, not the basis of the theorem.

Fifteen full cubic Fourier bounds through L=64, three parameter sets, produce the predicted Fisher and Wilson lower/upper quantities; e.g. U=.5,K=2,μ=15 at L64 gives χ_E(i sqrt(UKλ))≥.27533839 and unit Wilson overlap≥.9094230. These are analytic bound evaluations, not Monte Carlo or finite Hamiltonian diagonalization on all cells. The separate projected charged comparator verifies three finite-hop points against independently computed resolvent self-energy.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py > replay.json. The constructive advance is real elementary dipole hopping with a physical string memory and an all-orders, volume-uniform spectral lower bound and arbitrary-current Wilson influence sandwich. Removing the explicit polarization penalty while preserving finite native information, and deriving sharp common charged-matter/photon cones and unrestricted pure-gauge dynamics, remain open.
