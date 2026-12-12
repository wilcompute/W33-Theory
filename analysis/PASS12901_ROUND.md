# Pass 12901: GUT thresholds of the E₆ 650 + 78 vacua shift the hybrid's α₃ mismatch by −14 to +8 (only 3 of 23 vacua keep |δ| < 0.5); the accidental light state is a (1,3,0) that stops α₁ and α₂ from meeting; no single cubic coupling removes the SO(10) leftovers; A's inverted-ordering version predicts m_ββ = 22–48 meV (LEGEND-1000 range); A at the current inputs is unchanged

Claude track. Follows Pass 12706 (which committed the 2026-11-23 reservation late). **Not a theory of everything.**
- Scripts: `toe_pass12901_e6.py` (≈30 min) and `toe_pass12901_lepto.py` (≈2 min).
- Certificates: `data/toe_pass12901_e6.json` and `data/toe_pass12901_lepto.json`.
- Tests: `tests/test_toe_pass12901.py`, 5 tests passing.
- The status page has a new prediction row and new `status.json` keys (`A_mbb_NO`, `A_mbb_IO`).

## (6, new) GUT thresholds of the full heavy spectrum: the decisive E₆ check

Pass 12706 showed that the 25 Q + U-only vacua of the 650 + 78 superpotential leave no massless leftovers. That is necessary for unification but not sufficient, because the heavy spectrum is spread out: at a typical vacuum it spans about two decades.

**Computation (one loop, supersymmetric Dynkin weights):**
- **Heavy chiral superfields:** 663–664 at each vacuum. Their masses are the eigenvalues of the 728×728 superpotential Hessian. Their SM weights come from the Casimirs: s₃ = ⟨C₃⟩/8, s₂ = ⟨C₂⟩/3 and s₁ = (3/5)⟨Y²⟩ per state.
- **Massive vector multiplets:** 64–65. Their masses come from the D-term Gram matrix 2g²⟨[T, v]†[T, v]⟩, normalised so that the 27 has index 3, with g_G = 0.737. Each contributes −3s for the vector plus s for the eaten chiral multiplet.
- **The 27 + 27̄ pair that holds Q + U:** optionally included. Its heavy remainder (D, d^c, L, H_u, e^c, ν^c blocks) is included at η₆₅₀ = 1 or 0.1.
- **Overall scale:** fixed by requiring α₁ = α₂. The output is the shift of the hybrid's two-loop mismatch δ₀ = α₃⁻¹ − α₁⁻¹ = +0.26 at M₁₂ (Pass 12702).

**Checks:**
- At every Q + U vacuum, the heavy states plus the unbroken SM vector multiplets add up to complete E₆ content (non-universality < 10⁻⁶).
- At an SO(10)×U(1) vacuum, where the heavy states form complete SO(10) multiplets, the shift is exactly 0.
- Changing g by ×0.5 or ×2 changes nothing. This holds exactly: the vector contribution is proportional to the unbroken adjoint, and refixing the scale absorbs it.

| 23 Q + U-only vacua (light-triplet vacua excluded) | shift of δ |
|---|---|
| median (interquartile range) | +1.15 (−3.4 to +4.2) |
| range | −13.9 to +7.7 (standard deviation 5.6) |
| vacua with \|0.26 + shift\| < 0.5 | **3 of 23 (13%)** |
| adding the 27 + 27̄ remainder (η = 1 or 0.1) | changes the shift by ≤ 1.4; 2 of 23 then keep \|δ\| < 0.5 |

> **Erratum (Pass 12902):** the hypercharge weights of D, u^c and d^c in the 27 + 27̄ remainder were 3× too small. With corrected weights, 1 of 23 vacua keeps |δ| < 0.5 (η = 1), and the largest change at any vacuum is 0.89. The 650 + 78-only numbers are unaffected. See `PASS12902_ROUND.md` (2).


