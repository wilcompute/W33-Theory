# Paired detuned charge paths and a scale-matched reciprocal gauge comparator

Four new standalone replay modules:
```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python paired_path_gauge.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python paired_quantum_link.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python paired_cone.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python spin_oscillator.py
```

The preceding native heavy Cayley parent generated, without a separately supplied electric or Wilson coefficient, the leading finite-spin terms (normalized U=S^+/(S+1/2))

    κ = (6/49) t²/[J(S+1/2)²],
    K = (33/235298) t⁴/J³,

where H_E=κ Σ E² and H_B=+K/2 Σ(W+W†), favoring π in the weak rotor comparator. Its primitive matter speed was order t, much faster than c_g=√(2κK)=O(t³/[J²(S+1/2)]). The previous spin-half mixed staggered light calculation also gave a positive ring but deliberately eliminated its mobile charge below Δ.

We sought a different way to slow a charge while preserving coherent mobility and avoiding the large order-t² inter-composite repulsion of strongly bound constituents. This pass constructs a charge-one mediator path with exact parity selection, tests its reciprocal finite-spin realization, homogenizes its leading electric backreaction, and exhibits a consistent **conditional** common-cone scaling. The parent Hamiltonian, local spatial architecture, paired ±Δ orbitals and spin representation are supplied. No physical chiral spectrum or fixed-coupling many-body Maxwell phase is claimed.

