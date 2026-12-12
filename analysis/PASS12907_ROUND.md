# Pass 12907: κ = 0 must hold to |κ| ≲ 0.01 (a Planck-suppressed tr S⁴ gives ~0.07c), and no symmetry can enforce it; FCC-hh's realistic ±0.017 on y′ gives Bayes factors of only 6–9 between the hybrid and B′ (the earlier "45" assumed ±0.005), too little to overturn the priors; gravitino dark matter is closed for the hybrid, but an axion lifts its evidence 3× to 0.011; the Dimopoulos–Wilczek no-go written up as a standalone note

Claude track. Follows Pass 12906. **Not a theory of everything.**
- Scripts:
  - `analysis/toe_pass12907_kappa.py` (≈5 min);
  - `analysis/toe_pass12907_fcc.py` (≈10 s);
  - `analysis/toe_pass12907_dm.py` (≈5 s).
- Certificates: `data/toe_pass12907_{kappa,fcc,dm}.json`.
- Tests: `tests/test_toe_pass12907.py`, 4 tests passing, plus 12906's 6.
- Notes: **`analysis/NOTE_DW_PSEUDO_GOLDSTONE_NO_GO.md`** (standalone theorem note); the update to `CROSS_TRACK_12905_650_COUPLINGS_REQUEST.md`.

## (1) Can κ = 0 be exact, and how exact must it be?
**No symmetry can enforce it.**
- **The argument:** with one copy each of Σ and S, any symmetry acts through characters. Σ², S² and Σ²S invariant force χ_S = 1, so S³ is invariant.
- **Checked by enumeration:** no Z_N (N ≤ 60) forbids S³ while allowing the other three. No Z_N^R (N ≤ 60) allows the three at all.
- **So κ = 0 is technically natural only** (protected by SUSY non-renormalisation, Pass 12906).
- **Planck-scale breaking:** tr S⁴/M_Pl is likewise unforbiddable. Around the vacuum it induces **κ_eff ≈ 4s/M_Pl ≈ 0.07c**.

**Tolerance.** Fixed |κ|, 200 vacua each, with the Pass 12904 thresholds (one loop + two-loop gauge + two-loop Yukawa):

| \|κ\| | median δ | \|δ\| < 0.5 (4D) | with orbifold, ΛR = 12 | F (4D / orbifold) |
|---|---|---|---|---|
| 0 | +0.34 | 62% | **82%** | 0.44 / **0.67** |
| 0.01 | +0.45 | 52% | 66% | 0.36 / 0.51 |
| 0.03 | +0.57 | 30% | 42% | 0.24 / 0.31 |
| 0.07 (Planck, c = 1) | +0.20 | 21% | 22% | 0.17 / 0.15 |
| 0.15 | −0.38 | 16% | 14% | 0.13 / 0.11 |
| 0.3 | +0.09 | 24% | 25% | 0.19 / 0.20 |
| 0.46 (IR value) | −0.33 | 44% | 23% | 0.29 / 0.21 |

**The κ = 0 advantage survives only for |κ| ≲ 0.01.** That needs the tr S⁴/M_Pl coefficient c ≲ 0.15, or a 54 shielded from Planck operators, for instance by brane localisation as in the orbifold. With c = 1, the hybrid's unification factor falls back to F ≈ 0.15.

## (2) FCC-hh discrimination, recomputed
**Method.** Pass 12716's machinery (two-loop SM + vectorlike top partner, Pass 12703), with:
- M_t = 172.80 instead of 172.57;
- the status page's FCC-hh precision σ(y′) = 0.017, as well as an optimistic 0.005;
- 0.0036 theory error;
- current prior odds (hybrid 0.0027–0.0041, B′ 0.055).

**Control:** at M_t = 172.57 the hybrid y′ at 3 TeV comes out 0.4534.

| M_VL | hybrid y′ | B′ y′ | truth | BF hybrid/B′ at σ = 0.017 | at σ = 0.005 |
|---|---|---|---|---|---|
| 2.2 TeV | 0.443–0.460 | 0.477–0.495 | hybrid | **6.1** | 3×10⁴ |
| | | | B′ | **1/6.0** | 3×10⁻⁵ |
| 3 TeV | 0.431–0.449 | 0.469–0.489 | hybrid | **9.5** | 5×10⁵ |
| | | | B′ | **1/9.4** | 2×10⁻⁶ |

