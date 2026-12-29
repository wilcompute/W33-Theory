# Optional projected finite spectral memory theorem: exponential uninterrupted hold intervals

This extension is independent of the main shared-cylinder finite-penalty theorem. It chooses a new static projected hopping profile to make a finite quantum memory persist for an exponentially long *interval* rather than a high fraction of one spin rotation. The theorem is **projected column+zero-transverse-port model only**; maintaining this guarantee under fixed finite J,κ for exponentially long times remains open. Standard ingredients: spectral theorem and orthogonal-polynomial finite Jacobi representation; [Tropp matrix Chernoff bounds](https://arxiv.org/abs/1004.4389); scalar Hoeffding, simultaneous Dirichlet pigeonhole.

## Construction

Let D=2K history vertices and r=N+1 bad early vertices (blank, births, and spent head still on cycle). Draw K iid numbers x_j uniformly in [0,1]; choose 2K eigenvalues ±x_j and equal spectral weights 1/(2K) at blank e_0. They are distinct almost surely. Gram-Schmidt polynomials for the finite empirical measure gives the orthonormal Jacobi representation of multiplication by x. The first basis vector is constant, the measure is symmetric so diagonal Jacobi coefficients exactly zero, offdiagonal positive and ≤1 from operator norm. Thus this is a real weighted nearest-neighbour history Hamiltonian with a fixed bounded spectrum. Physical scaled projected edges Ω b_m can be lifted to shared cylinder: Ω=g/N for N≥2 bounds physical creation edges (factor 1/a_m≤N) and port edge (factor √n≤N). All edges fixed in time and degree bounded. They are engineered from the supplied sampled eigenvalues; no claim they self-select from geometry. The dimensionless time s=Ωt below.

## Exact average and high-probability uninterrupted retention interval

For a uniform spectral measure the exact infinite-time averaged state in the projected history space is I/D, since eigenvalues distinct and overlap squares 1/D. Hence time-average bad exactly r/D, independent of spacing. This is sharper than the universal ≥1/D recurrence lower bound and gives finite memory resource cost directly.

For a continuous hold interval, use Legendre q_m(x)=√(2m+1) P_m(x), m<r, orthonormal under uniform x∈[-1,1], bounded |q_m|≤√(2m+1)≤A=√(2r−1). Define q vector, empirical Gram
  G = (1/K) Σ_j [q(x_j)q(x_j)^T+q(−x_j)q(−x_j)^T]/2,
and Fourier vector
  v_m(s)=(1/(2K))Σ_j[q_m(x_j)e^(−ix_j s)+q_m(−x_j)e^(ix_j s)].
The first r Jacobi coordinates are the same degree<r polynomial subspace, so projected bad probability exactly v†G^(-1)v (not dependent on a particular orthogonalization). Each pair matrix PSD ≤r²I, expectation I. Matrix Chernoff gives
  Pr(λ_min G<1/2) ≤ r exp[−K/(8r²)].
For each m, pair parity makes v_m purely real or imaginary; thus scalar average of K bounded variables in [-A,A]. Its mean μ_m(s) is the Fourier integral of q_m. Integration by parts and Legendre derivative sup≤m(m+1)/2 yield
  |μ_m(s)|≤ C_r/s,
  C_r=A[1+r(r−1)/2].
For target bad ≤ε (0<ε<.5), set b=√[ε/(2r)], s0=2C_r/b. At s≥s0 means each ≤b/2. On grid spacing h=b/(4A), Hoeffding deviation≥b/4 on any given component has probability≤2exp[−K b²/(32 A²)]. Component Lipschitz derivative ≤A, so any intervening time is within b/4 of a sampled component. If no bad events, all |v_m|≤b and Gram minimum≥1/2, giving bad≤2r b²=ε for every s∈[s0,S].

Union bound:
  Pr(any failure) ≤ r e^(−K/(8r²)) +2r(1+S/h) exp[−K ε/(64r(2r−1))].
For S=h exp[K ε/(128r(2r−1))] and sufficiently large K that S≥s0, failure tends zero exponentially in K at fixed r,ε. Thus existence (indeed high probability under the specified static spectrum ensemble) of uninterrupted high-retention intervals exponentially large in memory dimension, without an externally timed stop. Constants are conservative; this is not a uniform bound at modest K.

Conversely fix any K frequencies, use integer sample times in multiples of L=ceil(s0), partition K phase torus into Q^K cubes of side 2π/Q. Among Q^K+1 times two occupy same cube, giving return time s∈[L,LQ^K] with every relative phase ≤2π/Q modulo 2π. Blank overlap ≥cos(2π/Q) for symmetric spectrum, squared near one. Choose Q>2π/arccos√(1−ε), ε<1/2. Then bad≥1−ε and high retention must fail by exponentially large upper time. The two bounds have the same exponential dependence on number of modes at fixed target ε (not matching constants), exact finite recurrence obstruction. This is a memory/time tradeoff for this engineered projected clock, not a fundamental universal physical speed limit.

## Executed checks

Full inverse Lanczos-Jacobi constructions D=32,64,128 with complete reorthogonalization; all eigenvalues and blank spectral weights match supplied ±nodes and uniform weights to residual <5e−15, diagonals ~1e−14, max edges <1. Six degree-r (3,7) Fourier probability comparisons against explicit Jacobi recurrence agree to ≤5.6e−16. Mean rank formula exact.

Large direct Fourier scans use exact polynomial-subspace identity (not full numerical Jacobi inversion):
- D256,r7, scaled s=50..5000, grid spacing .05, maximum sampled bad .0818340; mean .0261239 vs exact .02734375.
- D512,r7, s=50..10000, max .05734113, mean .01358618 vs exact .013671875.
- D1024,r7, s=50..20000, 399,001 samples, max .027318587; mean .00696140 vs exact .0068359375. Probability derivative norm≤2 (spectral norm≤1), so adding .05 to grid maximum gives a conservative continuous interpolation upper .07731859. This interpolation uses exact Lipschitz but floating sample values, no interval arithmetic certification. Not itself an exponential horizon demonstration at D1024; the matrix concentration bound provides asymptotic existence for large K.
- D1024,r3, same horizon max .02091264, mean .00297215 vs exact .00292969.

Analytic constants evaluated at r2,7 K up to 10^7, only numerical arithmetic of symbolic bounds, no simulations of those giant clocks. At r7, ε=.2, K=10^6, s0≈1327.3, log S≈12.3773 (S≈2.37e5), bound failure <4.9e−7. For r7, ε=.1, K=10^6 S<s0, so formula doesn't certify a nonempty interval (at sufficiently larger K it does). Reported data keep this distinction.

## Physical limit
This optional random-spectrum construction proves a new finite **projected** memory/time relation. In the full microscopic shared-cylinder model, finite-J,κ error bounds for the engineered SU(2) first-period clock and half-line scattering were derived separately. A crude general finite-penalty Duhamel bound grows with time; it does not control an exponential random-clock hold at fixed physical penalties. Additional protected spectral engineering or uniform-in-time perturbation analysis is necessary. No physical lifetime claim for this optional theorem, no infinite memory, no irreversible reset.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python prep_random.py. All function bodies and scans executed, frozen JSON provided.
