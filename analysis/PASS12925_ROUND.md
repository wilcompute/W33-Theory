# Pass 12925 — Completion C-DM made quantitative: relic, ledger, vacuum stability, and the two halves that do not meet

Claude track. Script `analysis/toe_pass12925_cdm.py`. Data `data/toe_pass12925_cdm.json`. Test `tests/test_toe_pass12925.py`. Ledger: `analysis/toe_ledger.py` gains a C-DM row (A : B′ unchanged at 1.10).

**C-DM** is: conjecture C (Passes 12922–12924) carried by a gravity-only, fermion-heavy dark sector that is also the dark matter.

## 1. Relic abundance (corrects Pass 12924 §4)

**Inputs** ([Clery, Mambrini, Olive, Verner, arXiv:2112.15214](https://arxiv.org/abs/2112.15214)):
- Thermal rate β₁/₂ T⁸/M_P⁴ with β₁/₂ = 11351π³/20736000 ≈ 0.017 (Eq. 90, reduced M_P), read from the paper's PDF.
- Relic formula: Eq. (41).

**Result:** instantaneous reheating needs **T_rh = 1.4–1.7×10¹³ GeV** for 4–64 fermion degrees of freedom (M = 6.9–3.4×10¹⁰ GeV).
- Scattering off the inflaton condensate is of the same order here (their Eq. 78 ratio is O(1) for m_φ ~ 3×10¹³ GeV), which lowers T_rh by up to 2^(1/3).
- So **T_rh ~ 10¹³ GeV, not μ₀.** Pass 12924's "T_rh ≈ M ≈ μ₀" applied Garny et al.'s heavy-mass limit outside its range, and is withdrawn there with a pointer to this pass.

**Requirement:** high-scale inflation, with m_φ ~ 10¹³ GeV and ρ_end ~ 10⁶⁴ GeV⁴ (Starobinsky-like).

> **CORRECTED in Pass 12926:** §1 counts only thermal production. Inflationary gravitational production of a fermion lighter than H_e ([Chung et al. 1109.2524](https://arxiv.org/abs/1109.2524), Eq. 28) dominates, and at T_rh ~ 10¹³ GeV it overproduces by about 10⁴–10⁵. The relic needs **T_rh ~ 10⁸ GeV** (a factor-10 band). The §3 ledger factors for dark matter and baryogenesis are revised in 12926.

## 2. Vacuum stability through that inflation: passes, non-trivially

A metastable Higgs (λ < 0 above μ₀) survives high-scale inflation only within a window of the non-minimal coupling.
- **The window** (Herranen–Markkanen–Nurmi–Rajantie convention, V ⊃ ½ξRh²):
  - [1407.3141](https://arxiv.org/abs/1407.3141): ξ ≳ 0.1 during inflation.
  - [1506.04065](https://arxiv.org/abs/1506.04065): trouble from ξ ≳ 1 after inflation. For ξ above the conformal value 1/6, the Higgs is effectively massive during inflation and is not displaced.
- **Conversion:** their convention has the opposite sign to Catinari et al.'s, so C's conformal ξ = −1/6 is their +1/6.
- **Result: inside the window.** The value C needs is one of the values that protect the vacuum during the inflation C-DM requires.
- **Caveat:** the exact window depends on H_inf and the reheating history. We used the papers' stated thresholds, not a recomputation.

## 3. Ledger (convention of `toe_ledger.py`; not a change to any existing factor)

| factor | value |
|---|---|
| M_t sharpness: W × ⟨prediction × likelihood⟩, N log-uniform over [4, 16–256] dof, both α_s, both M_t readings | 14.7–21.6 |
| trials: ξ = −1/6 among ~3–5 natural values | 1/5–1/3 |
| prescription I (C vanishes in II) | 1/2 |
| trials: coincidence M ~ μ₀ (same as A's f_a ~ μ₀) | 1/8 |
| dark matter: Ω ∝ T_rh³, T_rh log-uniform 10⁹–10¹⁶ GeV | 0.052 |
| baryogenesis: thermal leptogenesis at T_rh ~ 10¹³ GeV (A's factor) | 1.08 |
| **C-DM evidence vs SM** | **0.010–0.025** |

For comparison, A is 0.026–0.041 and B′ is 0.013–0.048.
- **C-DM is the same order as both.** Its whole strength is the sharp M_t prediction.
- Its only near-term test is FCC-ee M_t. The dark sector itself is gravity-only and practically invisible.

## 4. Can anything other than C distinguish prescription I from II? (item 3)

Prescriptions I and II differ by a finite term ∝ ξ·STr M⁴·ln Ω². That term amounts to a non-polynomial local counterterm, so the choice is a choice of UV completion: a theory without, or with, exact scale invariance and a dilaton.
- **Higgs inflation:** predictions differ between the prescriptions only at large ξ, which is not C's value.
- **The dilaton of II:** it couples only through derivatives, so there is no fifth force.
- **Conclusion:** no low-energy discriminant was found. **C is itself the discriminant.** An FCC-ee M_t inside the C band, together with no other explanation of the weak scale, would favour prescription I. This is a reasoned conclusion, not a search with a stated space.

## 5. Can λ(M) = 0 be derived inside C? (item 4) — the two halves do not meet

Every known mechanism that makes λ vanish at a matching scale puts states at M that couple to H directly:
- the Higgs as a shift-symmetric or pseudo-Goldstone field, with tan β = 1 in high-scale SUSY ([Hebecker–Knochel–Weigand 1204.2551](https://arxiv.org/abs/1204.2551), [Ibáñez–Valenzuela 1301.5167](https://arxiv.org/abs/1301.5167));
- a mirror Z₂ ([1803.08119](https://arxiv.org/pdf/1803.08119));
- gauge-Higgs unification.

Their direct thresholds shift m_h² by roughly y²M²/(16π²), which is about (M̄/M)² ~ 10¹⁵ times the gravitational shift C relies on.

**Structural tension:**
- deriving λ(M) = 0 needs heavy states coupled to H;
- C needs a gravity-only heavy sector.

Within known mechanisms the two halves are incompatible without tuning the direct threshold, which gives up the finite naturalness that motivates C. Supersymmetry does not rescue it: the direct thresholds scale with the soft masses, not with STr M⁴.

**Status:** negative result for known mechanisms. Open: a mechanism where λ(M) = 0 is set by gravity-only physics, for example a boundary condition from the UV gravity completion.

## 6. The other track's high-scale SUSY (item 5)

For m_S = 10¹³–10¹⁴ GeV, the gravitational shift is about 6×10⁹–6×10¹³ m_h². That is only 10⁻¹⁰–10⁻⁸ of the ordinary one-loop SUSY threshold, which their Higgs mass is already tuned against. **No new constraint on their model.**

## Where this leaves the programme

- **Three live completions of the quartic zero:** A (axion), B′ (dark dimension), and C-DM (gravity-only dark sector plus the conformal Higgs), all within a factor of about 4 in evidence.
- **One test for C-DM:** FCC-ee M_t.
- **C-DM's weakest link (§5):** λ(M) = 0 cannot be derived within it by any known mechanism.
