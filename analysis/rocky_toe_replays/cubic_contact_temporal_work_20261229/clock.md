# A phase-locked 3:1 gear can be quiet but computationally dark

Intake [Life v0.12](https://github.com/wilcompute/W33-Theory/commit/559f6434b1cbde6df87557f59a00d2d6374318bc), especially its reciprocal lock clock and supplied quiet-vacuum dressing. For comparison with interference localization in finite graphs, [Vidal et al., Aharonov–Bohm cages](https://arxiv.org/abs/cond-mat/9806068). This is a new finite pair control with payload holonomy, not a claim of physical cage localization or full gravity.

## 1. Reciprocal 3:1 phase locking

Let two reversible counters have periods p=9,q=3, and compare their phases using mismatch r=i−3j mod9. The lock manifold P is the set r=0, comprising three states. Use the supplied local energy H₀=V(r), V(0)=0, V(r)>0 otherwise. A tick shifts i or j by ±1; the elementary time-independent Hamiltonian is
    H=H₀−J_A(S_A⊗U_A+adjoint)−J_B(S_B⊗U_B+adjoint).
It has exact gear translation symmetry (i,j)→(i+3,j+1). The tick operators are reciprocally enabled in both directions, without a leader or global schedule. At strong mismatch penalty, coherent gear transitions are virtual. For constant V(r≠0)=Δ and trivial payload, the leading gear amplitude is −4 J_A³ J_B/Δ³, via the four shortest orderings of three A ticks and one B tick.

Here is an operational count/phase distinction even for this scalar model. Give positive-direction tick edges independent phases α,β. The shortest gear has phase 3α+β. But the B-only full winding (0,3) returns to the same locked state, giving the common diagonal shift −2 J_B³ cos(3β)/Δ² in perturbation theory. The independent phase response can therefore be dominated by a loop that ticks one local clock while making no gear advance. Subtracting the common shift and differentiating the leading bandwidth instead detects the 3:1 gear phase. Locking the fractional phases does not fix all signed local currents or actual event counts. These are stationary spectral response statements, not claims of a monotonic real-time winding rate.

## 2. Exact destructive interference of the 3:1 gate

Now choose actual payload transport U_A=X, U_B=Z on one qubit, with both reverse tick gates equal to their forward gates. They anticommute. Expand the standard Feshbach elimination on Q=1−P: between successive P vertices, irreducible hopping histories multiply payload matrices and have positive intermediate denominator products (with an overall minus sign at leading order). The four shortest gear histories have alternating signs relative to X³Z, and their sum vanishes exactly.

This is stronger than equal denominators. For any V(r)=V(−r), reverse the order of steps of an irreducible lifted path while keeping each signed step unchanged. Endpoints are unchanged, the intermediate mismatches are negated in reverse order, so the denominator product at any common resolvent energy is identical. If the total counts of A and B ticks are both odd, the two word products differ by −1. A self-reverse word with both counts odd is impossible (a palindrome has at most one odd count). Thus all odd-odd path terms cancel in the symmetric potential's resolvent expansion, even beyond the first order where they appear.

The next shortest gear uses (3,−2), because −2 B ticks are phase-equivalent to +1 modulo3. Its ten monotone histories have signs summing to 2 relative to X³Z²=X; its coefficient is −2 J_A³J_B²/Δ⁴ for uniform Δ. The nominal ordered operation X³Z at length four has disappeared, and the surviving length-five gear acts differently and counts a different number of events. Meanwhile B-only loops (0,±3) give the local operator −2J_B³ Z/Δ². They select a quiet Z=+ subband long before the gear can transport it.

## 3. Quiet-band propagation recovers at order seven

Set equal J and Δ=1. Fourier transform on the three lock states with k=0,±2π/3. Up to a common scalar correction, the leading payload splitting is −2J³Z. The leading gear term is −4J⁵ cos(k)X. At order seven the irreducible gear displacement (−6,+1) supplies seven shortest histories with signed sum1 and payload Z, giving −2J⁷ cos(k)Z. Other length-seven gear contributions having odd A and even B counts act as X and do not shift the Z=+ band to first order. Odd-odd contributions vanish by reversal. Diagonal paths cannot have odd A count at these orders, because an odd A winding would need nine A ticks. There is therefore no lower-order diagonal X term. Resolvent energy-dependence multiplies leading gear terms by 1+O(J²) and does not change these coefficients.

The −4J⁵ cos k mixing, over the quiet separation 4J³, gives a second-order shift −4J⁷ cos²k. The direct order-seven term gives −2J⁷ cos k. The quiet band width is consequently

    6 J⁷ + O(J⁸)

rather than the scalar model's leading width 12J⁴. The virtual local B winding both determines the quiet payload and masks the direct nominal gear. This provides a concrete separation between count, normalized relative phase, and ability to transport a specific logical operation. The absolute low-energy rate is not universal. The exact 54-dimensional Hermitian model has real symmetry pairing k=±2π/3, and finite matrix diagonalizations are consistent with the asymptotic coefficients.

At J=.04,.06,.08,.12, the quiet width divided by J⁷ is 6.3133,6.3314,6.2541,5.8453; quiet-to-other-band split divided by 4J³ is .9827,.9620,.9344,.8638. Leading asymptotic convergence should not be asserted uniformly at large J.

## 4. Detuning an asymmetric local orientation

If V(r)≠V(−r) the cancellation is not symmetry-forced. The coefficient relative to overall negative sign and X³Z for the four shortest histories is
    −1/(V₁V₂V₃)+1/(V₁V₂V₈)−1/(V₁V₇V₈)+1/(V₆V₇V₈).
For uniform Δ=1 this is identically zero. Keep every nonzero V equal to 1 except V(3)=2; the coefficient is exactly 1/2, restoring the nominal fourth-order operator. This is a supplied local orientation asymmetry, not a derivation of native parity selection; the reverse transition remains the Hermitian adjoint. It shows which symmetry must be changed if a quiet reciprocal lock is also expected to carry the incompatible exchange. Alternatively a physical which-history register can prevent the amplitudes from reaching the same state, at a record-capacity cost; no such hidden register is supplied in the tested model.

Replay: integer irreducible path counts, exact signed ordering sums, sharp asymmetric coefficient, and full real-matrix diagonalization in Node.js. No CI/hardware claim. The clock geometry and energy are chosen finite comparators, not a TOE, clock arrow or full causal gravity derivation.


