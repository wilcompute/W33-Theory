# Local neutral Wilson noise can coexist with sharp infrared response at fixed resources

This is a constructive noncompact 3D Maxwell comparator beyond the finite compact rotor linewidth suppression of packet y. It uses local gauge-preserving noise and cooling and calculates a volume-uniform normalized physical susceptibility. Primary background: [linear response of Gaussian quantum channels](https://doi.org/10.1088/1367-2630/ab30f4), [quantum-jump covariance dynamics](https://doi.org/10.1088/1751-8121/ac9d73). Repo-scoped commit search "curl recovery acoustic linewidth Gaussian" yielded no hits; absence of a search result does not establish novelty.

## 1. Actual local gauge-neutral generator

On a periodic cubic lattice of size L³ let A,E be noncompact canonical link variables and C be the oriented link-to-plaquette coboundary. B=C A is physical magnetic field. With G the vertex-to-link gradient, CG=0 and Gauss is G†E=0. Use the supplied Hamiltonian

    H=(||E||²+v²||CA||²)/2.

For any mode k≠0, C†C has two transverse eigenvalues λ(k)=4Σ_j sin²(k_j/2), longitudinal zero. Exclude global harmonic modes (not controlled by the following local curls). Each transverse real canonical pair has H_k=(p²+ω²q²)/2, ω=v√λ.

Physical neutral Wilson-shift errors of previous packets suggest symmetric local Weyl kicks U_p^±=exp(±ia B_p), with rates r/2 each, giving the exact Lindblad generator r/2 Σ_p [Ad(U_p)+Ad(U_p†)−2I]. These kicks shift E by ±a C†e_p, hence preserve Gauss and are genuinely local. They have no effect on the adjoint action on linear A,E because the two shifts have opposite sign. Their second-moment diffusion is r a² C†C on E, exactly, with no Gaussian approximation to the kicks. Thus in the noncompact harmonic theory arbitrarily frequent such neutral faults do not broaden a retarded linear response pole at all. They do, however, add energy at rate r a² λ/2 per transverse real mode and prevent a finite-energy stationary state if there is no cooling. Retarded response is not a proof of coherent information fidelity or vacuum protection.

Introduce a supplied additional strictly local Markov bath with jump operators

    L_p=√g [(CA)_p + iη(CE)_p], g,η>0.

They use only plaquette-boundary operators and commute with Gauss, so do not require nonlocal mode selection. The coherent and dissipative dynamics preserve the physical constraint. Fourier transform and singular-value decomposition of C give two identical channels per nonzero k with effective L=√(gλ)(q+iη p). These jump operators are not exact Maxwell vacuum annihilators; they balance local field-coordinate and field-momentum fluctuations.

## 2. Exact retarded pole and fixed-resource susceptibility lower bound

For each nonzero transverse pair, the exact adjoint drift on (q,p) and covariance diffusion are

    F=[[-Γ,1],[-ω²,−Γ]], Γ=gηλ,
    D=diag(gη²λ,(g+r a²)λ).

The drift eigenvalues are −gηλ ± i v√λ. The electric and magnetic response operators are physical, and the magnetic retarded kernel (probe −h B) for both input and output B=√λ q is

    R_B(t)=λ exp(−Γt) sin(ωt)/ω, t>0,
    χ_B(ν)=λ/[(Γ−iν)²+v²λ].

In particular the normalized static responses are

    χ_B(0)=1/(v²+g²η²λ),  χ_E(0)=v²/(v²+g²η²λ).

This is a strict volume-uniform lower bound on all nonzero physical transverse momenta at **fixed** g,η,v, because λ≤12. Any plaquette probe f in the magnetic range (orthogonal to C†'s null space), normalized in Euclidean plaquette norm, has static response at least 1/(v²+12g²η²), by the same Fourier/SVD spectral bound. On general probes the lower bound holds times the squared norm of the projection onto that range. For k→0, the limits of the normalized responses are 1/v² and 1, and Γ/ω=gη√λ/v→0. The physical B-pole residue itself scales as λ/(2ω), as expected for this derivative probe; we do not assert a nonzero unnormalized residue for a fixed vanishing momentum. The nonzero static susceptibility and vanishing relative width coexist at fixed local rates. This is a constructive mechanism for a sharp open-system acoustic pole of this supplied Gaussian model, not a compact Coulomb-phase proof.

Locality is not merely a Fourier statement: on the full link variables the drift blocks are −gη C†C, I, −v² C†C and −gη C†C. They have bounded finite range and bounded row norm J independent of L. For link observables a graph distance d apart, a matrix power before order ceil(d/R) vanishes if R is its one-step support radius. The propagator entries are bounded by Σ_(n≥ceil(d/R))(Jt)^n/n!, and hence by exp(Jt exp(μ)−μ ceil(d/R)) for any μ>0. Applying the finite-support C for a plaquette probe only changes endpoint offsets. Thus the retarded response obeys a volume-uniform exponential outside-cone estimate in the physical local observables, without imposing a nonlocal transverse projector in the generator. This estimate concerns response, not arbitrary unbounded-field operator-norm correlations.

## 3. Stationary finite-energy state is not vacuum

For the combined bath and Wilson kicks the covariance obeys the exact Lyapunov equation F V+V Fᵀ+D=0 on nonzero modes. Symmetric kicks need not produce a Gaussian stationary state, but their second-moment equation is exact. The stable linear drift ensures finite stationary covariance; on a fixed finite nonzero-mode sector the Gaussian attenuator plus independent damped Poisson displacement process also constructs a stationary state by integrating past kicks. Passing to scaled quadratures (ω q,p) makes F a rotation plus −ΓI. Taking the trace of its Lyapunov equation yields

    E_stationary(k) = (gη²ω²+g+r a²)/(4gη).

The stationary energy per mode stays finite both in the infrared and throughout the finite lattice band, so energy density stays volume-uniform. But its limiting value at k→0 is (1+r a²/g)/(4η), strictly positive. Hence the mean occupation diverges like 1/ω, and the covariance is not that of a zero-temperature Maxwell vacuum. The exact vacuum would have E=ω/2. The local bath preserves a retarded photon-like acoustic response while creating a finite-temperature-like fluctuation background. A retarded pole by itself does not show vacuum or quantum-memory purity.

There is also a structural reason the vacuum target is difficult with local linear Markov jumps. A pure stationary vacuum requires every jump to act on it as a scalar (this follows from the pure-state purity derivative), and linear zero-mean jumps must therefore annihilate it. Along a lattice momentum axis k=(t,0,0), a fixed transverse polarization is analytic and ω(t)=2v|sin(t/2)|. A finite-range translation-invariant linear jump has analytic Fourier coefficients f(t),g(t) for that polarization's q,p, respectively. Vacuum annihilation requires f(t)=−iω(t)g(t) (up to consistent choice of jump convention). An analytic f,g cannot obey this nonanalytic absolute-value matching on both sides of t=0 unless both vanish identically on that axis: equality on t>0 analytically extends with the same sine sign to t<0, forcing g=0 there and thus everywhere on the connected axis. This applies separately to each linear jump channel and transverse polarization. Therefore no such finite-range linear Markov generator can cool all axis modes while retaining the exact Maxwell vacuum as a pure dark state. Nonlocal frequency matching, non-Markov auxiliary physics, nonlinear constructions or a non-vacuum steady state can evade this restricted result. We are not proving a no-go for all local baths or interacting gauge theories.

## 4. Executable and scale result

Full real-space cubic incidence tests for L=2,3,4 verify CG=0 exactly and all positive eigenvalues of C†C (rank 2(L³−1), 14,52,126) against the two transverse Fourier branches. Gaussian drift, diffusion, stationary covariance, uncertainty condition, direct static solve and real-time commutator Green function are then tested for lowest nonzero k at L=4,8,...,1024. Rates fixed g=.7,η=.4,v=1.3,r=.2,a=.5.

At L=4: ω=1.83848, Γ=.56, relative width .30460, χ_B=.54148, stationary energy 1.00764. At L=1024: ω=.00797669, Γ=.00001054184, relative width .00132158, χ_B=.59171494 (limit .59171598), χ_E=.99999825. Energy .66964922 stays finite, but mean occupation 83.45079 explicitly signals non-vacuum IR. Noise-free r=0 and r=.2 controls share drift, pole and susceptibility, and differ in covariance and energy as predicted.

## 5. Remaining compact gate

This mechanism is not yet the finite-coupling compact quantum photon: the noncompact canonical fields and quadratic H supply a wave cone; B and CE linear jumps use unwrapped fields. A periodic compact plaquette jump (sin B+iη CE, for example) would introduce nonlinear drift and fluctuation feedback; the exact susceptibility bounds above would no longer be automatic, even if monopoles are rare. Similarly a residual compact shift error is not a pure additive displacement of a bounded cyclic electric operator. The role of packet y's encoding is to reduce the residual neutral fault rate r; our Gaussian comparator shows why curl-structured local faults and local correction need not imply damping that overwhelms an acoustic frequency, but does not prove the compact-to-Gaussian transfer. The next gate is a compact derivative-response inequality or controlled nonlinear scale estimate retaining the nonzero static bound and Γ/ω→0, preferably with a vacuum-compatible reservoir.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
