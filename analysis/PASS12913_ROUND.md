# Pass 12913: A's axion mass is 64–658 μeV once the M_t and α_s errors are propagated (not a sharp 230 μeV), so planned haloscopes cover it 65% of the time; B′'s ALP dark-matter factor drops to 0.077 in its surviving mass windows; a sweep over every alternative prior gives A : B′ = 2.8 (68%: 1.3–7.5), A ahead in 88%; the quartic zero survives PDG 2025 α_s and FLAG 2024 (μ₀ = 2.5–8.4×10¹⁰ GeV); write-up of the tie

Claude track. Follows Pass 12912. **Not a theory of everything.**
- Script: `analysis/toe_pass12913_round.py` (≈30 s).
- Certificate: `data/toe_pass12913_round.json`.
- Updated: `analysis/toe_ledger.py`, `TOE_LEDGER.md` and `data/toe_ledger.json`.
- Tests: `tests/test_toe_pass12913.py`, 4 tests passing.
- Write-up: **`analysis/WRITEUP_QUARTIC_ZERO_A_VS_BPRIME.md`**.

## (1) The quartic-zero premise with 2025 inputs
**Inputs:**
- PDG 2025: α_s = 0.1180 ± 0.0009 ([slides](https://indico.cern.ch/event/1536930/contributions/6782347/attachments/3195078/5687473/alpha_s-2025_PDG_202512.pdf));
- FLAG 2024: 0.1183(7); combined, 0.1181(7).

| M_t \ α_s | 0.1180 | 0.1181 | 0.1183 |
|---|---|---|---|
| 172.80 (toponium-corrected) | **2.48×10¹⁰** (control: the ledger's μ₀) | 2.78×10¹⁰ | 3.53×10¹⁰ |
| 172.56 (direct, PDG) | 5.61×10¹⁰ | 6.40×10¹⁰ | 8.40×10¹⁰ |

- **Sensitivity:** d log₁₀ μ₀/dα_s = 513 (Pass 12707: 565).
- **The zero exists for every 2025 input.** Only its scale moves, by up to ×3.4.

## (2) Consequence for A: the axion mass is a band, not a line
**Why it is a band.** A's axion has f_a ≈ μ₀, so m_a ∝ 1/μ₀. Propagating M_t = 172.80 ± 0.26 and α_s = 0.1181 ± 0.0007 gives σ(log₁₀ μ₀) = 0.51, so **m_a = 205 μeV (median), 64–658 μeV (68%)**.

| planned search | share of A's m_a |
|---|---|
| ALPHA (20–200 μeV, sensitivity approaching KSVZ) | 47% |
| CADEx (330–460 μeV, ~KSVZ: g ≲ 1.5×10⁻¹³ at 370 μeV, [2206.02980](https://arxiv.org/pdf/2206.02980)) | 10% |
| BREAD (≳ 1 meV) | 9% |
| uncovered gap 200–330 μeV | 17% |
| **any planned search** | **65%** |

**Correction to Pass 12912.** Its "haloscope gap" applied to the central 230 μeV only. A's near-term haloscope test is real.
- **Sensitivity caveat:** A's coupling of 0.4–1.7 g_KSVZ means a search must reach 0.4 g_KSVZ to cover all of A (0.18 g_KSVZ for the post-inflation 19% DM fraction).
- **The required gain inside the 200–330 μeV gap:** g ≈ 3.6×10⁻¹⁴ GeV⁻¹ at 230 μeV. That is ×4.2 below CADEx's projection (×300 in integration time), or ×9.5 (×8,300) post-inflation.
- **Ledger effect:** P(signal | A) by ~2035 is now set at ~0.3.

## (3) B′'s ALP against current limits
**Surviving mass windows** (Pass 12744): Lyman-α, ultra-faint dwarf heating and stellar black-hole superradiance leave 3×10⁻¹⁹–6×10⁻¹³ eV and 2×10⁻¹¹–0.02 eV, which is 82% of the log-mass prior.

**DM factor:** with the excluded masses given zero weight it is **0.077**, against 0.109 over the full range. B′'s second-DM factor in the ledger is now 0.077–0.155.

## (4) Prior sweep in the ledger
`toe_ledger.py` now varies every alternative prior choice together:
- **A:** overclosure 0.53 / 0.57 / 0.77; ordering 0.843 / 0.916; trials 1/4, 1/8 or 1/16.
- **B′:** coupling range 0.12 / 0.23 / 0.34; baryogenesis 1.01 / 1.35 / 2.00; second DM 0.077 / 0.109 / 0.155; m_ψ share 0.41 / 0.60.

| | A : B′ |
|---|---|
| default priors | 1.46 (A 0.026–0.040, B′ 0.010–0.036) |
| sweep (972 combinations) | **median 2.84, 68% 1.28–7.49, 95% 0.62–15.4** |

- **A is ahead in 88% of the prior choices.**
- **Caveat:** this leaning is partly structural. The default B′ range factor (0.34) comes from the widest plausible window, so both of its alternatives are lower.
- **With today's data A is mildly preferred**, but the preference stays within a factor of a few.

## (5) Write-up
`WRITEUP_QUARTIC_ZERO_A_VS_BPRIME.md` is a two-page summary for readers outside the repository. It covers:
- the premise;
- the two survivors and what each predicts;
- the evidence and the four bookkeeping corrections that moved it;
- the tie-breaking measurements, with odds and information content.

## Status (W = 15 GeV, `TOE_LEDGER.md`)
- **Evidence:** A 0.026–0.040, B′ 0.010–0.036, hybrid 0.002–0.004 (closed). Under the prior sweep A : B′ ≈ 3 (1.3–7.5).
- **Next decisive results:**
  - the 2030s haloscopes over A's 64–658 μeV;
  - Belle II's channel-summed inclusive search for B′.

## Prior art
- **μ₀ machinery:** Passes 12685, 12703 and 12707.
- **A's axion:** Passes 12725 and 12744.
- **ALP windows:** Pass 12744.
- **Haloscope plans:** ALPHA 2608.10292, the review 2203.14923, CADEx 2206.02980.
- **Inputs:** PDG 2025 and FLAG 2024 (arXiv:2411.04268).
