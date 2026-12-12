# Pass 12916: the watcher's two flagged top-mass papers give no new measurement (ledger unchanged under the policy); Eöt-Wash confirms the < 38.6 μm range behind B′'s radion bound (m_r ≳ 5 meV); a weekly cloud watcher now runs; one consolidated cross-track request replaces four; a measurement-application tool is ready for incoming data

Claude track. Follows Pass 12915. **Not a theory of everything.**
- New scripts: `scripts/apply_measurement.py`.
- New note: `analysis/CROSS_TRACK_12916_CONSOLIDATED_REQUEST.md`.
- Tests: `tests/test_toe_pass12916.py`, 3 tests passing.
- Cloud task: "Weekly quartic-zero mu0 input watch" (`trig_01FwbRXcBJ8H3dnNc56DBHwZ`).

## (1) The two flagged top-mass papers
- **[2611.22421](https://arxiv.org/abs/2611.22421)** (Baer–Barger, *Top-Quark Physics after Evidence for Toponium*) is a review, with no recommended value. Its summary-read sections collect:
  - the toponium-corrected pole mass 172.81 ± 0.26 (Ball et al., our input);
  - the PDG pole average 172.1 ± 0.6;
  - CMS's pole 170.5 ± 0.8, which "would raise ... by about 1 GeV" with Coulomb and soft-gluon resummation;
  - a vacuum-stability bound m_t < 171.53 ± 0.42;
  - **MC-to-pole differences of 0.35–0.9 GeV**;
  - an FCC-ee threshold reach of 6.8 MeV (experimental) and ~35 MeV (theory).
- **[2611.40436](https://arxiv.org/abs/2611.40436)** (colour reconnection vs M_t) is explicitly "a proof of principle". Colour-reconnection models shift the m_lb-extracted mass by −0.73 to +0.28 GeV, and the paper does not address the pole-mass relation.
- **Verdict:**
  - **No new measurement, so under the ledger policy nothing changes.**
  - The 0.35–0.9 GeV MC-to-pole range is consistent with the 0.5 GeV scheme error already used (Pass 12707).
  - Its effect on A's axion band is the M_t spread already shown in Pass 12914: direct 172.56 vs toponium 172.80 moves m_a ×2.3.

## (2) The radion bound, verified
**The limit.** Eöt-Wash 2020 ([2002.11761](https://arxiv.org/abs/2002.11761), PRL 124, 101101) limits gravitational-strength Yukawa interactions to ranges < 38.6 μm (95% CL), read verbatim from the abstract.

**The consequence for B′:** its radion needs **m_r ≥ ħc/38.6 μm ≈ 5.1 meV**, with α = 1/3 slightly weaker. This confirms Pass 12915's 5–7 meV, quoted there from memory. The required stabiliser stays at **≥ 3.5 TeV**, and the conclusion is unchanged: B′ loses its explanation of Λ, and its ledger factor stays 1.

## (3) The weekly watcher, scheduled
A cloud task runs **every Monday at 13:00 UTC** (first run 2026-12-14), read-only:
1. `scripts/watch_mu0_inputs.py --since <8 days ago>`;
2. classify each paper as a new value or a review;
3. recompute μ₀ and A's axion band for any new top-mass or α_s value.

It mirrors the existing weekly τ-mass watch on the same repository and environment.

## (4) The cross-track request, consolidated
`CROSS_TRACK_12916_CONSOLIDATED_REQUEST.md` ranks the four open asks:
1. ρ for the 3+2 vacuum, which is all its unification needs;
2. one sentence on the DW no-go;
3. a fresh reading of the ledger for inconsistencies;
4. optional review of the write-up and Belle II note.

## (5) Ready for data: `scripts/apply_measurement.py`
**What it does.** It turns an incoming result into Bayes factors on A and B′, using the certificates, without editing the ledger. Under the policy, the result is then recorded in a pass and applied in `toe_ledger.py`.

| hypothetical result | factor on A | on B′ | A : B′ (from 1.10) |
|---|---|---|---|
| Belle II inclusive null, BR < 10⁻⁶ | 1 | 0.38 | **2.9** |
| ALPHA Phase I null, 40–80 μeV, g < 3×10⁻¹⁴ | 0.98 | 1 | 1.07 |
| fσ8 offset −2.5 ± 1.2% | 0.11 | 0.97 | **0.13** |

**What it shows:**
- A Belle II null at 10⁻⁶ would roughly triple the odds for A.
- A ~2σ growth deficit would swing them ~8× to B′.
- ALPHA's first phase barely touches A, because its window holds little of A's band.

## Status
- **Ledger unchanged:** A 0.026–0.041, B′ 0.013–0.048; A : B′ = 1.10 (sweep 2.2).
- **The decisive inputs:** Belle II's inclusive search, the haloscopes over 64–658 μeV, and DESI/Euclid fσ8. Each now has a ready computation path.
