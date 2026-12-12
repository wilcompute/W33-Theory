# Pass 12921: the parallel core paper states both reviewed results as predictions; a TeV vectorlike top partner with y′ ≈ 0.36–0.43 makes its high SUSY scale consistent with the measured quartic, at the cost of a non-universal shift (−5.6, −9.3, −9.3) in α⁻¹ at its link scale

Claude track. Follows Pass 12920. **Not a theory of everything.**
- Script: `analysis/toe_pass12921_joint.py`.
- Certificate: `data/toe_pass12921_joint.json`.
- Tests: `tests/test_toe_pass12921.py`, 2 tests passing.
- Note: `CROSS_TRACK_12921_FOLLOWUP_TOE_CORE.md`.

## (1) Inputs
- **Watchers:** the first reports are 2026-12-14.
- **Replies:** no new parallel commit since the Pass 12920 review, and no reply.

## (2) Outward pieces
The two pages and the Belle II draft still await the user.

## (3) The parallel core paper's status table
`papers/toe_core/toe_core.tex` states "superpartners above ~10¹³ GeV (two loops)" as *derived* (lines 38, 89 and 296), and "τ ≃ 1.2×10³⁵ yr" (line 294). **Both are the results reviewed in Pass 12920**, so the review bears on the paper directly.

## (4) Joint calculation: high SUSY scale plus a TeV top partner
**What y′ does.** Using our Pass 12907 machinery, the y′ that gives λ(m_S) = 0 is:

| | m_S = 10¹¹ | 10¹² | 10¹³ | 10¹⁴ GeV |
|---|---|---|---|---|
| M_VL = 2 TeV | 0.427 | 0.412 | 0.407 | 0.409 |
| M_VL = 5 TeV | 0.393 | 0.371 | 0.361 | 0.363 |

- **The same floor as ours.** This is the same y′ ≈ 0.36–0.44 band as our completions' universal floor (≈ 0.40). A TeV top partner reconciles the parallel track's SUSY scale with the measured quartic.
- **The cost.** A Dirac Q + U from 2 TeV shifts α⁻¹ at 10¹⁶ GeV by (−5.6, −9.3, −9.3), which is non-universal. The parallel link-matching fit would have to absorb it, or use a complete vectorlike multiplet instead.

**This is the first concrete bridge between the two tracks:** their SUSY scale and our top partner are mutually consistent only together.

## (5) Status
- **Ledger unchanged:** A 0.026–0.041, B′ 0.013–0.048.
- **The follow-up note** offers to run the combined link-matching fit.
