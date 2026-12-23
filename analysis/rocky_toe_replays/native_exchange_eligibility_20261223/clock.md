# Closed autonomous native exchange clock and catalytic winding gates

Continuation of the [previous polar fugacity and arithmetic clock](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/polar_fugacity_arithmetic_20261222/clock.md) and the subsequent joint count/nearest-edge no-return theorem from the preceding pass. Repo search "Feynman clock perfect transfer" identifies charged_intertwiner_recursive_clock_periodic_gauge_20261208, local_pascal_and_fixed_detuning/clock, TOE_20261215_COHERENT_COMB_STREAMING_GAUGE and related reports. The history-clock and perfect-transfer techniques themselves are established: [Christandl et al., PRL 92,187902](https://doi.org/10.1103/PhysRevLett.92.187902), [Feynman, Quantum Mechanical Computers](https://doi.org/10.1007/BF01886518). Here we integrate actual Császár winding, clean ancilla spectral extraction, exact closed finite-horizon timing and geometric phase kickback. No bath is used.

## 1. All 49 winding gates with six native carrier exchanges

On the Z21 cover of the Császár triangulation, carrier translation T has permitted lifted edges ±1,±2,±3. The winding qutrit in a base fibre is acted on by W=T^7; its three Fourier eigenvalues are ω^m, m=0,1,2, ω=e^(2πi/3). Previous work demonstrated 49 projective seventh-root Fourier-diagonal return gates in the homogeneous scalar carrier Hamiltonian without direct fibre-only hops; this required twelve longer-range primitive-order21 hops. We now give an alternative using only native hops on the carrier plus an internal quantum program. It violates the scalar-homogeneous hypothesis of the previous no-return theorem, not the theorem.

Use an ancillary qutrit c. A controlled winding shift W^c has an exact equal-length decomposition into three lifted elementary exchanges, with signs for each branch:

    c=0: (+1,+2,−3)             total 0, native contractible triangle
    c=1: (+3,+3,+1)             total +7
    c=2: (−3,−3,−1)             total −7 =14 mod21.

Write C_j=Σ_c |c><c| ⊗ T^{a_j(c)}, j=1,2,3. Their product equals controlled W^c on every carrier state. Starting ancilla |0>, apply qutrit Fourier F, then the three C hops, then F†. On winding momentum m this maps ancilla exactly to |m>, coherently on superpositions. Apply a diagonal gate D carrying phases ζ^{-r_m}, ζ=e^(2πi/7), r=(0,a,b), then uncompute. Ancilla returns to |0>. Hence V acts as the desired qutrit Fourier-diagonal matrix. Importantly each block of the total sequence

    B1=C1 F,  B2=C2,  B3=C3,
    B4=C3† F D F†, B5=C2†, B6=F† C1†

is a unitary that moves the carrier only by one actual lifted native edge (allowing local coin scattering within the same block). All six blocks act on carrier plus coin. For a,b=0,...,6 their full product realizes all 49 Fourier phase gates, including the order-seven non-Clifford gate. No direct winding-only hop is used. This is a six-hop construction, not a proof of optimality; a gate with nonzero winding translation matrix elements must use at least three carrier hops by cover distance.

### Replace supplied D by a native geometric phase catalyst

No arbitrary seventh-root unitary primitive is required. Introduce a separate 7-site K7 register with native translation R, prepared in its momentum state |χ>=Σ_j ζ^j|j>/√7. Since R^r|χ>=ζ^{-r}|χ>, replace D by controlled translation Σ_c |c><c|⊗R^{r_c}. Every nonzero R exponent is one native K7 edge modulo seven. The register returns exactly to |χ>, including for coherent superpositions of c, by phase kickback; it is a catalyst. The controlled translation is in the same central block as one carrier hop, but counts as an additional auxiliary geometric translation when r_c is nonzero, not as an extra carrier hop. The prepared phase reference and choice of integer a,b remain supplied. The construction generates the phases from integer shifts and Fourier coin operations, not from an inserted arbitrary phase angle. This does not establish that a unique microscopic local Hamiltonian selects the gates.

If H0 is any scalar translation-invariant carrier Hamiltonian (e.g. its nontrivial native nearest-edge circulant energy), all B_j commute with H0. The same holds for any independent scalar-circulant energy on the catalyst. Thus these energies are conserved throughout the coupled history evolution; the catalyst does not have to supply energy differences. This relies on degenerate onsite program/coin labels and equal dual-rail energies, not arbitrary physical onsite gaps.

## 2. Closed static transfer with route count as a quantum history coordinate

Let L=6 and V_n=B_n ... B_1 (V_0=I). The time-independent Hamiltonian

    H = J Σ_{n=0}^{L-1} √[(n+1)(L−n)]
                        |n+1><n| ⊗ B_{n+1} + Hermitian conjugate

contains only nearest clock-grade transitions. The history-frame unitary W_hist=Σ_n |n><n|⊗V_n transforms H into a spin-S_x generator (2J S_x, spin L/2) tensored with identity. Consequently the exact state from |0>⊗|ψ> is

    ψ(t)=Σ_n √binom(L,n) [cos(Jt)]^{L−n} [−i sin(Jt)]^n
                        |n> ⊗ V_n|ψ>.

At T=π/(2J) the state is |L>⊗V_L|ψ> up to a global phase, with ancilla and catalyst exactly restored. No switching couplings or measurement is needed during evolution; all gates are encoded into static transitions. The history labels represent net coherent progress; a closed Hamiltonian also allows reverse transitions, so they are NOT an operational log of every microscopic unsigned hop undergone by a coherent path. In particular this does not produce infinitely increasing absolute time. It yields a finite monotone mean history count L sin²(Jt) on 0≤t≤T, variance Lp(1−p), p=sin²(Jt), and exact endpoint. The total time-independent H energy is conserved; additionally [H,H0]=0 for carrier/catalyst circulant energies described above.

The distribution over count has classical Fisher information exactly 4 L J² for 0<t<T: for a binomial sample, F=L(p')²/[p(1−p)], p'=J sin(2Jt). The whole pure-state trajectory has constant ΔH²=LJ², so the count readout saturates the pure-state quantum Fisher information. This is an operational timing precision in the model, in units of the supplied J. No physical seconds or gravitational proper time derived. At an optimal interior time the local unbiased precision per trial is bounded by 1/(2J√L). Energy uncertainty and finite memory are genuine resources.

## 3. Uniform-coupling dual-rail architecture and order-independent eligibility

The engineered square-root couplings are not compulsory. Take L equal-energy clock rail pairs (a_j,b_j) with exactly one occupied mode per pair, representing bit x_j=0 or1. Introduce a finite reversible program pointer p; define one fixed unitary U that advances p on a cycle and applies B_{p+1} on each forward pointer step. A block for a supplied no-schedule route generator may instead be the SAME coin-controlled native walk U each time (Grover six-dart scatter plus controlled ±1,2,3 shifts); no path prescribed. Let σ_j^+=b_j†a_j inside the fixed one-particle rail sector. Use the static uniform-coupling Hamiltonian

    H_uniform = J Σ_j (σ_j^+⊗U + σ_j^-⊗U†).

The terms at distinct j commute exactly, because both U and U† commute with one another. Every forward eligibility event uses the same U and every reverse move its inverse. There is no external selection of which rail flips next; all are coupled simultaneously. Conjugate by W=Σ_x |x><x|⊗U^{|x|}. Then W†H_uniform W=J Σ_j X_j⊗I, with |x| Hamming weight. Starting with all zeros, the count is binomial, the route/program state exactly U^{|x|}|ψ>, and at T=π/(2J) all rail pairs have flipped once in net count and the program completed L steps. Total rail excitation and each rail-pair occupation are conserved exactly, as are carrier/catalyst H0 if each instruction commutes with those. All steps can be hard-coded in a finite cyclic pointer with p starting 0; after L steps the intended program has completed, supplied reversible wrap action outside the used interval does not matter.

This is a true closed static quantum exchange network implementing all the native wind gates, or a non-prescribed superposition of native routes under the repeated Grover coin. It pays a resource cost: L clock bits (or compressed symmetric clock), a finite pointer for programmed gates, a shared carrier hub, local coin and catalyst. The rail version has identical J but L-degree clock/carrier incidence. A degree-two equivalent history chain instead has peak transition J sqrt[(n+1)(L−n)]≈JL/2. Bounding that peak by a fixed J0 requires T approximately πL/(4J0), so the uniform constant completion time does not violate finite information-speed constraints. These are architecture tradeoffs, not a universal lower bound on every conceivable local clock. Interactions are few-register controlled operations; no reduction to native two-body couplings derived. The uniform route walk's unitary is a supplied Grover coin comparator, not a physically selected interaction.

## 4. Broad autonomous readout window, not externally timed pulse sequence

An exact full final-state readout at T may itself require an accurate external trigger. A simple closed-system escape is padding the history after six carrier hops with identity on the completed carrier/coin/catalyst, but continued clock exchange steps. These internal clock moves are not additional carrier route hops. At any grade n≥6 the computation is complete, irrespective of the clock's precise reading. Since the clock grades are orthogonal, measuring or tracing out the clock gives a mixture with weight of the correct gate at least Pr(Bin(L,p)≥6). For any time Jt∈[π/4,3π/4], p≥1/2, so failure probability uniformly obeys

    P_failure ≤ 2^(−L) Σ_{j=0}^5 binom(L,j).

For L=24 the uniform bound is .00330538. For L=48 it is 6.84024215e−9. For L=64 it is 4.50140847e−13. This also bounds the trace-distance error of reduced output from the ideal gate even entangled with an untouched reference (convexity), and a projective completion flag n≥6 gives exact correct heralded output with the same success bound. Thus one can extract reliable output over a broad time interval without precise external timing, at the stated finite clock cost. The flag can be read whenever the clock is in the interval; no detector or permanent latch is claimed. On a finite closed system a permanent latch contradicts recurrence: if a projection onto the post-computation sector has expectation one forever after T but not initially, analyticity of finite sums of spectral phases forbids this. External use of the output or an irreversible reset may introduce new resources.

## Replay and scope

`clock.js`: executed V8 verifier covers 49 gates at all 21 Fourier momenta (1029 tests), 55,566 block-unitarity entries, catalyst 49 translation-coefficient checks, base-return residual 1.83e−15, gate residual 5.77e−15, 456 analytic clock Schrödinger checks, energy conservation residual 1.21e−13, 8194 hypercube oriented edges and 29,692 order-commutation squares, 30 repeated-route Grover propagation checks, 25 Fisher checks, and exact-binomial padding estimates. Mathematical statements follow from the exact conjugations and spectral extraction, not the numerical tolerances. Prior nearest-edge scalar homogeneous no-return obstruction remains valid; internal coin and clock/program degrees of freedom evade its hypotheses. No bath, timed control or externally sequenced pulse used, but initial pure rails, program, catalyst preparation and Hamiltonian couplings are supplied. No timeless fundamental dynamical law, autonomous indefinite clock, microscopic gravity, or measured time scale derived. No full-repository CI or hardware test.
