# Pass 12910: charging baryogenesis by the dark-matter recipe leaves A and B′ nearly tied (A : B′ = 0.67–0.86; the 3:1 of Pass 12909 came from a success-fraction convention that overcharged A); Belle II's coverage of B′ hinges on the inclusive reach (99% at 10⁻⁷, 32–58% at the exclusive 3×10⁻⁶); A's low-scale-inflation tuning stays 4.8–7.7σ against the 2025 combined n_s (1.8–3.4σ against SPT+Planck alone); current exclusive limits cut B′'s BR range but no m_ψ window; the hybrid is closed as a live option

Claude track. Follows Pass 12909. **Not a theory of everything.**
- Script: `analysis/toe_pass12910_round.py` (≈5 s).
- Certificate: `data/toe_pass12910_round.json`.
- Tests: `tests/test_toe_pass12910.py`, 3 tests passing.

## (1) Baryogenesis by the same recipe as dark matter
**Recipe.** The dark-matter factor (Pass 12733) is the prior density of the observable at its measured value, relative to a flat reference. Applied to the baryon asymmetry, it becomes the prior density of log₁₀ η at η_obs, against a log-flat reference over 10 decades (0.1 per decade).

| | success (η ≥ η_obs) | density at η_obs (per decade) | factor vs reference |
|---|---|---|---|
| A (MFV leptogenesis, NO, Λ = f_a; Pass 12901 sampler, 20,000 draws) | 0.089 (Pass 12902: 0.090) | **0.108** | **1.08** |
| B′ (Dark_CP mesogenesis; BR ≤ 10⁻⁴) | 0.231 | 0.172 | 1.72 |
| B′ (BR ≤ 10⁻⁵, current exclusive limits) | 0.112 | 0.134 | 1.34 |

**Why the success fraction misleads.** A's log₁₀(η/η_obs) has median −1.5 and a 90% range of −2.9 to +0.4. It is broad, and it sits right around the observed value, so A is not tuned at all. The success fraction counts only the overproducing tail. Pass 12909's "parity" column (B′ ahead ~3:1) therefore overcharged A.

**Ledger with baryogenesis charged by density** (W = 15 GeV):

| BR prior | A | B′ | A : B′ |
|---|---|---|---|
| ≤ 10⁻⁴ | 0.026–0.040 | 0.040–0.058 | **0.67** |
| ≤ 10⁻⁵ | 0.026–0.040 | 0.031–0.045 | **0.86** |

**This is the convention adopted from here.** It treats baryogenesis exactly like dark matter. **A and B′ stay close to even, with B′ slightly ahead.**

## (2) Belle II's coverage of B′, recomputed
**Method.** For the B′ points that produce the observed asymmetry, the required BR = 1.3×10⁻⁸/(|A_CP|·(T_R/60 MeV)·r).

| reach | coverage (BR ≤ 10⁻⁴) | (BR ≤ 10⁻⁵) |
|---|---|---|
| inclusive 10⁻⁷ (the Pass 12709/12723 estimate) | **99%** | 99% |
| exclusive 3×10⁻⁶ at 50 ab⁻¹ ([2101.02706](https://arxiv.org/pdf/2101.02706) scaling) | **58%** | 32% |

- **The B′ test is the inclusive search.** If Belle II reaches ~10⁻⁷ inclusively, a null result essentially excludes Dark_CP B′.
- **The earlier figures were reach assumptions.** The status page's 26–61% (10 ab⁻¹) and 62–89% (50 ab⁻¹) lie between these cases.
- **The reach itself is unresolved.** Full-reconstruction tagging efficiency is below 1% ([2507.00359](https://arxiv.org/html/2507.00359v2)), and no official Belle II projection for this mode was found.

## (3) A's inflation tuning against 2025 n_s
**Inputs:**
- **A's low-scale plateau inflation** (Pass 12728; H_I < 1.4×10⁵ GeV, N* = 42–48) gives n_s = 0.952–0.958.
- **The 2025 combinations** come from [2512.05108](https://arxiv.org/html/2512.05108v2) and its sources.

| data | n_s | plateau, T_RH 10⁴ GeV / 10⁷ / instant |
|---|---|---|
| Planck + ACT DR6 + lensing + DESI | 0.9743 ± 0.0034 | −6.6 / −5.7 / −4.8σ |
| CMB-SPA (SPT-3G + Planck + ACT) + DESI | 0.9728 ± 0.0027 | −7.7 / −6.6 / −5.5σ |
| CMB-SPA alone | 0.9684 ± 0.0030 | −5.5 / −4.5 / −3.5σ |
| SPT + Planck | 0.9647 ± 0.0037 | −3.4 / −2.6 / −1.8σ |

- **The tension persists in every combined dataset.** It relaxes only against SPT + Planck alone.
- **The ledger is unaffected.** A's ledger already uses the PQ-escape route (Pass 12729), a near-Planck PQ field during inflation, which needs no low-scale inflation. So this is a check on A's alternative, not a change to its evidence.
- **The low-scale route needs a tuned hilltop:** |η| = (1 − n_s)/2 ≈ 0.014 (combined data) or 0.018 (SPT + Planck).

## (4) Exclusive mesogenesis limits
**Current limits:**
- BaBar B⁺ → ψ_D p: 10⁻⁷ to 10⁻⁵, depending on mass ([2306.08490](https://arxiv.org/pdf/2306.08490));
- Belle B⁰ → Λ + invisible: 2.1–3.8×10⁻⁵ ([2110.14086](https://arxiv.org/pdf/2110.14086));
- BaBar B⁺ → Λ_c ψ_D: 1.6×10⁻⁴ (PRD 111 L031101, 2025);
- BaBar's B_d → Λψ limit of 5.2×10⁻⁵ is read by one theory paper as excluding m_ψ ≈ 2.87–3.65 GeV ([2605.13701](https://arxiv.org/pdf/2605.13701); its interpretation, not an experimental statement).

**Effect on B′:**
- **BR range:** the BR prior shrinks to ≤ 10⁻⁵ in most channels, as in the second row of each table above. That lowers B′'s baryogenesis factor from 1.72 to 1.34.
- **m_ψ window:** the 2.87–3.65 GeV range lies above Belle's 2026 cut at 2.5 GeV, which Pass 12908 already charged. **No new m_ψ cut.**

## (5) The hybrid is closed as a live option
- **Its evidence:** 0.002–0.004 (Pass 12909), against 0.03–0.06 for A and B′ under the adopted convention.
- **Every rescue route has failed:** κ symmetry (12907), the bulk 54 (12909), gravitino dark matter (12907) and 4D doublet–triplet splitting (12904–12906).
- **What remains:** it stays in the ledger as a reference point. FCC-hh's y′ slope would revive it only if A and B′ were both excluded.
- **Records:** `HYBRID_STATUS_12906.md` has a closure line.

## Status (W = 15 GeV, baryogenesis charged by density)
- **Evidence:** B′ 0.031–0.058 ≳ A 0.026–0.040 ≫ hybrid 0.002–0.004.
- **Next decisive results:**
  - Belle II's inclusive search (it covers 99% of B′ if it reaches 10⁻⁷);
  - high-mass haloscopes at 230 μeV for A;
  - a ~2 TeV top partner, which ends A.

## Prior art
- **Leptogenesis sampler:** Passes 12705 and 12901.
- **Mesogenesis formula and constraints:** Pass 12709 (2211.10553, Dark_CP 2509.18246) and Pass 12733 (Belle 2601.07104).
- **Low-scale inflation n_s:** Pass 12728.
- **2025 n_s combinations:** 2512.05108.
- **Belle II reach scaling:** 2101.02706.