- **The earlier "Bayes factor ≈ 45 either way" assumed σ ≤ 0.005.** At FCC-hh's estimated ±0.017 the curves overlap within about 2σ, giving factors of only 6–9.
- **What that means:** even if the hybrid is true, the posterior odds hybrid : B′ stay **0.3–0.7** with today's priors, so FCC-hh would not establish it. Only a y′ precision near ±0.005 decides.
- **Consequence for the decision table:** the hybrid-vs-B′ row is corrected. The decisive measurement needs about 3× better y′ precision than the current FCC-hh estimate.

## (3) The hybrid's dark matter
**Ledger convention (Pass 12733).** The DM factor is the prior density of Ω at 0.12, relative to the SM's flat 1/0.3. Bino freeze-in gives **0.0075**: Ω ∝ e^{−x} with x ≈ 24.

**Gravitino (goldstino) by scattering, the high-scale-SUSY candidate.**
- **Formula:** Benakli–Chen–Dudas–Mambrini ([arXiv:1701.06574](https://arxiv.org/abs/1701.06574), eq. 16), written for exactly this quartic-zero SUSY: Ωh² = 0.11 (100 GeV/m₃/₂)³ (T_RH/5.4×10⁷ GeV)⁷.
- **The constraint:** the hybrid requires m₃/₂ ≥ 2.3×10⁶ GeV (Pass 12741). That needs T_RH ≥ 4×10⁹ GeV, within a factor of about 2 of the superpartners (M_SS = 8.4×10⁹).
- **The problem:** their Boltzmann tail then overproduces by 10⁵–10⁸.
- **Result:** **0 of 400 gravitino masses** in [2.3×10⁶ GeV, M_SS) work. The window is closed.
- **Related analysis:** [arXiv:1704.03008](https://arxiv.org/abs/1704.03008) makes the EeV-gravitino case under different conditions, with superpartners above the inflaton mass.

**Axion dark matter, with the bino made negligible.**
- **Setup:** the bino abundance is made negligible by requiring T_RH < M_SS/26, a bound rather than a tuning, which has probability 0.58 under a 6-decade T_RH prior. Then Ω_a = 0.12 (f_a/9×10¹¹)^1.165⟨θ²⟩ with f_a log-flat over 6 decades.
- **DM factor:** **0.155** in both the post-inflation and pre-inflation cases, which is **21×** the bino's.
- **Charges:** a PQ sector costs ×1/4 (Pass 12740), and the T_RH bound costs ×0.58.

| hybrid (κ = 0 + orbifold, F = 0.67) | DM factor | evidence (W = 15 GeV) |
|---|---|---|
| bino freeze-in | 0.0075 | 0.0038 |
| **axion** | 0.023 (after the PQ and T_RH charges) | **0.011** |

**Caveats:**
- The axion overlaps completion A's dark matter.
- Isocurvature bounds H_I in the pre-inflation case.
- T_RH < 3×10⁸ GeV rules out thermal leptogenesis. The same was already true for bino freeze-in at x ≈ 24, so baryogenesis must be non-thermal either way.

**The hybrid with an axion sits at 0.011, within 2–3.5× of A (0.025–0.039).** This assumes |κ| ≲ 0.01. With a Planck-size κ it falls to about 0.0025.

## (4) Standalone note
`analysis/NOTE_DW_PSEUDO_GOLDSTONE_NO_GO.md` states the theorem for any pseudo-Goldstone GUT with discrete Goldstone protection. It gives the identity 2q₁₀ ≡ x, the harmful-dimension bound ≤ d_μ + 3 ≤ 9, the exhaustive checks with their control, the escapes and the file map.

## (5) Cross-track
The 3+2 request is reduced to one number: the kinetic normalisation that fixes ρ = |x|²/|A|². With minimal couplings the 650 contributes only about ±0.3 (Pass 12906).

## Status (W = 15 GeV)
**Evidence:**
- B′ 0.055;
- A 0.025–0.039;
- hybrid **0.0009–0.011**: 0.011 with an axion and |κ| ≲ 0.01; about 0.0025 with an axion and a Planck-size κ; 0.0038 with bino dark matter (0.0009 with bino and a Planck-size κ).

**FCC-hh** is not decisive between the hybrid and B′ unless y′ is measured to about ±0.005.

## Prior art
- **Gravitino dark matter in quartic-zero high-scale SUSY:** [1701.06574](https://arxiv.org/abs/1701.06574) and [1704.03008](https://arxiv.org/abs/1704.03008).
- **Axion relic formula:** the standard misalignment result.
- **FCC machinery:** Passes 12703 and 12716.
- **DW no-go:** Passes 12719 and 12904–12906.
- **DM evidence recipe:** Passes 12733 and 12740–12741.
