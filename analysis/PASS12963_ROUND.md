# Pass 12963 — Hypercharge flux on the flag manifold keeps three families of every SM field exactly when the flux is orthogonal to a root (three CP² pull-back lines); Stückelberg masslessness is the open step; ledger history and decision schedule written

Claude track. Script: `analysis/toe_pass12963_flag_flux.py` → `data/toe_pass12963_flag_flux.json`. Schedule: `analysis/LEDGER_DECISION_SCHEDULE.md`. Test: `tests/test_toe_pass12963.py`. No new parallel commits.

## 1. Item 1: flux breaking of E₆ on SU(3)/T² (follow-up to Pass 12962's Wilson-line obstruction)

**Index formula:** the twisted Dirac index of a line bundle of weight λ on G/T is ind(λ) = ∏_{β>0}(λ, β)/(ρ, β), using K^{1/2} = O(−ρ). It is topological, so the nearly-Kähler almost-complex structure does not matter.
- It reproduces the parallel result: the cyclic roots α₁, α₂, −θ each have index −1, total −3 (three 27s).

**Adding a flux μ** coupled to a charge y (hypercharge-type), the index of every component with charge y is

f(y) = Σᵢ ind(αᵢ + yμ) = −3 + y³ [−3m₁³ + (9/2)m₁²m₂ + (9/2)m₁m₂² − 3m₂³].

- **The linear and quadratic terms vanish identically.**
- Three families of every SM component (five distinct hypercharges) therefore hold **iff the cubic vanishes**, i.e. μ ∝ (1, −1), (1, 2) or (2, 1) in the root basis: **flux orthogonal to one root**. These are line bundles pulled back along the three projections SU(3)/T² → CP².
- **Contrast:** on Calabi–Yau manifolds, [Anderson–Constantin–Lee–Lukas, arXiv:1411.0034](https://arxiv.org/abs/1411.0034) prove a no-go for all but one hypercharge embedding because of "the large number of index conditions". Here the index conditions collapse to one cubic with three solution lines. (Their theorem is for CY; the flag manifold is nearly Kähler with torsion.)
- **Open:** whether U(1)_Y stays massless. In smooth heterotic compactifications the Green–Schwarz/Stückelberg coupling generically gives a flux-carrying U(1) a mass (literature cited in 1411.0034 and [arXiv:1209.4421](https://arxiv.org/pdf/1209.4421)). Checking that the admissible flux lines decouple from the axions needs the torsionful Bianchi identity on the flag manifold, which is not done here.
- **Scope:** the computation assumes the flux enters as a uniform y-proportional twist on the standard-embedding bundle. A genuine E₈ → SM embedding of hypercharge would need the full branching.

## 2. Item 2: parallel 4D-Higgs E₆ route at our SUSY scale

The parallel tuned vacuum (b70f7d2fe) has the coloured-triplet mass at 2.85 M in units of its mass parameter. With M ~ M_GUT, the Pass 12957 bound (M_HC ≳ 2.3·10¹⁰ GeV for dimension-5 decay at M_S = μ₀) is satisfied by ~6 orders. **Proton decay is not a constraint on that route in our closure.** The doublet tuning (λ = 1.6286) remains.

## 3. Item 3: ledger history and decision schedule

See `LEDGER_DECISION_SCHEDULE.md`: history 1.27 → 1.21 → 1.41; saturated inputs (ordering, α_s); dated tests with P(signal | model) and the null-path odds; and a mechanical update recipe.

## 4. Item 4: C-DM's ARS branch at SHiP

SHiP starts around 2034 ([arXiv:2504.06692](https://arxiv.org/abs/2504.06692); reach [arXiv:1811.00930](https://arxiv.org/pdf/1811.00930), [PRD 113, 075024 (2026)](https://journals.aps.org/prd/pdf/10.1103/fyd4-gk83)). The naive seesaw line at M ≈ 1 GeV is |U|² ≈ 6·10⁻¹¹, below SHiP's reach. **The test applies only for enhanced mixing; no source found quantifying the testable fraction.** Listed in the schedule as qualitative.

## Status

A : B′ = 1.41, unchanged.
