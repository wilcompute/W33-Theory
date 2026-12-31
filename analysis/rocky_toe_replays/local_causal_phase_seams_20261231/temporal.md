# Headless local causal scheduling, vacuum-gap memory, and separating clock from data noise

The previous exact three-exchange comb required a three-position initialized head. This pass removes that head and its pulse selection from the engine. A fixed spatial delay port now executes the capture/retrieval sequence by packet propagation alone, with only one elementary order-three gate type. Crucially, the two distinct ways information can fail—loss of coherent data across an empty interval, versus loss of the orientation memory of the exchange clock—become separately identifiable through three exact observables.

## 1. A local stationary routing network, no programmed temporal head

At every integer site x place two registers R_x,L_x, each of dimension four: a vacuum state plus three one-carrier colors. The full local register algebra, not just an occupied single-packet subspace, is counted. Extend the previously studied qutrit exchange to identity on an empty port:

    U = P_sym + ω P_anti,    ω=exp(2πi/3),    U³=I,
    U_vac = |vac><vac|⊗I_M + U restricted to the occupied color⊗memory sector.

At station x=0 place a third four-level delay port Q, a qutrit data memory M, and a ternary retained clock C. In the clock Fourier basis the controlled collision applies I,U_vac,U_vac† respectively. Every tick applies this SAME controlled gate on the station ports R0,L0,Q in a fixed order. It then routes all rail registers by these three SWAP layers:

1. Onsite swap R_x↔L_x for every x.
2. Crossed swap R_x↔L_(x−1) for every x (register-disjoint, nearest neighbor).
3. Swap Q↔L_(−1) (nearest neighbor; Q is at station 0).

The initial two layers send R one site right and L one site left. The third changes precisely the left-route links from L0→L−1 into L0→Q→L−1. Thus

    R_x → R_(x+1),
    L_x → L_(x−1) for x≠0,
    L0 → Q → L−1.

Right-going data undergoes one station collision. Left-going data undergoes two successive collisions in physically different local ports, thereby implementing the inverse of whichever nonzero clock sign is retained. No reversal switch, addressed head, time-dependent angle, or externally alternating capture/retrieval pulse is required. The clock sign need not be chosen or known. The fixed gate layers run at every discrete tick; the input's direction and arrival determine the sequence. Q is an actual buffer (empty during the vacuum gap), not an uncounted control variable.

For arbitrary occupancies the routing is a permutation of the full tensor factors, and every local stationary collision preserves port occupation. The circuit is strictly unitary, has one-site causal radius per tick and preserves total packet count. The station is spatially distinguished (inhomogeneous QCA), and the repeated circuit architecture itself is supplied. If multiple station ports are occupied simultaneously, their shared M interactions are applied in the specified order. No claim of equivalence to the separated-slot experiment is made for such multi-packet traffic.

