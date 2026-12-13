# Pass 12954 — With the opposite sign, the magnetic Higgs potential gives the leading-order quark pattern: one heavy family, aligned up and down sectors, a discrete light mass; Georgi–Jarlskog fails at tan β = 1

Claude track. Reservation 2026-12-13 (empty commit). Scripts:
- `analysis/toe_pass12954_localized_higgs.py`
- `analysis/toe_pass12954_vacuum_anatomy.py`
- `analysis/toe_pass12954_two_sector_localized.py`
- `analysis/toe_pass12954_gj_double_ratio.py`

Each writes the matching `data/toe_pass12954_*.json`. Test: `tests/test_toe_pass12954.py`.

## 0. Parallel commit 6f5a3d390, read in full (cited, not re-derived)

Their §3 covers my planned item 1 for the **stabilising sign**. They minimised +λ∫|H|⁴ on the 12 charge-2 LLL modes and found Yukawa singular values (1, 0.73, 0.58) with no hierarchy. Their two-sector cross-couplings likewise gave no hierarchy.

Their §5 has two more results relevant here:
- The E₆ 27 equals V_H ⊗ (1 + 8) of a PSU(3) centraliser.
- The cubic restricted to the distinguished triplet is exactly f₀f₁f₂.

This pass reuses their basis code verbatim (via `exec`, as their own scripts do) and changes only the sign.

## 1. The opposite sign: V = −∫|H|⁴ + b∫|H|⁶ at unit norm

**Exact statement (from 35192561d's isometry).** A Higgs vev equal to the projection of ψ² onto the charge-2 modes, with ψ a charge-1 section, gives Y ∝ c cᵀ: an exact rank-1 Yukawa.

**Numerically:**
- The best perfect square has singular values (1, 10⁻¹⁴, 10⁻¹⁴) and L4 = 3.078.
- A coherent state (reproducing kernel) at any point is also exactly rank 1 (s₂ < 3·10⁻¹⁴), with L4 between 3.11 and 3.32.

| potential | vacuum | Yukawa singular values |
|---|---|---|
| +∫\|H\|⁴ (parallel 6f5a3d390) | spread out, L4 = 1.379 | (1, 0.73, 0.58) |
| −∫\|H\|⁴ (b = 0) | concentrated, L4 = 3.376, overlap 0.98–0.9995 with one coherent state | **(1, s₂, ≲ 2·10⁻⁸)** with s₂ ∈ {≈0, 0.0186, 0.0322, 0.0557} |
| b ≤ 0.1 | concentrated | rank ≤ 2, s₂ ≤ 0.08 |
| b = 0.2 | partly concentrated | s₃ 0.06–0.23 |
| b ≥ 0.3 | spread out | democratic, as the parallel result |

The 40 maximisers are degenerate to 2·10⁻⁹ but separated by barriers: straight-line interpolation drops L4 from 3.376 to 2.81. **So s₂ is a discrete label of degenerate vacua, not a modulus.** Presumably these are charge-2 symmetries that do not act on the charge-1 families (suspected, not shown).

## 2. Two concentrated sectors (items 2 and 4)

Each sector has −∫|H|⁴. The cross-coupling term is 2η∫|H_h|²|H_k|².

| η | result |
|---|---|
| −0.5, −0.2, −0.05 (attractive) | the sectors co-localise: **\|V_tb\| = 1, \|V_cb\| < 4·10⁻⁸, J < 10⁻¹⁶**; both sectors s₂ ∈ {0, 0.0186, 0.0322, 0.0557} |
| +0.05 | \|V_cb\| = 0.87, up s₂ = 0.0005 |
| +0.5 (repulsive) | \|V_tb\| anywhere in 0–1: large mixing |

**Reading:** the attractive branch produces the standard *leading-order* quark picture with no inputs:
- a heavy third family;
- a light second family with a discrete ratio;
- a massless first family;
- aligned sectors, |V_tb| = 1.

The repulsive branch gives large mixing, the qualitative lepton pattern. That is toy-level only: there is no separate charged-lepton or Weinberg-operator construction.

**What fails** (P = 0 on the 7-observable fair null, because of exact zeros):
- m_u = m_d = 0;
- V_cb = V_ub = 0;
- J = 0, so the local potentials give no CP violation (item 4);
- the smallest nonzero s₂, 0.0186, is 5.5 times m_c/m_t = 0.0034.

**Coincidence note:** 0.0186 ≈ m_s/m_b (0.020) and 0.0557 ≈ m_μ/m_τ (0.0595), each within 0.03 dex. Three log-uniform values match two of three targets within 0.05 dex with probability about 0.02, and the tolerance and the sector assignment were chosen after seeing the values. **This is not evidence.**

## 3. Item 3: Wilson lines (argument, not computed)

A constant U(1) Wilson line shifts every LLL wavefunction centre by A/B, independent of the charge q. It therefore acts on H₁ and H₂ as the same spatial translation, which leaves the Yukawa singular values invariant. **Abelian Wilson lines of this U(1) cannot supply the first family or V_cb.** That needs a second U(1) with charge-non-proportional flux, or a non-abelian family Wilson line. Labelled as an argument, not a computation.

## 4. Payne/W33 intertwiner phases (item 4)

The cubic on the distinguished triplet is f₀f₁f₂ with a real coefficient (parallel §5). The concentrated vacua give J = 0 in every attractive case. **Neither source gives a δ_CP prediction**; a CP phase has to come from a complex potential coupling or from the H27 central character. Open.

## 5. Item 5: non-finite SU(5) + 45_H at tan β = 1, second generation

The double ratio R = (m_s/m_μ)/(m_b/m_τ) is RG-invariant up to the one-loop top-vertex term.
- **Measured:** R(M_Z) = 0.321 ± 0.007, which runs to R(M_X) = 0.335 ± 0.007 (SM to μ₀ = 3.3e10 GeV, then MSSM with tan β = 1).
- **Predicted:** Georgi–Jarlskog with the 0.093 admixture that fixes b–τ (Pass 12952) gives (1/3)/0.71 = **0.469**, which is **40% too high**.
- **Needed:** y_μ/y_s ≈ 4.2 at M_X, not 3.

This is consistent with the published preference for Clebsch ratios of 9/2 or 6 over 3 ([Antusch–Spinrath, arXiv:0902.4644](https://arxiv.org/abs/0902.4644)), so the direction is not new. In addition, a non-finite model loses the g_t² = (8/5)g² top boundary, so **the non-finite route gives up the top prediction and needs non-minimal Clebsches for the second generation.** The closure stays paused.

## Status

A : B′ = 1.27, unchanged; this pass touches only flavour.
