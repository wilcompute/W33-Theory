# Coherent clock-reference extensions: one calibrated program and one three-level energy battery

These supplement control.md, which proves a Galois obstruction for stabilizer-only magic-clock discrimination and the single-probe exact/approximate energy-reference bounds.

## A. One calibrated inverse-T state suffices deterministically

Prepare the calibrated inverse-T program |T†>=Σ_j ζ^(-j)|j>/sqrt(3). Use the already verified native collision injection (14b83e96/control.md) on the unknown |T_r>. After environment measurement e, affine correction and a Clifford cube-root phase correction with opposite sign, the resulting exponent is

    x - 3rx - [x-e]_3 - 3 q_e(x) = e - 3rx,
    q_e(x)=(x-e-[x-e]_3)/3.

The output is Z^(-r)|+> up to a global phase, so ordinary Fourier readout identifies r exactly. All 27 exponent identities checked. Thus within ordinary stabilizer operations with any finite number of identical unknown-tick magic states, zero independently calibrated nonstabilizer states cannot unambiguously read the tick (Galois theorem); ONE specific independently calibrated inverse-T state suffices. This count does not constrain all possible resources or energy-preserving circuits. Once r is known, other same-tick |T_r> copies are calibrated T states following a Pauli Z^r correction. The consumed reference can thus amortize across a stable common tick, not across arbitrary unknown tick changes.

## B. The same-T calibrated battery is a heralded energy-invariant Bell reference

There is also a concrete overlap between the magic and energy-reference requirements. Supply a second calibrated *same-T* state |T> as a three-level energy battery. Both clock program and reference have bare energies Δj, j=0,1,2. In the total-energy E=2Δ sector, the joint state is proportional to

    ζ² Σ_(j=0)^2 ω^(-r(2-j)) |2-j,j>.

The sector probability is 1/3, and it contains three orthogonal Bell states. The known magic phase has canceled from the internal amplitudes since j+m=2. All three are stabilizer Bell states: common Z⊗Z eigenvalue ω², distinct X⊗X^(-1) eigenvalues. Measurement of Z⊗Z with eigenvalue ω² selects exactly integer total energy 2Δ, since possible total excitation is 0..4; otherwise flag without measuring the second Bell observable. Acceptance probability is exactly 1/3, and all accepted outcomes identify r correctly, verified in nine joint outcomes/27 amplitudes.

The three accepted rank-one Bell projections and the complementary flag commute with additive bare energy. This is therefore simultaneously a stabilizer implementable POVM and an energy-invariant POVM, remarkably using one calibrated T reference rather than requiring two separate types of state. It connects to the previous verified Bell transport architecture. However the standard transversal Clifford *circuit realization* of this POVM need not conserve energy gate by gate. A separate energy-conserving realization within the fixed-energy sector is allowed and straightforward as an abstract POVM dilation, but its fault-tolerant local gate compilation remains open. No deterministic finite-reference readout is claimed.

## C. Multiple coherent probes trade history length for energy span

The single-probe bound max P_UD=1-2/N assumes one program state and one N-level battery; it does NOT imply arbitrarily large physical energy span is always necessary when several coherent independent preparations of the same unknown tick are available. Let n copies share r, with one independent reference η. Total excitation m of the clock probes has probability

    a_m = 3^(-n) [x^m](1+x+x²)^n.

Within total energy eΔ, collect the three orthogonal components with m≡s mod3. Their squared unnormalized norms are

    w_(e,s) = Σ_(m≡s mod3) a_m p_(e-m).

The same cyclic symmetric-state optimization as in control.md gives exact optimal energy-invariant readout for this supplied pure battery:

    P_ME = (1/3) Σ_e (Σ_s sqrt(w_(e,s)))²,
    P_UD = 3 Σ_e min_s w_(e,s).

The internal states at fixed excitation form a coherent symmetric superposition; they are mutually orthogonal across distinct m and thus across residues. No additional dimension from the multiplicity needs to be counted in the three-state discrimination.

For any one- or two-level reference (any distinct energy levels), every sector has at most two nonzero residue components; no clock label is unambiguously identifiable. A uniform three-level consecutive reference, by contrast, supplies all residues whenever three consecutive a's are nonzero. Then

    P_UD = Σ_e min(a_e,a_(e-1),a_(e-2))
         = 1-a_n-a_(n-1).

To prove the second equality, use the symmetric unimodal coefficients of (1+x+x²)^n (unimodality follows inductively by convolution with the uniform three-point sequence). For e≤n+1 the minimum equals a_(e-2); for e≥n+2 the minimum equals a_e. Their sum leaves out the two central terms a_n,a_(n+1)=a_(n-1). The local central limit theorem for the bounded aperiodic three-point random walk with variance 2/3 per step yields

    1-P_UD ~ sqrt(3/(πn)).

Thus THREE coherent reference levels are necessary and sufficient to reach arbitrarily good exact flagged readout using sufficiently many same-tick probes, for optimal unrestricted energy-invariant joint readout and uniform consecutive reference. This is a minimum support result, not a constant operation count: n grows as ε^-2. For n=64,256,1024,4096, the exact-model readout success is respectively 0.87890845, 0.93905843, 0.96947910, 0.98473327. The three-level reference may be consumed and the clock probes are supplied fresh; this is neither free repeated clock measurement nor QEC protection against a common unknown offset. The joint optimal measurement is generally non-Clifford; the one-probe Bell construction in B is the special simultaneous stabilizer/energy example. Actual local circuits and encoded coherent joint measurement remain to be developed.

## Replay

Run node control_extension.mjs. All 27 native inverse-T phase identities, 27 Bell overlap amplitudes and nine probabilities checked, exact integer coefficient identities for every n=1..256 (BigInt), and floating rescaled asymptotics through 4096 coherent same-tick probes. The minimum energy support and equality for the uniform three-level battery are analytic. No claim of a hardware threshold, autonomous clock source or TOE completion.

