# Isotropic periodic compact gauge test: exact winding sectors, magnetic helicity and transverse spectrum

Prior `photonlimit` certified open 3×3×2, which is a transverse refinement but not an isotropic periodic cube. Here the actual spin-one truncated neutral periodic L=2 cube is tractable after exact winding selection. This is a finite isotropic diagnostic, **not** L→∞. It additionally tests electric winding, magnetic helicity and local photon response in the *same* physical system. Helicity as a flux-order parameter has primary precedent in [Vettorazzo & de Forcrand 2003](https://arxiv.org/abs/hep-lat/0311007) and [their extended compact U(1) study](https://arxiv.org/abs/hep-lat/0311006), in Euclidean formulations; our test is a zero-temperature Hamiltonian curvature in a truncated quantum-link system. We also use the quantum-link context from [Chandrasekharan & Wiese](https://doi.org/10.1016/S0550-3213(97)80041-7).

## Exact physical periodic basis

For L=2 there are 24 distinct oriented positive links on eight vertices. Each pair of neighboring vertices has two physical periodic links pointing along positive lattice axes from the two endpoints (they must NOT be identified as one unoriented edge as on the previous open cube). Let (a,bin{-1,0,1}) be their electric integers and (d=a-b) the net current on the corresponding single cube edge. The 12 net currents obey a rank-seven incidence constraint. Enumerate the five integer co-tree coordinates in [-2,2], solve the tree currents exactly by a unimodular incidence submatrix, and discard |d|>2. There are 767 allowed net-current vectors. For each axis a winding sector W fixes the sum of the four (a)'s on one transverse cut; Gauss makes that sum independent of cut.

Counts from the exact four-link convolutions:

* Neutral configurations across all 729 windings: 5,756,661.
* W=0: 146,343.
* W=(1,0,0): 111,264.
* W=(2,0,0): 50,130.
* W=(1,1,0): 84,912.
* W=(1,1,1): 65,088.

All periodic plaquette shifts have zero Gauss divergence and zero winding. The zero-winding graph has 17 connected components: the principal component has 146,327 records, plus 16 isolated frozen records. All components are included in its actual minimum certificate. The four tested nonzero windings are each connected. Sign flips and cubic permutations give the same exact sector count. The verifier checks every generated record for physical Gauss and winding and every allowed plaquette transition for exact presence in the target basis. It does not diagonalize all 729 sectors, hence the claimed ground is the zero-winding minimum and comparison minima of the four chosen classes, not a proof of global ground across all windings at arbitrary L.

Use M=2H=sum E_l²-K sum(T_p+T_p†) in numerical results (U=1). Each sector uses the exact positive-integer proxy/tree certificate from photonlimit: Collatz-Wielandt and Rayleigh quotient give certified lower and upper ground energy, weighted tree bound gives certified second-energy lower and normalized-vector residual. Isolated states are checked by their exact diagonal. For example at K=2 the zero-winding energy belongs to [-30.0809250743777,-30.08092507230671], and second-state lower energy is -30.07148172555424.

## Electric winding gaps, not inferred from a transverse probe

For a strictly quadratic Maxwell Hamiltonian with uniform effective electric coefficient Ueff in M units, a winding W has energy Ueff |W|²/(2L). The exact winding gaps (M units) here are:

| K | W=1 axis | Ratio W=(2,0,0) | Ratio (1,1,0) | Ratio (1,1,1) |
|---:|---:|---:|---:|---:|
| 1 | 1.14428267 | 3.66910589 | 1.94355616 | 2.84857984 |
| 2 | 1.83073084 | 3.89729305 | 1.95954954 | 2.88582957 |
| 4 | 3.45653471 | 3.86333226 | 1.95443659 | 2.86883980 |

Ratios compare with exact quadratic values 4,2,3, respectively. At K=2 the fundamental gap lies in [1.8307308392236,1.8307308437909]. The certified intervals for ratios strictly exclude exact Maxwell quadratic equality in this finite model. They approach within a few percent at intermediate K, not an inferred continuum extrapolation. The W=2 cost is below four times W=1 at all tested couplings (no claim of attraction versus independent fluxes, which would require comparison with twice the W=1 gap).

For comparison an **untruncated rotor** admits a simple all-L harmonic sandwich: choose an integer cycle current (e_W) of winding W and write its orthogonal harmonic part (h_W) with constant link component W_a/L². In angle representation a sector state is (e^{i e_W A}u(A)) with u in zero winding. Since the remaining derivatives and (e_W-h_W) are orthogonal to harmonic vectors, the gradient energy splits off (U ||h_W||²/2=U|W|²/(2L)). Pointwise diamagnetic kinetic inequality on the quotient makes the remaining energy at least the W=0 ground energy; |u| is zero-winding and gauge invariant. For W with |W_a|≤L², choose distinct straight unit cycles along each axis; their integer shift is a unitary multiplication and commutes with the magnetic potential, giving an upper bound (U L sum|W_a|/2) on the cost by the charge-even zero-winding ground. This exact rotor comparator does not imply the truncated-model bounds, because winding shifts in a finite link basis are partial rather than unitary.

## Actual winding insertion and coherent geometry deformation

The verifier enumerates all simple oriented physical loops of length 2,4,6 with winding +x. Count 4,16,128, respectively, including distinct parallel link labels. Each acts by a product of allowed truncated link shifts on the actual W=0 rational ground proxy; no winding-sector ansatz is supplied. Ineligible saturated configurations are annihilated, and every successful electric record is found in the W=1 basis. Coherently sum all paths of each length. Three resulting vectors define an exact integer Gram and Hamiltonian matrix. Generalized Ritz coefficients are rounded onto an integer grid and their variational energies recomputed as an exact rational Rayleigh quotient.

For K=2, including paths through length 2,4,6 gives successive W=1 gap upper bounds 2.21323836, 2.04002488, 1.99239529 (true ~1.83073084). Thus coherent longer winding routes improve the insertion substantially without inventing an independent W=1 reference state; even three such coherent geometry shells are not exact. This is a finite trial construction, not a proof that L-dependent coherent routes achieve a 1/L winding cost. Its full integer Gram entries depend on the rounded proxy, so cross-platform replay should compare Rayleigh energies and positivity checks, not require identical bit strings if the numerical eigensolver supplied different sub-roundoff weights.

## Magnetic helicity from the same actual graph

Apply global xy twist φ by multiplying every oriented xy plaquette creation by exp(iφ/L²), its inverse by the conjugate. E''(0) is the zero-temperature magnetic helicity curvature. In the positive real ground sector of M, the derivative is i times a real skew matrix, and charge conjugation makes the derivative probe exactly odd. Hence

    E'' = <M''> - 2<M' ψ,(M-E0)^(-1)_perp M'ψ>.

The inverse is evaluated on the odd subspace; the prior exact excited-energy lower certificate bounds its norm. Numerical CG is only a candidate, and the integer rounded solution has an exact rational residual of the first-order shifted inverse. Ground-vector, shift and residual errors plus the direct diamagnetic expectation are propagated into a genuine rational enclosure. At K=2:

    diamagnetic     .823768437689
    paramagnetic    .028246939496
    E'' estimate    .795521498193
    E'' enclosure   [.795510372275,.795532624111].

Independent complex ED twisted energies at φ=.02,.01 give curvature differences .795517657295 and .795520537622 with expected small finite-difference biases. All three correspond to the same Hamiltonian ground.

### New graph-cycle proof of finite magnetic stiffness

Let ψ_i>0 be the exact real ground amplitudes in the dominant zero-winding component, and C_ij=−M_ij ψ_iψ_j>0 on allowed configuration graph edges. The exact ground-state transform of the twisted Hamiltonian gives

    <ψu,(M(φ)−E0)ψu> = sum_edges C_ij |u_i−e^{i a_ij φ}u_j|²

for the plaquette shifts a=±1/L² on the selected plane orientation and zero on others. The normalized minimizer has u_i=1+O(φ) at φ=0 since the ground is isolated. At quadratic order the real derivative does not reduce the imaginary term, so

    E''(0) = 2 min_θ sum_edges C_ij (a_ij+θ_j−θ_i)².

This expresses helicity as the weighted squared distance of a genuine exchange phase cochain to gradients. On any closed configuration cycle with phase Φ=Σa, Cauchy-Schwarz gives

    E'' >= 2 Φ² / sum_cycle 1/C_ij.

Several edge-disjoint cycles give additive lower bounds. This proves strict positive finite stiffness whenever a cycle with nonzero flux exists in the actual positive ground component. On the periodic cube, apply each xy plaquette in an entire plane once from E=0: partial sums are the boundary of a subset of that plane and remain within |E|≤1, the final sum vanishes, yet the accumulated phase is φ. There are four cyclic orderings in either xy plane, giving eight edge-disjoint actual closed walks. We calculate an explicit positive rational lower stiffness using only the positive proxy and its certified vector error to lower-bound each true amplitude. The same mechanism gives a strictly positive finite-L result on a wrapping L×L plane if the actual positive ground component contains those sheet-prefix records (ground selection must still be proven for larger L). It gives no volume-uniform lower bound: the individual amplitudes along a macroscopic sheet path may become very small.

The loop holonomy also obstructs removal of any twist other than φ=2πn by configuration rephasing. At φ=2π the exact rational link rephase certificate solves Cα equal to the uniform xy quarter-unit twist with a Dirac plaquette correction −4 in each plane, in units π/2. Thus the 2π period is real. The finite ground energy is strictly greater than E0 at nonintegral flux quantum, by equality conditions in the exact graph energy expression, irrespective of whether the model has a large-volume Coulomb phase. This explains why merely seeing positive finite helicity is insufficient.

## Isotropic transverse spectral response and the three-way Maxwell test

The periodic curl CᵀC eigenvalues are 0^10, 4^6,8^6,12^2. We choose the explicit integral x-directed cosine mode alternating in y (unit κ=2 after normalizing f). The same actual zero-winding ground, rational complex-resolvent certificate, Ward first moment, and frequency-scaled Jensen criterion give, at K=2:

    χ_M(2) in [.140023407452,.140023415536]
    χ_M(4) in [.110922086974,.110922090759]
    Z mean ~.0849895463
    Var Z >= .000208118768677
    Energy-weighted P(ω/κ in [2.616123460898,4.746820608364]) >= .84066994
    Raw band spectral residue / κ >= .145890780707.

This is a finite periodic isotropic result, and the strictly positive Jensen width again excludes exact one-frequency response.

Now compare the independent observables against the Maxwell effective Hamiltonian. In the convention M coefficients Ueff,Keff, harmonic flux energy is Ueff W²/(2L); global magnetic flux twist energy is Keff φ²/(2L). Thus Ueff=2L ΔE_axis, Keff=L E''φ. A Gaussian Maxwell medium would have velocity sqrt(Ueff Keff), while a single transverse mode gives the same velocity through sqrt(1/x−1), where x=κ²χ_M(κ)/(2m1). On this actual L2 system:

    Ueff_M in [7.322923356894,7.322923375164]
    Keff_M in [1.59102074455,1.591065248222]
    c_harmonic in [3.41334483631,3.41339257890]
    c_probe-surrogate in [3.28118157901,3.28118169774].

The intervals are disjoint (roughly 4% finite-box mismatch). The latter is explicitly only a single-pole surrogate because width is nonzero. This cannot falsify an emergent continuum Maxwell medium; it falsifies an exact one-parameter Gaussian identification *on this box* and supplies a harder isotropic refinement criterion. Both harmonic stiffness scaling and local spectral concentration must agree in the limit, not merely individual transmission or finite susceptibility.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python isophoton.py. It rebuilds the actual 5 physical winding sectors for K=1,2,4, checks every integer graph certificate, performs the periodic spectral and twist rational inverse certificates, two independent finite magnetic twists, winding-path Ritz tests and sheet-cycle stiffness proof. Numerical eigenvalue proxy and rational interval widths may vary across platforms; compare physical intervals/estimates and independent positivity/rigorous assertions, not exact rounded proxy Gram matrices. No isotropic large-L photon or physical fine structure constant is derived.
