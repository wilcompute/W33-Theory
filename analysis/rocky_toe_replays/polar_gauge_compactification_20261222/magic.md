# Dynamical cycle selection for a D4 magic sentinel

Intake master 3cae79b0ad63e15315b577f5aa78020e0d9a2190, building on the signed-mediator spectral sentinel of all_rank_polar_20261222/magic.md and the disorder-herald audit of microscopic_polar_exchange_20261222/magic.md. The previous construction supplied one Hamiltonian nine-cycle. Here a fermionic filled-band energy selects the cycle globally without inserting a particular edge pattern; a geometric orientation auxiliary selects its magic-compatible orbit without fixing either direction. Primary context: [spectral trace/determinant methods](https://doi.org/10.1007/s11005-024-01812-0), [qutrit magic distillation](https://arxiv.org/abs/1202.2326). The finite model/proof below is explicit; no priority claim.

## 1. Dynamical graph rather than a chosen cycle

Use the actual 3×3 D4 complementary-rook cell, in its equivalent rook coordinates (9 vertices, 18 possible edges). At each possible edge place a binary selector n_e. For every fixed selector configuration, construct the oriented signed incidence B_n (inactive rows zero); orientation sign is a mediator basis gauge, not a preferred spatial axis. An independent fermion selector species has one-particle Hamiltonian

 H_s(n) = [[0,h B_n†],[h B_n, Δ I_18]],   h,Δ>0.

Fill exactly nine of its 27 modes. For any graph the occupied lower band has one level for each vertex Laplacian eigenvalue L: (Δ−sqrt(Δ²+4h² L))/2, including zeros; all other levels are at least Δ. Thus the Slater ground state is unique even for singular B (all nine lower levels filled). Add U Σ_v (degree_n(v)−2)^2. This term is local on the four edge bits incident at each vertex. It favors the degree-two manifold without specifying a connected component or cycle. For arbitrary invalid configurations E_s≥−h² Tr L/Δ≥−36h²/Δ, via sqrt concavity. Hence U>36h²/Δ suffices to place the selector ground in the degree-two manifold. This is a supplied microscopic penalty but uses no particular cycle.

Exact enumeration of all 2^18 selector words gives 68 two-factors: 48 connected nine-cycles, 18 with 3+6 decomposition, 2 with 3+3+3. No 4+5 here. Importantly the following all-coupling argument gives cycle selection without manually checking individual partitions.

## 2. Filled-band selection theorem at any positive h,Δ

For a length-l cycle its energy is lΔ/2−(1/2)Σ_k sqrt(C−D cos(2πk/l)), with C=Δ²+8h², D=8h². Write sqrt(x)=(1/(2π))∫_0^∞ t^(-1/2) log(1+x/t) dt (direct differentiation, zero at x=0). Factor t+C−D cosθ = a(t)(1−2r(t)cosθ+r(t)^2), with a positive, 0<r<1. Then the log determinant of the cycle is

 Σ_k log(t+C−D cos(2πk/l)) = l log a(t)+2 log(1−r(t)^l).

At fixed total vertex count all constants proportional to l cancel in energy comparisons. The finite shape-dependent correction to E_s(l)/l is therefore

 −(1/(2π))∫_0^∞ t^(-1/2) log(1−r(t)^l)/l dt.

This is positive and strictly decreasing in l at every h,Δ>0 because 0<r(t)<1. Thus one connected cycle of length n beats every proper decomposition of the same n into smaller cycles, irrespective of even or odd lengths. This selects all 48 actual connected nine-cycles, no explicit faciality, rooted direction or connectivity projector. The selected cell itself and degree penalty are supplied; the ring emerges from coherent matter vacuum energy. This is a finite analogue of an induced Casimir potential, not an experimentally measured vacuum law.

## 3. Select the affine-compatible orbit without choosing a cycle

The 48 cycles are not all equivalent for the previous Clifford decoder. Label a vertex "straight" if its two active incident edges run in the same rook direction (otherwise it turns). Enumerated the horizontal/vertical straight-count histograms: 12 cycles have (0,3) or (3,0), 36 have (1,2) or (2,1). The 12 form exactly the orbit of the previous canonical digit cycle under all 72 rook automorphisms. Each is an affine permutation of F3² (independent coordinate permutations in AGL(1,3)=S3 and optional axis interchange), hence a qutrit Clifford on computational labels. A covariant orientation auxiliary σ∈{horizontal,vertical} adds energy g times the number of straight vertices in the direction opposite σ. This nonnegative term uses only incident edge bits and σ, and transforms with the exchange of axes. It costs zero for the 12 desired loops with their appropriate σ, at least g for every other nine-cycle, and does not destabilize the previous selection against disconnected loops. There is no externally fixed σ and no individual preferred edge cycle. The Hamiltonian's ground configurations are transitive under the actual rook symmetry. This is not a derivation of the auxiliary orientation coupling from the full E8 algebra.

## 4. Independent quantum probe and combined gap

Add an independent species with exactly one probe particle, H_p(n) of the same signed-incidence form as H_s with its own h_p,Δ_p. Its lowest eigenmode on a connected nine-cycle has ℓ*=2−2cos(8π/9) and the exact pair χ4,χ5. The selector species is a filled Slater determinant, the probe species a one-particle state; they only share graph n. General weak-probe existence follows since probe energy is bounded below by −8h_p²/Δ_p (max graph degree4 ⇒ Laplacian norm≤8). Thus it cannot overturn a fixed positive selector gap for sufficiently small h_p.

Stronger explicit simultaneous choice: h=Δ=h_p=Δ_p=1, U=45, g=.1. Invalid graphs cost ≥45−36−8=1 while selected ground energy is negative. For degree-two graphs, rigorous radical intervals in the JS replay use cos(2π/9), cos(4π/9), cos(8π/9) as the three disjoint roots of 8c³−6c+1, bracketed with rational endpoints. Integer square-root enclosures yield:
- E_s(9) in [−8.1230925342,−8.1230920546];
- selector energy difference (3+6) > .11436871;
- combined selector+probe (3+6) gap > .08490477;
- combined selector+probe (3+3+3) gap > .53575146;
- probe higher-level gap > .22931323;
- selector one-particle promotion gap ≥1 (all nine lower levels filled).
Wrong σ costs ≥.1 on mixed loops, 3g on compatible loops. Thus a 24-dimensional joint ground space (12 compatible cycles × two probe modes) has a rigorously isolated gap >.084 in common energy units. This uses the same coupling for the probe as the selector, not an arbitrarily weak probe or a numerical diagonalization assertion.

On any ground state, even coherent superposition of loop sectors, measuring the edge bits identifies an actual compatible cycle. Classical lookup of its affine automorphism converts the probe vertex labels to those of the canonical digit cycle. Vertex herald succeeds with probability (1+1/sqrt(1+4ℓ*))/2≈.6230261, and the previously verified X measurement and conditional Clifford correction recover exactly |T> from the entire doublet. No chosen cycle at initialization, no dwell-time calibrated ninth-root pulse, no non-Clifford relabel. The signed incidence Hamiltonian, degree and orientation terms are microscopic inputs. Readout is conditional on the dynamically selected geometric record.

## 5. Small coherent dynamics and preparation boundary

A selector mixer −tΣ_e X_e and auxiliary mixer −u X_σ do not privilege an individual edge or direction. Their total operator norm ≤18|t|+|u|=ε. If ε<Γ/2 with Γ=.084, the low 24-state band stays isolated by Γ−2ε. Every eigenstate in that band has leakage norm to invalid H0 sectors ≤ ε/(Γ−ε), via its projected eigenvalue equation (including all independent matter modes). The selected 12 cycles have minimum Hamming distance six: the exact pair histogram is 12 at six, 18 at eight, 18 at ten, 12 at twelve, 6 at eighteen. A single-bit selector mixer cannot directly transition among these loop patterns at lower than sixth order. No all-order tunneling amplitude or unique selected superposition asserted; a symmetric Gibbs state gives equal probabilities on the orbit by covariance.

For any perturbed low-band eigenstate let δ=ε/(Γ−ε). The wrong-but-accepted magic projector annihilates the H0 ground space, so wrong probability before conditioning is ≤δ². Accept at least (sqrt(p_v)*sqrt(1−δ²)−δ)^2 when the parenthesis is positive, by the triangle inequality for the accepted instrument. Therefore conditional infidelity is bounded by their ratio. This is an ideal-readout and spectral-preparation bound, not a circuit fault tolerance threshold. At zero mixer one may upper-bound excited thermal weight by (dim/24)e^(−βΓ), with dim=2^19*C(27,9)*27≈6.63456e13; β=600 gives <3.58e−10. The bound is conservative, not a hardware cooling estimate. A finite thermalizing bath and specific annealing procedure remain unbuilt.

The two-site color symmetry of the selected magic references does not prove physical independence of multiple sentinel units: shared fabrication, flux or readout faults may remain correlated and the previous Galois obstruction still applies to a common uncalibrated phase orbit. The present result instead derives the formerly manually chosen loop from actual signed matter exchange, with a fully covariant classical orientation register and exact conditional extraction. It supplies a new physical-model primitive for independent calibration; not a domain-wall particle spectrum or full TOE.

Replay dec22y_magic.js enumerates every edge selector word, verifies the full 72-element affine loop orbit, exact selector distance histogram, and certified radical bounds via integer square roots. Replayed body passed in JS; root can execute published Node wrapper. No push by this worker.

## 6. The selected geometry has its own two hexagonal exchange sectors
Counting selector AND orientation bits refines the previous sixth-order lower bound. All 12 nearest edge-word pairs differ by six edges and flip σ, so exact minimum joint flip distance is seven. The nearest-move graph splits into precisely two degree-two components of six states each, hence two hexagons; each component alternates σ. Cross-component joint distances are eight (18 pairs) or eleven (18 pairs). Thus intercomponent mixing cannot start before total eighth order in elementary bit flips, whereas intracomponent mixing cannot start before seventh. These are exact selection/shortest-path lower bounds, not nonzero tunneling certificates. The JS replay now checks all joint distances and the two hexagonal components.