Resource ledger: ordinary site dimension is 4²=16. Station dimension is 4³·3²=576 including its buffer, coherent data memory and clock. The two rail algebras are physical resources even when empty. There is no separate head Hilbert space. A standard one-way shift of a four-level register has nontrivial GNVW index 4 (or 1/4 by orientation), so it cannot be a bounded-depth local unitary circuit on that rail alone. Equal counterpropagation has index 1, and the explicit SWAP decomposition supplies the cancellation without additional initialized data. This uses the established [Gross–Nesme–Vogts–Werner index theorem](https://arxiv.org/abs/0910.3675), not a new claim about classification of cellular automata. The project already proved a separate obstruction to obtaining such exact shifts from a bounded finite-range translation-invariant static one-particle Hamiltonian, even with compensating rails; our construction is a repeated discrete local circuit and does not evade that static-Hamiltonian theorem.

The third port is one minimal extra mode within the restricted deterministic straight-rail architecture: without any added delay, reversal or return path, a straight translating rail crosses a single fixed interaction site once. A second encounter needs an additional spatial/temporal mode. We supply exactly one, rather than making a universal global minimality claim.

## 2. Native coherent-memory witness across an actual vacuum gap

Prepare an independent qutrit reference entangled with A, inject A on the right-going rail, and let it pass the station. Absorb it at the first outgoing detector and record color zero. The data memory M originally starts in |0>. In terms of b=(1−ω)/2, |b|²=t=3/4, the postselected R,M amplitude is

    (|00> + b_s|11> + b_s|22>)/sqrt(3),

where s is the unknown nonzero clock sign, b_+=b, b_−=b*. The probability of the first accepted detector event is p_A=(1+2t)/3=5/6.

Remove the first carrier from the accessible network; the detector record is classical and cannot re-enter the station. Both rails and Q may now be completely empty. After g chosen vacuum ticks a new independent carrier B=|0> is injected on the LEFT-going rail. B passes L0 then Q with the same sign, so its two native contacts are the inverse of the first exchange. The component with final memory |0> becomes (|00>+t|11>+t|22>)/sqrt(3) across R and B; all other memory components are orthogonal to the Bell projector. The actual final memory is traced. The output Bell fidelity conditional on early acceptance is exactly 5/6, and the joint event-ready probability of early acceptance and final Bell success is 25/36, independently of the separation in the ideal noiseless model.

An alternative with only D coherent levels crossing the vacuum gap, and arbitrary classical records, can have conditional Bell fidelity at most D/3 (Schmidt number monotonicity under LOCC, [Terhal and Horodecki](https://arxiv.org/abs/quant-ph/9911117)). Hence the observed-model joint probability would exceed the D=2 bound 5/9 by 5/36. The independent reference and detector do not carry hidden quantum coherence back to the station. If they do, that is another persistent quantum channel and must be counted. The hidden clock sign may require additional storage, but the data memory cannot be compressed below three coherent levels in the fixed-sign native process.

Compared with the earlier 729-dimensional head construction, this is a spatially local traveling-carrier mechanism for the same exact witness, with a true vacuum gap (no retained mobile packet in the tested region). In the simulation A is projected and removed before B exists in the active circuit; no two mobile packet registers need be occupied together. The full SWAP routing remains unitary; destructive absorption and fresh preparation are tester interventions defining the causal break, not irreversible hidden engine rules. In a closed enlarged apparatus their records and detector energy must be retained externally.

### Operational one-photon consequence

This makes a clean discriminating experiment for a restricted “one carrier is all memory” proposal. If detection of the old photon removes the only coherent carrier and the experiment then certifies a vacuum interval, a newly and independently created carrier cannot reproduce a Bell fidelity above 1/3 with the old untouched reference via any classical feedback alone. A nonzero observed violation would require some independently retained coherent degree (as explicitly supplied by M here) or failure of the causal independence/occupancy assumptions. The geometry alone or an unobservable photon identity cannot account for that coherence. Ordinary quantum optics with a physical memory can of course pass the test, so it is not itself a departure from QED, and a theory that leaves the memory location unspecified is not yet a falsifiable distinct physical law.

The event-ready version accommodates local state-dependent output loss. Let H include the early accepted outcome and a genuine local B-arrival herald selected without using the Bell result. Then

    Pr(H and Bell) ≤ (D/3) Pr(H).

This follows because the local herald filter cannot increase Schmidt number. It holds even for state-dependent local losses, provided the herald is a local filter rather than a joint postselection on the desired Bell result; both joint frequencies use all initial trials. Twenty random local positive success filters and 400 rank-two input checks verify this bound on actual matrices. For purely independent B survival η, both frequencies scale by η: the same conditional dimension witness remains valid while shot cost increases. No fair-sampling assertion about arbitrary nonlocal detector loss is being made.

## 3. Exact separation-dependent memory decay and coherence thresholds

To turn the ideal indefinitely retained memory into a measurable model, let vacuum-gap noise be the calibrated qutrit depolarizing channel

    D_λ(X)=λ X+(1−λ) tr(X) I/3,   λ=r^g, 0≤r≤1.

Here r is the memory contraction per vacuum tick, g the number of empty ticks, a separately calibrated choice. The first acceptance p_A is unchanged. At λ=1 the previous F=5/6 holds. At λ=0 the conditioned reference is diagonal with weights (1,t,t)/(1+2t), and the completely reset M supplies a product B marginal tI/3+(1−t)|0><0|. Its Bell overlap is 7/60. By linearity,

    F(g) = [7+43 r^g]/60.

Therefore a full three-level coherent data-memory witness persists exactly for

    r^g > 33/43 ≈ .767442,

while coherence beyond an unlimited purely classical memory persists for

    r^g > 13/43 ≈ .302326.

Equality merely saturates the corresponding fidelity witness; failure to exceed a bound need not establish absence of that physical memory dimension. Example: r=.95 supports full qutrit certification through g=5 ticks, and any coherent-memory certification through g=23 ticks (g=24 is below threshold). The exact finite-lag relation gives a calibrated prediction instead of fitting each delayed signal independently. Other noise models need not obey this curve.

The verifier computes the depolarizing endpoint by explicit nine-Pauli twirling of the retained memory and then reruns both retrieval contacts, rather than inserting the predicted fidelity. It checks 49 contraction/gap configurations against the exact expression.

## 4. Distinguishing orientation-clock noise from memory loss using three observables

A second failure mode is a change of sign of the retained clock itself. Let s be the first capture sign, u,v the two retrieval signs. In the occupied sector the possible products follow exactly from U³=I:

* u=v=s: U_s²=U_s†, matching the intended inverse. F=5/6 at perfect data memory.
* u=v=−s: U_s†²=U_s. The unequal-color Bell amplitude is b_s²=t exp(∓iπ/3); hence F=19/30.
* u=−v: the two retrieval operations cancel. B remains |0>; F=2/15, independent of the memory quality.

These are different physical mechanisms despite using exactly the same elementary gates. Let

    p = Pr(u=v),
    q = Pr(u=s | u=v).

Assume the classical sign distribution is independent of the input and of the modeled isotropic memory contraction λ; if the clock sign is coherently retained without transitions, p=q=1 is the special previous model. On the early accepted trials, actual final Bell fidelity is

    F = [p(7+λ(31+12q)) + 8(1−p)]/60.

An independent fair sign at every contact has p=q=1/2, yielding F=13/30 at λ=1. Thus uncalibrated clock resets could erase the full-qutrit dimension witness despite perfectly retained data. A single Bell statistic cannot identify all three quantities.

We can resolve the ambiguity through three simple independent output observables on the accepted R,B state ρ. Let

    N = Pr(B≠0),
    C = Re <11|ρ|22>,
    C' = Re <00|ρ|11>.

For equal retrieval signs the nonzero-color output probability is t times the current memory nonzero population, while for opposite signs it is zero. The two coherences follow by inspecting the Bell-like amplitudes; the wrong sign changes the relative phase to cos(π/3)=1/2 on the vacuum-color coherence but leaves the two nonzero-color relative coherence untouched. The result is exact:

    N = p(1/2−λ/20),
    C = (9/40) λ p,
    C' = (3/20) λ p (1+q).

The two coherences are directly measurable Hermitian operators (half the respective transition operator plus its adjoint), accessible by local joint tomography or the prior native readout controls. They are not unobservable wavefunction parameters. Algebraic inversion gives

    p = 2N + 4C/9,
    λ = 40C/(9p),
    q = 20C'/(3λp)−1.

These identify clock persistence, data coherence and sign agreement separately in the interior p>0, λ>0. At λ=0, q is naturally unidentifiable because no surviving coherence can reveal relative phase; at p=0 there is no retrieval. No data-dependent statistical adjustment is necessary once the specified model is calibrated. The verifier independently applies the eight actual three-sign collision histories and nine Pauli-noise terms, then tests the formulas and inverse reconstruction at 64 parameter triples including these degeneracies. This is the added operational discriminant: a failure in the recovered Bell fidelity says which kind of retained information was lost rather than simply reporting an aggregate decay.

## 5. Repository and literature reconciliation, reproducibility

The repo search for “GNVW index counterpropagating” found the existing [reciprocal-exchange round-two static-clock/counterrail analysis](https://github.com/wilcompute/W33-Theory/blob/b4e1ae763fda2987901dc514bea98f99c3297103/analysis/rocky_toe_replays/reciprocal_exchange_20261222/round2/EXTRAS.md), which already constructs a two-flag counterrail and proves a static-generating-Hamiltonian obstruction. We use its index-neutral transport observation without re-claiming it as new. Searches for “vacuum rail QCA” and “autonomous causal head collision” also identified existing [exceptional collision QCA work](https://github.com/wilcompute/W33-Theory/blob/b4e1ae763fda2987901dc514bea98f99c3297103/analysis/TOE_20261214_VACUUM_BRAIDING_MOBILE_RG.md) and [native causal transport closure](https://github.com/wilcompute/W33-Theory/blob/b4e1ae763fda2987901dc514bea98f99c3297103/analysis/rocky_toe_replays/native_causal_transport_20261223/grav.md). The project-specific advance is the explicit vacuum-inclusive delay-port router realizing the capture/inverse retrieval comb with identical contacts, plus its independently identifiable clock/data decay law. The prior pass established the raw three-tick witness but used a non-spatial programmable head.

Replay OPENBLAS_NUM_THREADS=1 python temporal.py. Tests all 16,384 occupation/color configurations of a three-site routing ring (seven four-level slots), station-unitary matrix on all 576 basis vectors (unitarity residual 2.22e−16), and actual single-packet amplitude propagation over 27 ring/distance/sign configurations (7,11,19 sites). All produce p_A=5/6, joint Bell probability25/36. Checks 49 memory-noise cases, 64 separate clock/data parameters, and 400 state-dependent local filtering rank checks. The finite ring replay stops before the traveling output could return; the infinite geometry or an absorbing tester implements permanently released causal outputs. There is no physical hardware run, claim of free clock initialization, derivation of c, or experimentally established universal one-photon theory.