Repo search at fa00457ed719165b7ff4966e73e16cdf30b04f15 identified the already established strong-coupling composite CAR mechanism in analysis/rocky_toe_replays/torus_code_and_local_clocks_20261231/photon_binding.md, and relativistic trion comparator in analysis/rocky_toe_replays/complex_completion_autonomy_20261231/trionrel.md. The latter explicitly reports the large second-order repulsion between bound trions and notes the unresolved common cone. Here the slowed carrier is a **single charge-one fermion transferred through two particle/hole mediator branches**, not an N-constituent bound state. Primary literature context: [Wiese, Quantum Link Models and D-Theory](https://arxiv.org/abs/2107.09335), and [Roy, Juričić and Herbut, emergent Lorentz symmetry near quantum critical points](https://arxiv.org/abs/1510.07650) (conditional continuum one-loop flow, not a microscopic proof for this model).

## 1. Exact charge-one geometric tunnelling with no constituent binding

Retain one low orbital at each end of an N-link path, and two distinct intermediate orbitals per intermediate site. One branch has onsite energy +Δ and is empty in the reference state; the other has energy −Δ and is filled. Both have identical elementary hop scale t and use the same physical quantum link on each bond. At half filling there is one low fermion on either endpoint. No multi-particle bound cluster is supplied.

In a fixed unitary-link background, consider one intermediate chain, length ℓ=N−1:

    H_+=ΔI−t Adj(P_ℓ),  H_−=−ΔI−t Adj(P_ℓ).

Alternation D=diag(1,−1,…) gives H_−=−D H_+ D. Define d_0=1, d_1=Δ, d_ℓ=Δ d_(ℓ−1)−t² d_(ℓ−2). For Δ>2|t| the mediators are uniformly gapped. The zero-energy Schur diagonal self-energy from the paired branches cancels exactly, while the endpoint off-diagonal terms add for odd N and cancel for even N:

    T_eff(0) = −2t^N/d_(N−1)   (odd N),
               0                (even N).

This yields arbitrary geometric tunnelling order while the local degree, primitive t and Δ stay fixed. For odd N the transferred electric phase is the Wilson product of the N actual fine links.

### Exact reciprocal finite-spin path calculation

At reference E_e=+1/2 along the path with its low fermion on the left, fix the Gauss charge baseline. For every Fock configuration the E_e's are determined by the cumulative occupation deviation from this baseline, and all spins are enforced to lie in [−S,S]. Moving the low charge to the right changes every link from +1/2 to −1/2. At leading order N every edge must be used exactly once. The link ladder amplitude at midpoint zero is exactly one under the native normalization. Thus the shortest paired-branch transfer is

    -2t^N/Δ^(N−1) for odd N, exactly zero for even N.

The replay verifies all lower-order off-diagonals are zero and the first possible coefficient using the actual CAR signs and diagonal virtual resolvent. Complete finite-sector spectra at t/Δ=.05,.1,.2 confirm the finite-order transfer, including reciprocal electric changes.

| N | S | Physical Gauss states | Leading signed offdiag coefficient |
|---:|---:|---:|---:|
|3|1/2|18|−2|
|4|1/2|54|0|
|5|1/2|162|−2|
|5|3/2|250|−2|
|5|17/2|252|−2|
|6|3/2|900|0|
|7|1/2|1,458|−2|
|7|5/2|3,430|−2|

For N=5, t/Δ=.05, S=1/2, the exact half splitting divided by t^5/Δ^4 is 2.00498725; for N=7, S=5/2, the analogous ratio is 2.01508596. The calculation is an actual dynamical-link microscopic path with supplied branch energies, not merely a phase assigned to precomputed hopping.

### Even paths are exactly blocked by projective symmetry, beyond perturbation theory

Let C be particle-hole combined with interchanging the +Δ and −Δ intermediate orbitals and multiplying each annihilation by (−1)^site. It sends E to −E and preserves the Gauss sector because the reference E is +1/2 (the cumulative occupancy complement sends it to −1/2). Let R be spatial reflection, reversing the E list with a minus sign, and preserving the branch labels. Both commute with the full finite Hamiltonian. On the underlying Fock algebra, C and R differ under composition by number parity for odd N and the same CAR automorphism for even N. Their scalar sign can be evaluated on the vacuum: C sends vacuum to the fully occupied state, and the orbital reflection has determinant −1 (one endpoint swap; every paired intermediate-site swap contributes +1). On the N-particle half-filled physical sector,

    RC = (−1)^(N+1) CR.

For even N, every eigenvector of H and R has an orthogonal partner of the same energy and opposite reflection eigenvalue. Hence the endpoint pair is exactly degenerate, not merely unmixed at its first expected order. For odd N the projective obstruction is absent. The replay constructs both signed Fock permutations explicitly and checks all commutators and the projective sign through the largest physical sector; even N=4,6 spectra are double to numerical tolerance. This is not a generic statement about any detuned path or any flux sector: the paired architecture, reference half-flux, and reflection symmetry are essential.

### Why this avoids the old composite contact obstruction

A connected elementary virtual diagonal history involving two distinct retained sites whose distance is at least N must span at least N links. Returning the link configuration requires each traversed link to have total signed flux change zero, thus at least two traversals. Such a direct two-retained-site diagonal term cannot occur before order 2N. This counts elementary local hops, not effective ring steps. Lower-order connected terms may dress the one retained orbital and its nearby electric links, and Gauss law may give genuine long-range gauge interactions; neither is an independent short-range direct density repulsion of the bound-composite sort. This is an exact support selection, not a bound on the perturbation series' convergence or a no-interaction theorem.

## 2. The paired backtracking repair of electric stiffness

For a single retained orbital of occupation n, sharing one spin link with an empty +Δ orbital and filled −Δ orbital, initially only one first hop is permitted: into the empty orbital if n=1, or out of the filled orbital if n=0. With flux orientation chosen to increase E when n increases, the exact second-order energy is

    −(t²/Δ)[1 − (E+(1−2n)/2)²/(S+1/2)²].

The E² coefficient is **independent of n** and positive. Only an occupation-dependent linear E term remains, plus constant. The full three-mode CAR/Gauss Hamiltonian satisfies the exact local particle-hole spectral relation H(n,E) ~ H(1−n,−E) at all t, so its even-in-E response is occupation-independent for this single link even beyond perturbation theory. The replay exhaustively checks the available spin cuts S=1/2,1,2,4,16,64 and every E eigenvalue, both occupations and four t values. Maximum exact particle-hole spectral difference: 2.67e−15. The one-hop norm yields the exact second-order coefficient. This is stronger than simply treating electric backreaction as a fitted term.

For large spin in the weak native rotor comparator, the characteristic electric spread is ℓ=(K/2κ)^1/4=O(√(ε S)), ε=t/J. The occupation-dependent linear E coefficient t²/(Δ S²) times E∼ℓ is smaller than the physical oscillator scale c_g by O(1/√(ε S)) when Δ/J is fixed. The leading E² response survives and can be homogenized. This scaling estimate concerns the controlled Gaussian electric window, not an unconditional uniform bound on all many-body flux states. Multi-link higher-order density/field couplings remain to be controlled.

## 3. An odd-path π-flux lock and a conditional common cone

Use the existing fine cubic weak rotor sector, and put retained matter orbitals on the sublattice with spacing N, inserting the two paired branches on each coarse nearest-neighbor path. Extra mediator orbitals are supplied only along those paths; the native heavy sea remains on the fine lattice. The native positive Wilson coefficient favors π on each fine plaquette in the classical rotor limit. A coarse square encloses N² fine plaquettes, so its Wilson product is (−1)^(N²). Thus **odd N both enables the paired path and inherits π flux**; even N is blocked in the reflection-symmetric path control and encloses trivial flux. The coarse matter π background need not be supplied independently if the fine gauge vacuum is indeed the corresponding weak rotor state. This is not a proof that the interacting fine vacuum selects that state.

The frozen coarse π-flux bare matrix is represented by three mutually anticommuting signed shift operators on an eight-orbital cell. At k=(π/2,π/2,π/2) the exact Schur complement vanishes and the complete decorated system has eight zero-energy eigenstates. The energy derivative of the paired Schur complement is a scalar, since off-diagonal energy derivatives cancel for odd N. With z=6,

    Z = [1+2 z t²(H_+^−2)_11]^−1,
    c_m = 2N Z (2t^N/d_(N−1)).

The factor N converts from coarse coordinate to physical fine spacing. The full Bloch matrices through N=7 (296 orbitals) are diagonalized at the node and nearby momenta for t/Δ=.1,.2,.3. Exact zero-node residual <1e−12; slopes agree with the analytic formula within 0.1% at the tested finite displacements. Even N gives exact flat zero bands in this paired frozen comparator. This is vectorlike, not a mirror-free Weyl regulator.

### Homogenizing the actual generated electric coefficient

The paired endpoints supply additional κ_light=t²/[Δ(S+1/2)²] on precisely the two endpoint fine edges of every coarse path. Relative to the uniform native heavy κ_0, the ratio is 49J/(6Δ). In a periodic N³ fine cell let f_e=κ_e/κ_0 and solve the electrostatic cell problem

    min Σ f_e E_e² subject to div E=0 and mean E fixed.

Equivalently, the reciprocal conductivity network 1/f_e is solved with a prescribed macroscopic field and periodic corrector, and its effective conductivity inverted. Cubic symmetry forces the effective κ to be scalar. For Δ=J:

| Path N | κ_eff/κ_0 |
|---:|---:|
|3|1.083427922815|
|5|1.017708127998|
|7|1.006414987169|
|9|1.003012048949|

The exact finite linear systems enforce divergence and isotropy to 1e−10. Independent quadratic Bloch curl matrices for N=3,5 have exactly the expected gauge nullity and two acoustic eigenvalues, both converging to κ_eff/κ_0 times q² after removal of 2κ_0K. This is a homogenized **quadratic** gauge comparator, not an exact compact interacting spectral pole.

### Matched scaling and fixed finite parameter examples

Writing ε=t/J and holding Δ/J constant, one finds in the weak limits

    c_g = √(2κ_eff K)
        = J ε³/(S+1/2) √[(12/49)(33/235298) f_eff],
    c_m ∼ 4N J ε^N (J/Δ)^(N−1).

The conditional matching S+1/2 ∝ ε^(3−N) leaves εS→∞ if N≥5, so the dimensionless Gaussian gauge coupling squared √(κ_eff/K)=O(1/(ε S))→0. The spin can be rounded to the nearest half-integer. This provides a common-cone **asymptotic construction** at the effective level without demanding primitive matter hopping and gauge circulation have the same order, and without an enormous bound-cluster repulsion. It does not derive why S, N or Δ would take the matching values: the matching is selected, not autonomous. Both physical speeds vanish in the unrescaled limit and the dimensionless gauge interaction also weakens.

Fixed finite supplied detunings equal to plausible native energy scales improve the resource scale of the comparator (no assertion that those supplied branch orbitals have themselves been derived from the native levels). Examples:

| N | Δ/J | t/J | matched spin | c_m/J | √(κ_eff/K) | formal speed mismatch |
|---:|---:|---:|---:|---:|---:|---:|
|5|16|.05|7704|9.53591e−11|.07693|1.90e−5|
|5|28|.1|18047|3.25348e−10|.01640|2.00e−6|
|5|28|.2|4513|1.04075e−8|.03280|1.78e−5|

These are finite nonzero parameters in the quadratic/frozen comparisons. The numerical mismatch is from spin rounding only, not the error in the complete microscopic theory. Higher-order coefficients, actual quantum gauge corrections to the matter velocity, and full many-body thermodynamic stability can exceed those small figures. The much larger-spin examples also stored in JSON have floating-precision rounding flags.

## 4. Beyond formal Gaussian expansion: actual finite-spin oscillator with spectral bracketing

For a single divergence-free plaquette, the electric configuration is an integer circulation m∈[−S,S]. In the positive native Wilson background rephase m→(−1)^m to make the hopping negative. The exact normalized ring matrix element between m and m+1 is

    [1−(m+1/2)²/(S+1/2)²]².

Hence the actual supplied-order spin Hamiltonian is tridiagonal with diagonal 4κm² and off-diagonal −K/2 times this factor. Full spectra through spin 524288 (1,048,577 states) are calculated by tridiagonal eigensolvers without any rotor replacement.

For two adjacent plaquettes the circulation coordinates (m_1,m_2) obey |m_i|≤S and |m_1−m_2|≤S, with full size 3S²+3S+1. The exact electric metric is

    G=[[4,−1], [−1,4]].

The ring amplitude for increasing m_1 is [1−(m_1+.5)²/(S+.5)²]^(3/2)[1−(m_1−m_2+.5)²/(S+.5)²]^(1/2), and similarly for the other direction. We bound the full low spectrum even when the Hilbert space is enormous. Shift the Hamiltonian by +2K. It equals a positive weighted graph gradient plus a potential at least κ m^T G m (the difference is the missing/attenuated hopping weights). Retain the square |m_i|≤M. Dropping every positive crossing edge gives a direct-sum Neumann lower bound; exterior spectrum is bounded below by 3κ(M+1)². Restricting the original diagonal and all interior edges gives a Dirichlet upper bound by min-max. If the exterior floor exceeds the desired Dirichlet eigenvalues, the two finite matrices bracket the **actual complete** finite-spin spectrum.

Set c=√(2κK), ℓ=(K/2κ)^1/4, x=m/ℓ. On any bounded x domain the rescaled form tends to

    H/c → −(1/2) Δ_x + (1/2)x^T G x.

The two frequencies are √3 and √5 in c units. The leading spin-ladder amplitude attenuation contributes at relative order ℓ^4/S² = K/(2κS²)=O(ε²) and vanishes as ε→0, while εS→∞ ensures ℓ→∞. For fixed finite number of loops, form convergence can be justified by sampled smooth oscillator trial states (upper bound), uniform potential confinement and positive local gradients (compactness/liminf after interpolation); no infinite-volume convergence is implied. In the actual bracketing computation:

| ε | Spin S | retained states | maximum normalized bracket width | maximum error to oscillator levels |
|---:|---:|---:|---:|---:|
|.3|500|441|6.13e−14|.90856|
|.15|5000|2025|2.58e−14|.16117|
|.05|50000|6241|1.69e−14|.04743|
|.02|300000|14641|1.15e−13|.01967|
|.01|1200000|29241|2.81e−13|.00982|

Largest full sector 4,320,003,600,001 states. The cutoff bracket is a rigorous min-max comparison of matrices; quoted extremal eigenvalues within it use floating sparse eigensolvers, not interval-certified numerics. This advances the quantum spin-to-rotor part beyond a classical harmonic expansion for a finite geometry; it does not supply a thermodynamic photon spectral pole, full native higher-order Hamiltonian control, or Coulomb-phase proof at fixed nonzero couplings.

## Remaining decisive tests

1. Prove a volume-uniform effective Hamiltonian expansion (or a quasi-local dynamical comparison), especially since the common cone scale is much smaller than primitive t and scalar higher-order terms alone are not sufficient.
2. Include the actual reciprocal quantum gauge dynamics on a periodic retained-fermion network, not merely separate exact open-path and frozen Bloch controls. Determine if the inherited π vacuum and vectorlike branches survive interactions.
3. Derive the paired ± detuning and selected representation spin S from native constraints rather than choosing them to obtain the scale match; explore whether infrared velocity renormalization can remove matching tuning at nonzero coupling.
4. Establish photon stiffness and spectral residue uniformly in 3D volume at fixed finite parameters. Higher-form winding constraints and few-plaquette harmonic convergence do not imply this.
5. Remove mirror modes or derive anomaly-free chiral matter while retaining this geometric slowdown, and verify that any finite-density charge interactions arising beyond order 2N do not destabilize the Dirac critical point.

Replay note: spin_oscillator.py uses a full tridiagonal matrix with up to about one million rows and sparse extremal solves on at most 29,241 retained states. It needs SciPy; set BLAS/OpenMP threads to one, and allow tens of seconds on a typical workstation. Spectral comparisons use explicit tolerances, not exact cross-platform floating-point equality.
