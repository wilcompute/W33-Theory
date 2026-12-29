# Static literal-complement echo for a bare ternary-phase mediator

Master context: 26348d22caed4e4d0f6e99aa46d7a66ab0290214 (Life v0.18). The previous bare bus uses A=P+ω Q, hence A†A=P+Q−PQ. Its two-state active splitting Ω=√(Δ²+4g²) yields at T=2π/Ω a phase π(1−r), r=Δ/Ω, while inactive sectors are stationary. Single-bus calibration vulnerability is first-order phase response to relative coupling/detuning errors. This pass replaces temporal composite pulse sequences with a **simultaneous static echo across eight bus systems**, and independently quantifies its heralding cost.

## Construction and exact nontrivial gate

For u,v∈{0,1}, let P_u be P if u=0 and I−P if u=1, and Q_v similarly. Set s_uv=(−1)^(u+v). For each literal pair build two independent buses j=1,2, with A_uv=P_u+ω Q_v, r_uvj=s_uv r_j, detuning Δ_uvj=Ωr_uvj, coupling g_j=(Ω/2)√(1−r_j²). Every bus has the same nominal splitting Ω and all are switched on together in a fixed Hamiltonian; all commute since they share only commuting matter projectors. Each bus Hamiltonian contains only its own energy and two bus-matter terms. All eight begin bare.

The four matter sectors (p,q) have one inactive literal pair, two singly active pairs and one doubly active. Thus six buses active, two inactive. Exactly at T=2π/Ω all buses return, and the phase is π(p,q)=6π+π(−1)^(p+q)(r_1+r_2). Choose s0=r_1+r_2=1/6; the nominal gate is diag(exp(iπ/6),exp(−iπ/6),exp(−iπ/6),exp(iπ/6)). Local phases and a global phase give controlled exp(i2π/3). No time-varying composite sequence, direct PQ term, or input dressing is required.

## Exact first-order echo

The differential active return phase is
dφ=−π(1−r²)(dΔ/Ω−r dG/g),
where G=g|a| is the active matrix-element magnitude and dG/dg is understood as fractional effective amplitude error dG/g. (Derivation from f=e^(−iΔT/2)[cos(ΩT/2)+i(Δ/Ω)sin(ΩT/2)] with dΩ=(ΔdΔ+4g dG)/Ω.) Timing variation has zero first-order phase independently. Model static common fractional detuning dΔ/Ω=r ε_d plus common additive detuning η, and independent fractional P,Q coupling errors ε_P,ε_Q, each common across all buses. A common offset ε_φ to the relative phase ω changes the double-active fractional magnitude by −√3 ε_φ/2. For a singly active sector dG/g=ε_P or ε_Q. For double-active dG/g=(ε_P+ε_Q)/2−√3 ε_φ/2. (Absolute errors independent per bus are *not* canceled.)

Within each root group |r| is constant; three buses active for any p,q, so additive detuning gives only global first-order phase. The fractional errors depend on a signed sum linear in r_j(1−r_j²). Choose
r_1(1−r_1²)+r_2(1−r_2²)=0.
Together with r_1+r_2=s0, this means r_1r_2=(s0²−1)/3, or
r_{1,2}=(s0 ± √((4−s0²)/3))/2.
Numerically 0.6586754215891106 and −0.49200875492244395. The two roots give nonzero ideal phase and cancel the first-order non-global phase for each common error parameter separately. The sign-checkerboard also symmetrizes the active count for all inputs. This is simultaneous error compensation with extra Hilbert-space/interaction cost, not a free improvement.

Leakage amplitudes remain generically first order in the error. No cancellation between orthogonal excited bus records occurs. Measuring all buses in the bare basis and accepting only all-ground outputs yields a diagonal operator proportional to the target through first order. Uniform analyticity gives success 1−O(ε²) and conditional entanglement infidelity O(ε⁴) for small static errors, including arbitrary reference states as a worst-case scaling. If buses are discarded without reading, deterministic error remains O(ε²). Common timing drift and single-detuning offset yielded additional numerical cancellations, not claimed as exact all-orders robustness.

## Replayed noisy flags and costs

Self-contained JS entry point executed directly in V8, deterministic block formula with exact conceptual Hilbert dimension 4×2^8. All 256 bus record amplitudes per matter sector retained. Compute maximally entangled Choi-input success and conditional entanglement fidelity exactly by Kraus sum, not sampled trajectories. Under independent probability q_read each true bus readout bit flips, all reported ground accepted with record weight q_read^k(1−q_read)^(8−k). Missed leakage introduces O(q_read ε²) term; even at ideal controls, false-rejection probability 1−(1−q_read)^8. This is a readout model, not circuit-level fault simulation.

Combined error vector (fractional detuning, additive detuning/Ω, P coupling, Q coupling, relative phase, dwell)=(v,−v,v,−.4v,v,.6v). At v=.01:
- echo ideal flag success .9943830226, conditional entanglement infidelity 3.23612e−10;
- single bare bus success .9990033799, infidelity 2.89255e−4;
- echo with q_read=.001: success .9864613134, conditional infidelity 4.04801e−6, accepted leakage fraction 5.64433e−6;
- unheralded echo deterministic infidelity .0040268114, substantially worse than conditional.
At v=.03 success .9502104, conditional infidelity 2.69875e−8. The v=.001 result approaches numerical roundoff floor; full data frozen in JSON text. Separate .001 perturbations tested all six errors, phase spans at most 6.75e−7 (versus O(1e−3) for a typical single-bus phase error).

## Protection boundary

Eight bus qubits per participating share pair, or 72 across nine transversal cells, eight shared-neighbor couplings per matter side per cell. All-bare flag cannot be viewed as a free retry: rejected branches have extracted information, and a failed cell requires actual erasure/recovery or reinitialization. A distance-four outer qutrit code can ideally correct one arbitrary affected cell per block or three known erased locations; mixed unknown faults and erasures satisfy 2e+s<4. Independent local bus noise can thus be treated as a cell fault if every bus is confined to one pair, and readout flags conservatively erase that share pair. Common systematic errors correlate cells, so a single-site stochastic threshold does not follow. On a clean-flag branch K=α U+E with ||E||=O(ε²), product expansion across nine cells has ≥2-cell error amplitude O(ε⁴), but normalization/decoder details and correlated leakage must be controlled to claim a logical performance guarantee. The eight accurately matched couplings and ratios are engineering inputs; a finite recurrence still needs supplied dwell/readout and does not stop autonomously.

Literature baseline: Brown, Harrow & Chuang, https://arxiv.org/abs/quant-ph/0407022, composite pulse error cancellation; Xu et al., https://arxiv.org/abs/1706.01053, composite nonadiabatic holonomies. The present static literal-complement echo is a separate model, not a claim to have invented robust control or solved physical gravity.

