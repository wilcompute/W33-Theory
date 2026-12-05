# Strict-local gauge–matter scattering with a loop-sensitive reflection probability

This is a finite quantum-circuit control, not a continuum gauge theory. A single clock drives charge-neutral pair scattering and quantum electric flux, without postselection or a Gauss-law repair. Exactly matched counterpropagating matter speeds are a supplied control. Reflection still changes when the gauge dynamics changes.

## Five local layers per tick

On an open 2×6 strip, orient horizontal links rightward and vertical links upward. The electric basis on each link is E∈F₃. Each left/right matter channel (on the lower lane) holds either vacuum or charge ±1 with a two-state internal flavor. The constraint at each vertex is
`G_x=(div E)_x−q_x mod 3`.
All gates below commute with the diagonal G_x operators, on every sector, not only when G_x=0.

1. Swap left/right channels on each site. When both are occupied, replace that swap S by cos χ S−i sin χ I and multiply by (−1)^(f_1 f_2); use χ=π/4 for the site coin here. Total site charge is unchanged.
2. In parallel on rightward links, couple L_x with R_(x+1). Their dressed swap T exchanges the channels and replaces E by E+d, where d=q_right−q_left. Left charge and outward flux change by d; right charge and outward flux change by −d. Thus both local constraints are fixed. T is a Hermitian involution. If both channels are occupied, use cos χ(J) T−i sin χ(J) I times the same flavor phase. The quantity J=E+d/2 mod 3 is fixed by T, making the gate unitary even for flux-dependent χ. The flavor phase also commutes with T. The gates share no register, even when neighboring links touch the same geometric vertex.
3. Apply the electric phase exp(−i η [E≠0]) independently per link.
4–5. Apply exp[−i ξ(B+B†)] around each plaquette, where B shifts the four oriented electric fluxes by the signed boundary. The Gauss commutator vanishes because the boundary has zero divergence. Plaquette shifts commute; two colors give a disjoint-gate schedule on this strip.

The circuit reverses by reversing layers and adjointing each gate. Away from boundaries and collisions, the first two layers propagate a single occupied R or L channel one link right or left per tick, exactly and independently of electric flux or ξ. There is no fermion exchange claim: these are hard-core channels with distinguishable charges.

## Controlled scattering

Place a + particle at lower-lane x=1 moving right and a − particle at x=4 or 5 moving left, joined by the straight Gauss-compatible electric string. Start with no loop flux. An odd separation tests a link crossing, an even separation tests a site crossing. For χ=π/4 on both gates, the pair reflects and transmits with probabilities 1/2 and 1/2 for either placement, including when ξ=.21, η=.37. The outgoing branches have distinct charge directions. Both branches apply exactly the same controlled-Z on the two gauge-neutral flavor labels: each possible crossing sees one and only one flavor phase, and no other operation uses flavor. For input |+,+〉 this gives one ebit between flavors, including after tracing out the gauge and trajectory registers. The gate is supplied on both site and link to avoid parity-dependent failure; neither its value nor the reflection angle is derived from gauge invariance.

## Analytic gauge-to-matter response and matter-to-gauge record

For the odd separation, let χ(0)=π/6 and χ(1)=χ(2)=π/3 on the collision link. With ξ=0 the incoming string has J=0 and reflection probability 1/4. With ξ≠0 the one prior plaquette layer puts the collision edge into all three J labels. Its horizontal edge belongs to just one plaquette. Distinct plaquette powers on this open strip label orthogonal flux states (their boundaries are independent), so the marginal for the special plaquette has probabilities |c₀|², |c₁|², |c₁|². Since B³=I,
`c₁=(exp(−2iξ)−exp(iξ))/3`.
The electric layer before this first plaquette layer is a common phase and subsequent incoming transport only shifts strings, leaving these probabilities intact. The reflection coin samples sin² χ(J), giving exactly

    P_reflect(ξ) = 1/4 + (2/9)[1−cos(3ξ)].

At ξ=.21 this is .292660553708 rather than .25 at ξ=0, with unchanged free carrier velocities. The outgoing flux also retains a direct trace of matter scattering: at ξ=.21, η=.37, the central horizontal E=1 probability is .649061752316 on the reflected branch and .115779846393 on the transmitted branch. The two endpoint charge assignments have disjoint Gauss-compatible flux supports, although the material flavor entangler factors out of both. This is an explicit two-way interaction, not merely propagation beside an uncoupled gauge register.

Each fixed matter configuration permits 3^5=243 strip loop configurations since the graph cycle rank is 5. After separating into the two outgoing matter branches the sparse state reaches 486 components. The replay checks Gauss and normalization after all major layers, all 75 basis cases of the elementary dressed swap, both site/link crossings, all four flavor inputs, the analytic probability at four nonzero ξ, and the frozen-loop control. Run `python replay.py` (standard library); numerical last digits reflect floating-point phases.

## Limits and comparisons

The matter hops only along one lane and the gauge group is finite. The construction does not supply a propagating Maxwell photon, Yang–Mills continuum limit, a cone shared by gauge and matter excitations, exchange statistics, an autonomous finite-range Hamiltonian logarithm, or a physical value of χ, η or ξ. This is a local Floquet model; exact Gauss and reversible information flow are not assumed to conserve the bare electric energy. A serious follow-up would put source-driven matter and transverse gauge response in the same increasing-volume model and test the latter spectrally, rather than infer it from carrier speed.

Primary comparisons: [Arrighi, Bény and Farrelly, a QCA for one-dimensional QED](https://arxiv.org/abs/1903.07007); [Zohar et al., digital Z₃ lattice gauge theory](https://doi.org/10.1103/PhysRevA.95.023604). This packet is a distinct finite hard-core scattering control, not a replacement for either construction.
