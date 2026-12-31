# Classical repair price is not a quantum force: exact compact path-sum completion and discriminator

## Repo and source comparison

Read commit [8bcb7c74 / Pass 13162](https://github.com/wilcompute/W33-Theory/commit/8bcb7c74), including the noise, border and colour scripts in the commit diff. Its conserved-repair experiment samples integer link flows with weight exp(−t Σ|E_l|^p), worm endpoint free energy, winding and charge scaling for p=1,2,4. Its separate colour calculation uses 4D compact Wilson group holonomies and Creutz loops. The following construction keeps the integer repair measure but independently supplies a local quantum time generator. Primary context: [Henley classical-to-quantum RK correspondence](https://arxiv.org/abs/cond-mat/0311345), [Castelnovo et al. stochastic matrix form](https://doi.org/10.1016/j.aop.2005.03.006), [three-dimensional dimer dynamics at RK](https://doi.org/10.1088/1742-5468/2008/01/P01010), and [Moessner–Sondhi linearly dispersing 3D U(1) photon](https://arxiv.org/abs/cond-mat/0307592). The RK construction is standard; the exact sum-rule discrimination below is applied directly to this repair ensemble.

## 1. Why summing independent repairs naturally creates a square without selecting a force

For a bundle of N independent integer flux channels with weights w(n)=exp(−t|n|^p), t,p>0, normalized to a probability, condition the total Q=Σn_i. The repair partition Z_N(Q) divided by the unrestricted normalization equals the probability mass P_N(Q). Its effective classical price is F_N(Q)=−log[P_N(Q)/P_N(0)]. Each single-channel distribution is symmetric, span one, has finite positive variance σ² and all moments. The local central limit theorem (or Fourier expansion below) gives

    F_N(Q)=Q²/(2Nσ²)+o(1), uniformly along Q/√N bounded.

The single-unit curvature also obeys 2Nσ²F_N(1)→1. To see the latter directly, write P_N(0)−P_N(1) as the Fourier integral of φ(θ)^N(1−cos θ). Away from θ=0 modulo 2π, |φ|<1. Near zero φ(θ)=1−σ²θ²/2+O(θ⁴); rescale θ=u/√N, use 1−cosθ=θ²/2+O(θ⁴), and Gaussian integration. The ratio of the difference to P_N(0) tends to 1/(2Nσ²). This is a quadratic *entropic cost* under aggregation, for every p>0, not just the three simulated values. It is an independent-bundle result; Gauss-constrained spatial coarse graining creates correlations and is not justified by this argument.

Fifty FFT convolution checks include p=1,2,3,4,6, t=.2,.7,N=1,4,16,64,256. E.g. p6,t=.7,N256 has unit curvature ratio .998065 and Q=11 price .473507 vs Gaussian .474281. Thus the elementary Gaussian aggregation mechanism by itself does not distinguish fundamental gauge groups or establish a continuum Maxwell theory.

Another useful exact diagnostic: enforcing integer Gauss by Fourier variables θ_v gives the link-current partition

    Z(q)=∫∏_v dθ_v/(2π) exp(−i q·θ) ∏_(xy) F_p(θ_x−θ_y),
    F_p(θ)=Σ_n exp(−t|n|^p) exp(i nθ).

For q=opposite unit charges this is a scalar rotor two-point insertion, not a 3+1 gauge-photon propagator. The p=1 Fourier kernel is a positive Poisson kernel and p=2 is a positive periodized heat kernel. But p=4,t=.2 has F_4(π)<−.55: the first five terms give 1−2 exp(−.2)+2 exp(−3.2)≈−.555937, and the absolute tail from |n|≥3 is smaller than 2 exp(−16.2)/(1−exp(−35)) by monotonically increasing fourth-power differences. Thus a naive positive bond-weight classical spin interpretation is unavailable for this parameter, despite the perfectly positive constrained link-current measure. This does not invalidate the worm experiment or exclude universality; it identifies which Fourier-dual arguments require extra care. Twelve kernel checks are included.

## 2. Actual compact quantum dynamics reproducing the path-sum state exactly

On the cubic link lattice fix charge q=GE and harmonic winding, with integer E. Let S_p add the boundary of one oriented elementary plaquette; these are genuine compact Wilson loop shifts and preserve q. Within a connected component define π(E)=Z_q^−1 exp(−t Σ_l |E_l|^p). Choose local oriented transition rates r(E,E±∂p)=γ min(1,π(E±∂p)/π(E)). Ratios depend only on the four plaquette links, and detailed balance is exact. Let L be the continuous-time Markov generator acting on configuration functions and D=diag π. Define the actual Hermitian quantum operator

    H_RK = −D^(1/2) L D^(−1/2).

Its offdiagonal element for a transition is −γ exp(−|Δcost|/2); the diagonal is the sum of outgoing rates. This is a bounded finite-rate local term on each plaquette, positive semidefinite, and gauge-preserving. In each sector its exact ground vector is ψ_q(E)=√π(E), with energy **zero**. Indeed H_RKψ_q=0 follows from L1=0 and the quadratic form is nonnegative by detailed balance. This holds for every accessible q, even when its repair partition Z_q is exponentially smaller than the neutral partition.

Therefore the classical free-energy source price −log Z_q/Z_0 is not the static quantum ground energy cost of this natural local quantum completion: the latter is identically zero for all q. A source penalty can be added, or a different quantum kinetic Hamiltonian chosen, but it is not fixed by the path-sum normalization. This is an exact distinction rather than a speculative numerical failure.

36 compact open-strip exact diagonalizations use N=2,3,4 plaquettes, cutoffs M=3,2,1 respectively on the integer loop coordinates, t=.2,.7,p=1,2,4, and neutral vs opposite charges across the bottom path. Every Gauss identity and RK ground equation passes. The finite cutoff drops moves outside the allowed domain, preserving detailed balance. In the N2,M3,p1,t=.2 example the classical source cost is .10351447, whereas the neutral/charged ground energies are 3.1e−17 and 1.45e−16; nonzero excitation gaps .291073 and .289272 respectively. These are illustrative finite models, not 3D thermodynamic evidence.

There is a meaningful quantum kinetic quantity from the same ensemble: a charge hop adding a local link to the chosen string maps E_r→E_r+e_l. Its matrix element between normalized RK ground states is the Bhattacharyya overlap Σ_E √[π_r(E)π_(r+1)(E+e_l)], generally below one. Explicitly for p=2 this equals exp(−t/4) Z_(r+1/2)/√(Z_r Z_(r+1)), where the midpoint path has a half-flux increment on that link; completion of the square gives the factor. Six four-plaquette tests compute overlaps along all four hops, with the p2 midpoint identity agreeing to 1e−12. In a finite spectral-gap isolated-sector limit, a supplied weak matter hopping term projects to this attenuated hopping amplitude at first order. It is not a static potential or proof of a weak-coupling 3D matter mass.

## 3. Exact fixed-rate spectral discriminator for the physical transverse electric field

Take a normalized transverse Fourier link probe u in nonzero momentum k, and f(E)=u†E−⟨u†E⟩. Its quantum excitation fψ_q has zeroth spectral moment m_0=Var_π(f), and first moment

    m_1=⟨fψ_q,H_RK fψ_q⟩
       = (1/2) Σ_E π(E) Σ_(p,a=±1) r(E,E+a∂p)|f(E+a∂p)−f(E)|²
       ≤ γ ||C u||² = γ λ(k).

Here C is the link-to-plaquette coboundary and λ(k)=4Σ_j sin²(k_j/2). The inequality is exact for all p,t, fixed local γ, volume and flux cutoffs with dropped moves. It does not assume Gaussian field fluctuations. It is the Dirichlet form and uses only the fact that an elementary local conserved repair changes the Fourier electric probe by one discrete curl.

Suppose the static Coulomb-like loop phase exhibits a nonzero normalized transverse variance floor m_0(k)≥c>0 at small k. Then its positive spectral measure satisfies

    mean excitation frequency ≤γ λ/c,
    fraction of electric spectral weight at Ω≥a√λ ≤ γ√λ/(ac) → 0.

The second inequality is Markov's inequality on the spectral measure. Thus a positive fraction of this probe's normalized weight cannot form an acoustic Maxwell pole in the natural fixed-rate RK completion when such a variance floor holds. The dominant response is parametrically softer; this is not a proof of an isolated quadratic pole or a no-go for all quantum dynamics. If m_0 shrinks, the quantitative conclusion must be reevaluated. A uniform covariance floor in the actual 3D integer ensemble is **not proved** here. This conditional result is a direct physical discriminator for a classical Coulomb-phase statistic, including the kind studied in Pass 13162.

For comparison the noncompact continuous Gaussian conserved-flow measure exp(−t||E||²) has exactly m_0=1/(2t) for transverse unit probes. Choose local plaquette-mobility Langevin dynamics with stationary Gaussian; its drift on a transverse mode is −2tλ and its diffusion coefficient 2λ. The associated RK Hamiltonian has a single line under the linear electric probe at frequency 2tλ exactly. For a genuine Maxwell quadratic Hamiltonian instead, the acoustic line is v√λ and its ground electric variance is v√λ/2. Both can have a divergence-free electric field, but the static covariances and actual gap scaling differ. At L=1024,t=.7,v=1, the RK line is 5.27092e−5 while Maxwell line .00613591, ratio .00859028 at fixed coefficients. This noncompact example is exact and exhibits why a classical free-energy Coulomb law is not the full quantum vacuum. The finite compact ED explicitly verifies the spectral Dirichlet identity, inequality and complete spectral moments in every tested sector.

## 4. Remaining mechanism

The pass13162 conserved link flows and its Wilson gauge simulation are different mathematical ensembles. An independent 3+1 quantum gauge path integral can instead sum conserved integer plaquette surfaces via character expansion; its transfer matrix supplies a genuinely different electric Hamiltonian and magnetic Wilson term. Those dynamics, rather than the classical link-current free-energy cost alone, would need to be selected by the native exchange law. The present RK completion shows exactly how a natural locally reversible repair sum can fail the quantum-force/acoustic test. Independent aggregation does yield a rigorous quadratic entropic price, but this does not select the required quantum Hamiltonian. No fixed-beta compact photon, full non-Abelian universality, or derived gravity/MOND follows. All controls preserve the distinction between static repair probability, coherent quantum spectral response and source dynamics.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
