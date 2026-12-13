# Pass 12949 — Hardening the finite-unification top closure: M_t = 172.68 (172.53–172.85) with real thresholds, g₂ = g₃ at 1.9×10¹⁶ GeV, only the finite-SU(5) relation works; but b–τ unification fails (y_b/y_τ = 0.71)

Claude track. Script `analysis/toe_pass12949_round.py`. Data `data/toe_pass12949_round.json`. Test `tests/test_toe_pass12949.py`.

**The closure (Pass 12948):**
- g_t² = (8/5)g² at M_X ([hep-ph/9210218](https://ar5iv.arxiv.org/html/hep-ph/9210218));
- tan β = 1 SUSY at M_SS = μ₀(M_t), which gives λ(M_SS) = 0;
- SM two-loop running below M_SS (NNLO-calibrated), MSSM two-loop above.

## 1. SUSY-scale threshold

**The correction is small.** At M_SS, g₃² = 0.407. The leading QCD gluino–stop matching for degenerate masses (Bagnaschi–Giudice–Strumia–Villadoro, [1407.4081](https://arxiv.org/abs/1407.4081)) is ~g₃²/(12π²) = 0.34%, and so is the MS-bar → DR-bar conversion. The total is at most 0.69%, not the ±2% assumed in Pass 12948.

**Prediction: M_t = 172.68 GeV, range 172.53–172.85, against the measured 172.71 ± 0.23.**

## 2. Gauge unification

**Running:** two-loop gauge running from M_SS, with no extra states.
- **g₂ = g₃ at M₂₃ = 1.9×10¹⁶ GeV**, the conventional GUT scale. There α⁻¹ = (32.1, 37.1, 37.1).
- α₁ misses by −5.0, so it needs GUT-scale or heavy-state thresholds.
- α(M₂₃) = 0.027, against FUT's own α_X = 0.0425. That is self-consistent: a finite theory keeps whatever α it starts with.

**The closure with g = g₂ = g₃ at M₂₃ gives M_t = 172.68**, unchanged.

## 3. Look-elsewhere over published gauge–Yukawa relations

| relation | c = y_t/g | predicted M_t |
|---|---|---|
| **finite SU(5), 8/5** ([hep-ph/9210218](https://ar5iv.arxiv.org/html/hep-ph/9210218)) | 1.265 | **172.68** |
| minimal-SU(5) reduction of couplings, 89/65 ([hep-ph/9903482](https://arxiv.org/pdf/hep-ph/9903482)) | 1.170 | 171.63 (−3.5σ) |
| minimal-SU(5) reduction of couplings, 2533/2605 | 0.986 | none (below the stability boundary) |
| parallel Spin(8), 7/8 | 0.935 | none |

**Reading:**
- **Only the finite-SU(5) relation works.** Five of 104 simple rationals p/q (q ≤ 10) fall in the c² window 1.54–1.68 (P ≈ 0.05).
- The verdict stays at coincidence level, but among published finiteness and reduction relations it is unique.

## 4. Bottom–τ unification: fails

**The calculation:** run y_b(M_t) = 0.0156 and y_τ(M_t) = 0.0100 with the SM one-loop to M_SS, then the MSSM one-loop to 2×10¹⁶ GeV. At tan β = 1 both are rescaled by 1/cos β, so their ratio is unaffected.

**Result: y_b/y_τ = 0.71 at M_X, where FUT requires 1.**
- b and τ couple to the same H_d through one SU(5) coupling, so Higgs mixing cannot fix the ratio.
- At tan β = 1 the large-tan β sbottom threshold corrections are absent.
- **This 29% failure is the closure's main obstacle.**

**The bottom mass itself:** it needs a light-H_d overlap of ~1.4% with the coupled doublet.

## 5. Higgs-mass consistency

The closure is one relation among (M_t, M_h, α_s). Read as M_h(M_t), with slope ~1.43 at fixed λ-zero scale from the Buttazzo Eq. (67) slopes, it gives **M_h = 125.24 GeV** at the measured M_t. That is consistent, and partly by construction.

## Net

**The top half is sharp:** M_t = 172.68 ± 0.16 from SUSY-scale thresholds, plus an unknown GUT-threshold error (each 1% in c gives 0.15 GeV).

**The bottom half fails:** y_b/y_τ = 0.71.

**Status: a coincidence-level top prediction from a closure whose bottom sector does not close.** Not evidence, and not yet a model.

**Parallel track:** commit 7e9b12c28 read Pass 12948 and agrees it is "conditional and coincidence-level". Its own §6 finds no doublet–triplet splitting in its Wilson-line model, so a GUT reading of that model faces proton-decay and unification problems independent of this closure.
