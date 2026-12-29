# Exact clock readout costs: Galois obstruction and finite-energy heralding

## Context and new question

Master 14b83e96, Life v0.33, already verifies a native qutrit collision, protected three-share clock record, concatenated destructive Bell recovery for Pauli faults, and a separate GHZ energy-reference cost. This pass follows the physical clock through that *same magic-program collision*. Are exact coherent tick extraction and a non-Clifford processor compatible using only verified stabilizer operations? Can a finite energy reference make exact readout possible, and what does strict flagging cost?

Primary context: [Kessler et al., quantum error correction for metrology](https://arxiv.org/abs/1310.3260); [Howard and Campbell, resource theory of magic](https://arxiv.org/abs/1609.07488); [Bartlett, Rudolph, Spekkens, reference frames and superselection](https://arxiv.org/abs/quant-ph/0610030); [Chefles and Barnett, optimum unambiguous discrimination of symmetric linearly independent states](https://arxiv.org/abs/quant-ph/9807023). The collision and resource bounds below are independently derived and replayed; these references supply the surrounding established techniques.

## 1. A clock whose ticks are algebraic conjugates

Use the actual native collision U(x,j)=(x-2j,x-j) over F3 and the flat magic program

    |T>=(|0>+ζ|1>+ζ²|2>)/sqrt(3),  ζ=exp(2πi/9), ω=ζ³.

A discrete clock tick r imprints Z^r on the collision record e=x-j. Inverse collision gives exactly

    U† (I⊗Z^r) U (|ψ>⊗|T>)
       = Z^r|ψ> ⊗ |T_r>,   |T_r>=Z^(-r)|T>.

This holds on arbitrary data/reference-entangled input. The three program states are orthogonal, so unconstrained measurements read r perfectly with one copy; known Z correction restores the data. The previous computational-basis record readout injects T but carries no information about r: phases on measured e disappear from the data channel. The inverse collision turns the tick into a readable program only if a suitable non-Clifford measurement is supplied.

**Galois no-go.** No finite number n of identical |T_r> copies permits even a nonzero-probability unambiguous identification of r using only standard qutrit stabilizer operations, stabilizer ancillas, classical feedforward and postselection. This is stronger than failure of one particular Pauli measurement.

For a fixed adaptive branch, all Clifford/stabilizer preparation and Pauli-measurement matrix entries can be chosen in K=Q(ω,sqrt(3)), up to irrelevant overall phases. The field extension K(ζ)/K has degree three because Q(ζ) has degree six over Q and intersection with K is Q(ω). The automorphism σ:ζ→ωζ fixes K (and 1/sqrt(3)). It permutes |T_r> cyclically. Any branch output amplitude after fixed stabilizer operations on n copies, and additional fixed stabilizer inputs, transforms to the corresponding amplitude for a different r. A branch's probability is zero iff every output amplitude is zero. Since field automorphisms preserve zero, a branch impossible for one tick is impossible for all. Refinement into individual classical outcomes covers discarded output registers and arbitrary classical randomization (nonnegative probabilities). An unambiguous outcome would have to vanish for two ticks and not the third, contradiction.

This also applies to a clock-integrated collision processor required to report r for every unknown data input: choose maximally mixed stabilizer data. After inverse collision the data is I/3 independent of r. It provides no nonstabilizer reference and cannot bypass the obstruction. It does NOT rule out additional independently calibrated magic states, non-Clifford controls, or approximate tick inference. It is not an impossibility of distinguishing orthogonal states in general.

One-copy optimal stabilizer minimum-error success is exactly

    P_stab=(1+2 cos(2π/9))²/9 = 0.7123860142.

Every refined adaptive stabilizer outcome is proportional to a rank-one stabilizer projector (finish with stabilizer basis measurements; contract fixed stabilizer ancillas). Thus average success for equiprobable r is at most max over the 12 pure qutrit stabilizers and three r of squared overlap, since effects sum to I with total trace three. The maximum is attained by the ordinary Fourier basis, assigning each outcome to the corresponding r. The direct finite 12-state overlap census proves the maximum via the nine quadratic phases and three computational states; the three Fourier overlaps are 0.712386, 0.201690 and 0.085924 in some order. Explicit exact overlap-zero census extends to all 360 two-qutrit stabilizers and all 30,240 three-qutrit stabilizers. There are respectively 0, 6 and 423 stabilizer vectors orthogonal to all three hypotheses, and none orthogonal to only a proper nonempty subset. This is an exact cyclotomic coefficient test (Φ9(z)=z⁶+z³+1), not numerical small-probability thresholding.

### Minimal calibrated magic reference

The previous collision injection gives a constructive way to bypass the Galois obstruction. Use one *calibrated* inverse-T program |T†>=Σ_j ζ^(-j)|j>/sqrt(3) on an unknown |T_r>. The measured collision label e gives phase ζ^(-[x-e]_3) after affine permutation correction. Apply the Clifford correction ω^(-q_e(x)), q_e(x)=(x-e-[x-e]_3)/3. The output exponent is exactly

    x - 3rx - [x-e]_3 - 3q_e(x) = e - 3rx.

The resulting state is Z^(-r)|+> up to overall phase, so ordinary Fourier measurement reveals r with certainty. All 27 exponent identities replay exactly. Thus among stabilizer operations with any number of same-tick copies, zero calibrated nonstabilizer resources cannot give exact readout, while ONE calibrated inverse-T state suffices. This is a sharp count for nonstabilizer resource states in this ideal model, not an optimization over energy references, T-state distillation costs, noisy gates, or types and dimensions of resource. Once r is known, other same-tick |T_r> copies become calibrated T resources by a Pauli correction; this can amortize the reference only when the tick source remains common and stable. The single calibrated state is consumed, not returned catalytically.

## 2. Finite energy reference: optimal approximate versus exact flagged ticks

Give the decoded program energy H=Δ diag(0,1,2), and an independent nondegenerate N-level battery in pure state η=Σ_n sqrt(p_n) exp(iα_n)|n>, with energies nΔ. Assume every readout POVM commutes with total bare energy, but allow arbitrary non-Clifford controls *within a degenerate total-energy sector*. Number-basis phases can be calibrated; the branch-dependent clock phase is unknown. No extra uncounted energy reference is allowed.

The operational state is the total-energy twirl. At total energy eΔ, the unnormalized state for r has amplitudes

    (1/sqrt(3)) ζ^j ω^(-rj) η_(e-j),   j=0,1,2.

Missing battery levels are zero. The sector probability Σ_j p_(e-j)/3 is independent of r. Each sector is a symmetric three-state discrimination problem. Symmetrizing any measurement under the tick group preserves mean success. A covariant minimum-error POVM seed has diagonal entries 1/3 and off-diagonal magnitudes at most 1/3 by positivity, so the maximum is attained by a matched Fourier measurement. Summing sectors gives the exact optimum

    P_ME = (1/9) Σ_e (Σ_j sqrt(p_(e-j)))²
         = 1/3 + (4/9) γ_1 + (2/9) γ_2,

    γ_k = Σ_n sqrt(p_n p_(n+k)).

The maximum over all N-level references equals the largest eigenvalue of a real Toeplitz matrix with diagonal 1/3, first off-diagonals 2/9 and second off-diagonals 1/9. A pure positive eigenvector attains it. Mixed batteries cannot improve the optimum, by convexity of discrimination success and pure-state decomposition. For N=16, 32, 64, 128 the numerical maxima are 0.97850459, 0.99412304, 0.99846362 and 0.99960724, with eigen-residual below 1e-13. A normalized discretized sine reference gives rigorous Θ(N^-2) optimal error: γ1≤cos(π/(N+1)), so 1-P_ME≥(4/9)[1-cos(π/(N+1))]; the sine vector saturates γ1 and shift triangle inequality gives 1-γ2≤4(1-γ1), hence 1-P_ME≤(4/3)[1-cos(π/(N+1))].

Now require a strict flag, never an incorrect accepted tick. In a sector with all three amplitudes nonzero, reciprocal state vectors show the optimal equal-prior unambiguous success is three times the smallest *normalized* component probability. Proof: the covariant reciprocal vectors have entries inversely proportional to the amplitudes, and the sum of their projectors must be ≤I. If one or more amplitudes vanish, any hypothesis is in the span of the others, so none can be identified unambiguously. The exact optimum over sectors is therefore

    P_UD = Σ_e min(p_e,p_(e-1),p_(e-2)).

This is constructively attained by a flag filter in each sector, multiplying the j amplitude by sqrt(min(p)/p_(e-j)), then reading the successful equal-amplitude Fourier states. This sector-preserving Kraus operator has norm≤1 and can be dilated with a degenerate flag. All accepted outcomes are exact. Any failure is explicitly marked.

For arbitrary p on N levels, apply the layer-cake identity to min(p_e,p_(e-1),p_(e-2)). For a superlevel set A of occupied ladder positions, the number of consecutive triples inside A is at most max(0,|A|-2), bounded by max(0,1-2/N)|A|. Integrating gives the sharp resource theorem

    max P_UD = max(0,1-2/N),

attained by the uniform reference. Mixed batteries cannot improve this optimum by convexity. Thus perfect tick identification is impossible for any finite energy reference in this model, but heralded exact ticks are feasible with success approaching one. At N=128, approximate optimized readout succeeds at 99.960724%, while exact flag readout is capped at 98.4375%. For accepted exact-readout probability 1-ε, a reference needs N≥2/ε; approximate readout requires only N=Θ(1/sqrt(ε)). That is a sharp distinction between precision and an error-free accepted computational frame.

## 3. Processor integration and correlated-control limits

Upon inverse collision, the data and the tick program factor exactly. A failed program filter does not disturb the data except leaving its known-form but unknown-Z^r frame. If several independently prepared probes share the SAME externally supplied tick r, each with its own uniform N-level battery, their strict flag success gives an exact clock with probability 1-(2/N)^k after k probes. The corrected unknown data then has unit conditional entanglement fidelity, including its reference. A minimum-error unflagged readout instead produces the residual phase channel Σ_delta P(delta) Z^delta ρ Z^(-delta); its entanglement fidelity is exactly P(delta=0). For N=8, three independent strict probes yield 98.4375% success; for N=16, three yield 99.8046875%. These are not clones of unknown input; probes must share a calibrated tick source. A common unknown systematic offset r→r+b survives every such repetition and produces logical Z^(-b) if unaccounted for. Thus protected Bell and codeword readouts from the previous pass do not remove the need to calibrate the physical phase reference.

The exact flag mode can be composed with the previous located-erasure logic only when the failures genuinely erase designated child cells, and the remaining resources and parent Bell recovery satisfy the earlier hypotheses. We do not identify one logical clock with many independent physical clock copies or pretend that logical energy is the sum of one-share energies: QEC makes code-projected single-share Hamiltonians scalar. The energy-spectrum theorem is stated for the decoded clock program, or a genuinely engineered logical three-level Hamiltonian. Its optimal non-Clifford readout is an additional control, not a stabilizer operation magically generated by the battery's variance. A battery in a coherent superposition, reference preparation, and successful readout consumption are physical resources; no exact catalytic reset or autonomous schedule is asserted.

## Replay

Standalone control.mjs was run directly in V8. It verifies 91,836 exact cyclotomic overlap-zero tests across all 30,612 stabilizer states through three copies, nine orthogonality checks, independent numerical reference optimization at ten ladder sizes, and 400 random reference/filter instances. The all-finite-copy Galois obstruction and resource optima are analytic; the diagonalization is numerical. No circuit-level energy-symmetric non-Clifford factory, physical hardware experiment, or complete TOE is claimed.

