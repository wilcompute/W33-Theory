# Autonomous local routing-clock quantum switch

The previous switch treated order as an externally supplied coherent call. Construct a finite time-independent Hamiltonian that physically executes the two orders without timed gate pulses. It is a routing program, not a derivation of the routing schedule from record creation itself.

Take one mobile carrier with qutrit internal state x, and six location modes (rail r=0,1, head position p=0,1,2). Store channel environments A and B as two stationary independent qutrits prepared in uniform coherent states 3^(-1/2) Σ_a |a>. Gates D_X: |a,x>→|a,x+a>, D_Z: |b,x>→ω^(bx)|b,x> are each local unitaries on the carrier and one environment, and tracing them gives the previous full Pauli dephasers. Rails have order X then Z or Z then X. Use one-particle sector of local hopping Hamiltonian

    H=J Σ_(r,p=0,1) (|r,p+1><r,p|⊗U_(r,p) + h.c.)
    U_(0,0)=D_X, U_(0,1)=D_Z; U_(1,0)=D_Z, U_(1,1)=D_X.

Local implementation: carrier path links are nearest-neighbor edges, dressing each link by precisely the corresponding environment register, placed adjacent to both links that use it. This finite interaction hypergraph has support on an edge plus one nearby environment, not on a multi-edge or global history. A shared environment must be used across the two order rails: physically duplicating it with unrecombined distinguishable path records may destroy interference. The initial one-carrier state is the coherent superposition of the two p=0 modes. There is one head particle, not two parallel data copies. The output rail modes remain distinct and are mixed for a flag measurement. Each forward hop has a backward inverse; H is Hermitian, excitation-number preserving, and constant.

## Exact propagation and resource constraints

A block-diagonal change of frame by partial path gate products turns H into two ordinary three-site chains. This is a local Feynman propagation construction, using the same perfect-transfer principle as [Christandl et al.](https://arxiv.org/abs/quant-ph/0309131). It obeys H³=2J²H; hence

    e^(-itH)=I−i sin(√2Jt)/(√2J) H +(cos(√2Jt)−1)/(2J²) H².

Head endpoint probability is sin⁴(Jt/√2) exactly and independent of data: at T=π/(√2J) exact transfer occurs, no externally timed intermediate operations. At T the endpoint signs are −1 times each rail's gate product; their relative phase ω^(ab) is precisely the previous switched channel. Tracing A,B gives flag coherence magnitude |Σ_ab ω^(ab)/9|=1/3; postselecting flag minus succeeds with probability 1/3 and gives the prior herald negativity (√3−1)/4. At 2T exact *global* revival including environments restores the original carrier, head and rail coherence; no fundamental dissipation or irreversible write. The verifier uses integer cyclotomic pairs to check all 162 basis states (6×3×9), 216 directed Hermiticity edges, H³=2H for J=1, full endpoint maps for 54 starting basis states, and exact 2T revival. This is not a general finite-clock continuum theorem.

A closed finite-dimensional time-independent implementation cannot also be an exact permanent absorbing latch: finite-matrix unitary evolution has analytic projection probabilities. If a state lies in an endpoint subspace for every time after T (or even an open interval), the projection onto its complement vanishes identically by analyticity and it was already in that subspace initially. The controller can execute on its own, but autonomous permanent storage/readout requires an explicitly included memory export, effectively open boundary, or an enlarged architecture. The start time, routing graph and input controller are supplied; elementary interactions do not yet generate arbitrary program eligibility from scratch. No claim of universal causal nonseparability for unknown black boxes: this is a known-gate local realization of the earlier specified switch.

## Exact robustness under unequal couplings

For rail with adjacent positive couplings J1,J2, set Ω=√(J1²+J2²). At observation time t its endpoint coefficient is −h with h=J1 J2(1−cos Ωt)/Ω², each 0≤h≤1. Unequal rails have h0,h1; head completion and minus-flag postselection jointly succeed with input-independent probability (5A+4B)/36, where A=(h0−h1)², B=h0²+h1²+h0h1. The normalized Bell mixture weights on the five phase-zero branches are A/(5A+4B), and on the four nonzero branches B/(5A+4B).

Each partial-transpose block (before probability normalization) has the same eigenvalues as the real matrix with diagonal A,(A+2B)/3,(A+2B)/3 and off-diagonal first-row entries (A−B)/3 with other off-diagonals zero. Thus entanglement via this NPT witness survives exactly when A²+10AB−2B²<0, i.e. A/B<3√3−5. For positive nonzero h0,h1 this means

    0.4354205447 < h1/h0 < 2.2966302629.

The equal-path result is recovered at h0=h1=1. If either path is absent, the conditioned data channel is depolarizing and separable, despite a nonzero minus detection rate. This is a real falsification gate: observing a minus flag alone does not establish entanglement; path imbalance can destroy the witness. Equality or outside the interval gives PPT, not a general separability guarantee. Perturbed complex phases or environment decoherence are not included. At shared uniform J, small timing offsets simply reduce herald probability without degrading the conditional map; at unequal rails the ratio threshold gives the exact real-amplitude tolerance.

Run node dec29f_temporal.js; fixed exact integer identities and rational/trigonometric analytic formulas are separate from the floating point robustness endpoint samples. Checked live repo diff against 634e8bab and primary perfect-transfer literature.

