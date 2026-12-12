# Open question: why does the Higgs quartic vanish near 10¹⁰ GeV? (Claude track, Passes 12917–12919)

**The fact.** With the measured top mass and α_s, the Standard Model Higgs quartic λ runs through zero at μ₀:

| inputs | μ₀ |
|---|---|
| M_t 172.80 (toponium-corrected), α_s 0.1180 | 2.5×10¹⁰ GeV |
| M_t 172.80, α_s 0.1183 (FLAG) | 3.5×10¹⁰ GeV |
| M_t 172.56 (direct), α_s 0.1180 | 5.6×10¹⁰ GeV |
| M_t 172.56, α_s 0.1183 | 8.4×10¹⁰ GeV |

Every quartic-zero completion in this repository (A, B′ and the closed hybrid) places new physics at or tied to μ₀ by construction. **None of them explains why the zero sits there.**

## What has been ruled out
| candidate | result | pass |
|---|---|---|
| Multiple-point principle (λ = β_λ = 0 at a scale) | at μ₀ tangency holds along the whole floor curve, so no scale is selected; at M_Pl, β_λ ≠ 0 | 12751 |
| Asymptotic-safety gravity, universal Yukawa anomalous dimension | forces y′(M_Pl) = y_t(M_Pl) and an unstable vacuum | 12752 |
| Asymptotic-safety gravity, f_λ > 0 (predicted λ) | β_SM(λ=0) at M_Pl is 10⁻⁵–10⁻⁸ and changes sign, so λ(M_Pl) ≈ 0 and M_t ≈ 171 GeV, with no zero below M_Pl; the measured M_t gives λ(M_Pl) = −0.011 | 12534–12537, 12918 |
| μ₀ = √(v·M_Pl) | fits at 0.0σ in both Planck-mass conventions, each with a different top-mass interpretation; it cannot select, and the trials factor is ~25% | 12684, 12696–12698, 12723, 12917 |

## What remains
**A UV boundary at an intermediate scale.** Suppose something sets λ(M*) = 0 at M* = μ₀:
- high-scale SUSY on a D-flat direction (tan β → 1);
- gauge–Higgs unification;
- a Higgs modulus at a string threshold.

If M* is also where supersymmetry is broken (F ~ M*²), the gravitino weighs m₃/₂ = μ₀²/(√3 M̄_Pl) = **0.15–1.7 TeV** over the inputs above (Pass 12919).
- **It relocates the question.** μ₀ is now tied to m₃/₂.
- **It becomes a prediction only if m₃/₂ is fixed independently.** With m₃/₂ ≈ v/√3 it reproduces the √(v·M_Pl) coincidence, which is not evidence.

**Anthropic or landscape selection.** Near-criticality of the SM vacuum (the stability boundary is at 2.7–4.5σ) may itself be selected. That would explain λ ≈ 0 somewhere between the TeV and Planck scales, but not 10¹⁰ GeV in particular.

## What would decide it
1. **FCC-ee's top-mass threshold scan** (about 35 MeV theory, 7 MeV experimental). It fixes μ₀ to ~10%.
   - If M_t ≤ 171.0, there is no zero and the question disappears.
   - Otherwise it pins μ₀, and with it the scale any mechanism must produce.
2. **A discovery that fixes a candidate M*:** A's axion (f_a ≈ μ₀), B′'s dark-dimension size, or a gravitino or modulus at m₃/₂ ~ μ₀²/M_Pl.

`scripts/apply_measurement.py --mt MT ERR` implements the FCC-ee step.

**Status:** open. No mechanism in the corpus explains the scale. The question is well-posed and decided by FCC-ee.