**Reading:**
- In this realisation, the hybrid's two-loop agreement (δ = +0.26) is not a prediction. GUT thresholds of order ±5 dominate it, and only 2–3 of 23 vacua land within 0.5.
- Large thresholds from big E₆ representations are expected. For context, see the SUSY-E₆ threshold estimates of [arXiv:1602.04271](https://arxiv.org/pdf/1602.04271), the renormalizable SUSY E₆ models of [Bajc–Susič](https://ar5iv.arxiv.org/html/1310.4422) and [Babu–Bajc–Susič](https://link.springer.com/content/pdf/10.1007%2FJHEP05%282015%29108.pdf), and the E₆ vacuum-by-vacuum unification analysis of [arXiv:2403.20278](https://arxiv.org/pdf/2403.20278).
- The other track's pure-650 heavy-block threshold (`2026-12-01_pure650_quantum_perfect_VM_noise_trinification.md`) is a different setup: a non-SUSY mediator at an SU(5)-symmetric point. There the shift is universal, consistent with the zero found here at symmetric points.
- **Consequence:** the 650 + 78 light-Q + U route now carries three costs: two tuned couplings (Pass 12705), the choice of vacuum, and threshold luck at about 1 in 8. The pseudo-Goldstone route (Passes 12714–12718) and the orbifold-threshold window of Passes 12730–12731 remain the hybrid's live options.
- **Scope:** the exotic components of the three matter 27s, and their masses, are not modelled.

## (1) The accidental light state

**Identity:** at the 2 of 25 Q + U-only vacua with a light multiplet, it is **exactly a (1,3,0) weak triplet** (3 of 3 states), at 4–5×10⁻⁶ of the heaviest mass.

**Not a level crossing:** following the vacuum under ±2% changes of each coupling gives d ln m/d ln p = −4.9 to +7.1 (for l₁, l₂, m₂, k₁, k₂). The vacuum is never lost and the state stays light throughout, so its mass is parametrically suppressed.

**Unification:**
- At the implied mass of 4×10¹⁰–1.5×10¹¹ GeV (taking the heaviest state at 1–3×10¹⁶ GeV), α₁ and α₂ never meet below 10¹⁹ GeV.
- A (1,3,0) alone needs to be well above 10¹⁶ GeV: at 10¹⁶ the hybrid's δ becomes +2.1, and at 2×10¹⁶ it is +1.2.
- These two vacua are ruled out for the hybrid.

Over all 25 vacua the lightest multiplet varies (colour triplets, (3,2,±5/6), octets, (1,3,0)): there is no common light state.

## (5) Which coupling removes the SO(10) leftovers?

Each of the four cubics (tr X³, the dd̄XXX invariant, 78·78·650, 650·650·78) was switched off in turn, on two parameter sets, and the Q + U-only vacua were redone with full mass matrices:

| coupling switched off | Q + U-only vacua (set 0 / set 1) | with extra massless states |
|---|---|---|
| l₁ (tr X³) | 0 / 6 | 0 |
| l₂ (dd̄XXX) | 10 / 5 | 0 |
| k₁ (78·78·650) | 3 / 5 | 0 |
| k₂ (650·650·78) | 11 / 0 | 0 |

**No single coupling is responsible.** Every E₆ Q + U-only vacuum is free of massless leftovers with any one cubic removed. The massless (8,1,0) + (1,3,0) of Pass 12705 comes from **truncating the field content** to SO(10)'s 45 + 210. The rest of the 650 (the 1, 54, 16, 144 and 10 pieces) gives those states masses, whatever the couplings.

## (2) A with inverted ordering (m₃ = 0)

Same MFV model and sampling as Pass 12706, with IO masses m₁ = 49.1, m₂ = 49.9 meV:

| ordering, Λ | success | P(cos α > 0) | P(cos δ > 0) | m_ββ 95% (prior → successful) | Σm_ν |
|---|---|---|---|---|---|
| NO, M_GUT | 8.8% | 0.633 | 0.502 | 1.4–3.7 → 1.4–3.7 meV | 58.6 meV |
| **IO, M_GUT** | **12.2%** | **0.799 ± 0.008** | 0.473 | 18.8–48.4 → **21.6–48.4 meV** (median 44.7) | 99.3 meV |

**What changes with inverted ordering:**
- The Majorana phase enters m_ββ directly, and leptogenesis pulls it towards 0. That pushes m_ββ to the top of its band, 22–48 meV.
- This is inside LEGEND-1000's (9–21 meV) and nEXO's sensitivity. **Inverted-ordering A predicts a ton-scale 0νββ signal.**
- Σ = 99 meV is already disfavoured by DESI in ΛCDM. It is allowed in w₀w_a.
- δ shows a slight preference (0.473, 3.3σ from 0.5), too weak to test.

## (3) A at the current inputs (M_t = 172.80, μ₀ = f_a = 2.48×10¹⁰ GeV)

- **Degeneracy imposed at f_a instead of M_GUT:** success 9.0% vs 8.8%. The MFV tree terms dominate the radiative running, so nothing changes. m_ββ is unchanged.
- **N mass from the PQ field:** y_N = √2 M₀/f_a = 7.1×10⁻⁴.
- **Reheating window with pre-inflation PQ breaking (H_I ≲ 1.4×10⁵ GeV, Passes 12726–12727):**
  - thermal resonant leptogenesis needs T_RH ≳ M₀/5 = 2.5×10⁶ GeV;
  - no PQ restoration needs T_RH < f_a;
  - instantaneous reheating allows up to 3.2×10¹¹ GeV.
  - The window is **2.5×10⁶ < T_RH < 2.5×10¹⁰ GeV**: compatible.

## (4) Status page

The Quartic Zero Decision Map has a new live-prediction row: A's m_ββ is 1.4–3.7 meV for normal ordering and 22–48 meV for inverted, with kill conditions and timing (JUNO, LEGEND-1000, nEXO). `build_toe_status.py` writes the keys `A_mbb_NO` and `A_mbb_IO`.

## Status

- **Hybrid via E₆ 650 + 78:** disfavoured. It now carries two tunings plus threshold luck at about 13%.
- **A:** survives at the current inputs. Its 0νββ prediction now depends on the mass ordering, so JUNO decides which version is tested.
