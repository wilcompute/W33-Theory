# H27 gate with small transient leakage, and a checkerboard tunneling control

Reproduce both results with `python3 replay.py` (standard library only). Comparison point: [the original paired H27 model and synchronized revival](https://github.com/wilcompute/W33-Theory/blob/58abdd57af05d1653337021902d33dfb16ea63f5/analysis/rocky_toe_replays/sufficient_refinement_and_h27_revival/entangler/README.md). Checked master at 60a596216b67df8de569ee2a257fd74680227341; the incoming 50f0a3e report does not replace this gate model.

## 1. A low-leakage sequence and an exact arithmetic exclusion

Let d = 2Δ, x = t/d, θ = dT. In the equal and unequal logical label sectors r = 2 and −1, the original dimensionless two-level Hamiltonians are

    H_r/d = [[0, −sqrt(2) r x], [−sqrt(2) r x, 1−r x]].

Write their splittings divided by d as f_r. Then f₂² = 1−4x+36x², f₋₁² = 1+2x+9x²; peak leakage from the input code is 32x²/f₂² and 8x²/f₋₁² respectively. Exact final return requires f₂θ = 2πn and f₋₁θ = 2πm. The relative equal-to-unequal phase is (−1)^(n−m) exp(i 3xθ/2). For input |+,+>, where both qutrit amplitudes are uniform, the output coefficient matrix has unit-modulus off-diagonal entries and a common diagonal phase (apart from the overall normalization 1/3). The off-diagonal rows' inner products vanish exactly when the relative phase is exp(±2πi/3). Thus either of these phases yields a maximally entangled two-qutrit state.

**Weak revival sequence without adding controls.** Choose n/m = (m−1)/m and the small solution x of f₂/f₋₁ = n/m. If ε = 1/m, then x = ε/3 + 5ε²/9 + 61ε³/27 + O(ε⁴). The single-period relative angle, modulo 2π, is π[4ε/3+16ε²/3+664ε³/27+O(ε⁴)]. For large even m, use N = m/2−2 periods. The linear-in-ε phase error cancels, giving 44π/(27m²)+O(m⁻³); Bell-target infidelity is 4(1−cos(error))/9 = O(m⁻⁴), with exact final return throughout this family. Worst-case peak leakage scales as 32/(9m²), and dT_total ∼ πm². At m=80 the original model's peak leakage drops from 83.66% at its fast revival to **0.05899%**, with zero final leakage ideally and Bell-target infidelity **1.77e−7**. The price is dT_total ≈19019. A fixed-duration ±0.1% hopping miscalibration gives final leakage up to 3.36e−6 and a complex code-amplitude-ratio deviation of 0.00425; these are point tests, not a fault threshold.

**Exact target is excluded for an unmodulated original pulse.** This includes repetitions without any intervening operation. Define z = dT/(2π), y = tT/(2π). Then n² = z²−4zy+36y² and m² = z²+2zy+9y². The desired phase and parity require K = 9y integer with 3 not dividing K. Subtract the two frequencies' squares to see that U = 9z is rational. Since (U+K)² = 81m²−8K² is integral, U is integer. Subtraction and a second linear combination give

    6 U K − 27 K² ≡ 0 (mod 81)
    U² + 18 K² ≡ 0 (mod 27).

The first congruence forces 9|U, and then the second contradicts 3∤K. The script checks all residues modulo 81 independently. This is an exclusion of the exact Bell-producing phase with exact return in this one-control Hamiltonian, not an exclusion of entanglement or of all possible pulse shaping.

## 2. A separate control yields an exact Bell-producing gate

Let u = s/d independently tune the edge *between* the two violated-check syndrome states, while x controls the edges between the code and each violated-check state. In the original notation for the pair-exchange operator J = P+P†+Q+Q† and projector Π onto the original joint code within the opposite-syndrome orbit, use −t[ΠJ(1−Π)+(1−Π)JΠ]−s(1−Π)J(1−Π). The original check penalty remains. The check projectors commute with the product H27 symmetries preserved by J, so this construction retains those symmetries. The projectors enlarge physical support; there is no claim that a bare two-site interaction generates the independent knob.

Now f_r² = (1−ru)²+8r²x². Equate the frequencies by setting x²=(2u−u²)/8 and f=√(1+4u). For any positive integer m, set q=2/(9m), u=2q²+q√(1+4q²), and θ=2πm/f. This reaches both full revivals and the exact target phase 3uθ/2=2π/3. As m increases the peak leakage tends to zero as 16/(9m) and θ∼2πm.

**Time/leakage tradeoff.** Both pulse families approach the same product, (dT) p_peak → 32π/9. In fact at exact return the bare code phase equals exp(−i e_r θ), where e_r=[1−ru−f_r]/2 is the lower eigenvalue in units of d. For any weak sequence in these two-level matrices with u→0 and x→0, the magnitude of the phase rate difference is 6x²(1+o(1)), while the worst-sector full peak is 32x²(1+o(1)). A square pulse with exact return and phase tending to ±2π/3 necessarily has liminf (dT)p_peak ≥32π/9. This bound is for these supplied static matrices only, not for optimized dynamic controls, noise, or fault-tolerant gates. For context on phase via cyclic detuned evolution see [PRX Quantum 4, 030312](https://doi.org/10.1103/PRXQuantum.4.030312).

## 3. Extra: checkerboard tunneling in the leading transverse model

Compare the prior [full cubic shell and single-ribbon amplitude](https://github.com/wilcompute/W33-Theory/blob/58abdd57af05d1653337021902d33dfb16ea63f5/analysis/rocky_toe_replays/sufficient_refinement_and_h27_revival/neutral/README.md). Here take the reduced even L×L square torus with only nearest-neighbor exclusion hops between columns. Scale the energy by (L/6) λ² E*. The diagonal cost of a set S of sites flipped relative to one checkerboard is the graph cut |∂S|: precisely those bonds stop being unlike. Put off-diagonal −τ for an allowed exchange. The minimum number of exchanges between complementary checkerboards is N=L²/2, because each hop changes at most two sites. At equality every site is changed exactly once, so the used bonds form a perfect matching; conversely every ordering of any perfect matching is allowed.

The first tunneling coefficient in this reduced model is −W_L τ^N, with W_L the sum over ordered matchings of the product of inverse intermediate cuts. All paths have the same sign; both checkerboards have identical diagonal self energies by translation. The exact recurrence starts at W(∅)=1 and adds W(S)/|∂(S∪e)| to W(S∪e) for every bond e disjoint from S, replacing the denominator by 1 at the endpoint. At L=4, there are 272 perfect matchings, 10,967,040 shortest ordered paths, and W₄=48162641/30870000. The leading level splitting in cut-energy units is 2W₄ τ⁸. For larger even L, substituting the single-ribbon τ ∝ λ^(L−2) yields the candidate reduced-model microscopic exponent 2+(L−2)L²/2 after restoring the energy scale. This is **not** a proof of the full cubic splitting: longer-range irreducible excursions and energy-dependent terms are not bounded here, and L=4 is a reduced-control benchmark, not an extension of the prior L≥6 microscopic calculation.
