# Pass 12908: B′ loses its lead once Belle's 2026 m_ψ exclusion is charged (0.023–0.034, level with A); FCC-hh decides hybrid vs B′ at 10:1 only with ≤ 5% single-production systematics; a bulk 54 hypermultiplet makes κ ≈ 0.003–0.006c natural and predicts λ ≈ 0.15–0.18, where unification is best (84%); A and the hybrid-with-axion split on the TeV vectorlike quark, not on the axion; the DW no-go extends to Z₂² × Z_N, Z₂⁴ and Z₃³

> **Retraction (Pass 12909) of section (4).** A bulk 54 cannot carry κ ≈ 0. Any orbifold that splits doublets from triplets breaks SO(10), so the 54's (6,2,2) block is odd and has KK modes at (2n+1)/R only. The Q-type pseudo-Goldstones couple linearly to that tower (|P₆₂₂(Σ₀δQ + δQΣ₀)| = 0.71a). Tree-level exchange therefore gives them masses of about 5×10¹⁵ GeV and destroys the Goldstone protection. The 54 must sit on the SO(10) brane, where κ_eff ≈ 1.6c. See `PASS12909_ROUND.md`.


Claude track. Follows Pass 12907. **Not a theory of everything.**
- Scripts: `analysis/toe_pass12908_ledger.py` (≈10 s) and `analysis/toe_pass12908_zk.py` (≈20 s).
- Certificates: `data/toe_pass12908_ledger.json` and `data/toe_pass12908_zk.json`.
- Tests: `tests/test_toe_pass12908.py`, 4 tests passing, plus 12907's 4.
- Notes:
  - `CROSS_TRACK_12908_DW_REVIEW_REQUEST.md`;
  - the addendum in `NOTE_DW_PSEUDO_GOLDSTONE_NO_GO.md`.

## (1) What FCC-hh must achieve (extends Pass 12752)
**Starting point.** Pass 12752 showed that y′ comes from single production, σ ∝ y′², so δy′ = (y′/2)·δσ/σ. It is set by the total systematic (theory σ, PDFs, branching ratios).

**Method.** The Pass 12907 machinery (M_t = 172.80, 0.0036 theory) gives the Bayes factor hybrid/B′:

| systematic | σ(y′) | hybrid true: 2.2 / 3 TeV | B′ true: 2.2 / 3 TeV |
|---|---|---|---|
| 1% | 0.004 | 5×10⁸ / 2×10¹¹ | 4×10⁻⁹ / 10⁻¹¹ |
| 2% | 0.006 | 1×10⁵ / 4×10⁶ | 2×10⁻⁵ / 9×10⁻⁷ |
| 3% | 0.008 | 1300 / 11000 | 1/690 / 1/4300 |
| **5%** | 0.012 | **33 / 91** | 1/23 / 1/53 |
| 8% | 0.018 | 5.1 / 8.4 | 1/4 / 1/6 |
| 10% | 0.023 | 3.0 / 4.2 | 1/2.6 / 1/3.4 |

**Required systematics.** With the current priors (hybrid+axion : B′ ≈ 0.4; hybrid+bino : B′ ≈ 0.12), posterior odds of 10:1 need:
- **≤ 5% to confirm a true hybrid**, and ≤ 3% at 2.2 TeV with bino dark matter;
- **≤ 8% to confirm a true B′**, and ≤ 10% with bino.

This is the experimental target to quote: 5% on σ(pp → T + X) × BR at 2–3 TeV.

## (2) Auditing B′'s ledger
- **m_t factor.** |dy′/dM_t| = **0.0442** at M_t = 172.80 (Pass 12707: 0.0427 at 172.57). For comparison, the hybrid's is 0.0536 (ledger 0.05; a ×1.07 change, not propagated).
- **A missing cost: Belle 2026.** Belle ([arXiv:2601.07104](https://arxiv.org/abs/2601.07104)) excludes minimal B-mesogenesis for m_ψ > 2.5 GeV and for 2.15–2.3 GeV (Pass 12733). The ledger had only used this to cap the dark-baryon DM share. It never charged the lost prior volume. The kinematic window is m_ψ ∈ [0.94, 4.34] GeV, of which **41% (flat prior) or 60% (log-flat)** survives.
- **Result:** B′ = 15 × 0.0442 × 0.34 × 0.25 × (0.41–0.60) = **0.023–0.034** (previously 0.055).

| W = 15 GeV | evidence vs SM |
|---|---|
| A | 0.025–0.039 |
| **B′** | **0.023–0.034** (corrected) |
| hybrid + axion (\|κ\| ≲ 0.01) | 0.011 |
| hybrid + bino | 0.0027–0.0041 |

**A and B′ are now level, and neither leads clearly.** All remain 25–40× below the SM.

## (3) A versus the hybrid with an axion
| | A | hybrid + axion |
|---|---|---|
| axion mass | **230 μeV** (f_a = μ₀, fixed by the quartic zero) | 18 μeV post-inflation without strings; 40–180 μeV with the 2021–2025 string simulations; anything pre-inflation |
| θ_i | 0.992π (tuned) | generic |
| TeV vectorlike quark | **none** | Q + U at ~2 TeV, y′ = 0.43–0.46 |
| neutrinos | two-N seesaw, m_ββ 1.4–3.7 meV (NO) | not fixed |

**The axion does not separate them cleanly.** A's 230 μeV sits near the string-simulation range of the hybrid's post-inflation axion.

**The vectorlike quark does:**
- **HL-LHC or FCC-hh finds a ~2 TeV top partner:** A is excluded.
- **No partner below ~6 TeV:** the hybrid (and B′) are excluded.

The only other A-specific signal is MADMAX at exactly 230 μeV with the predicted coupling.

## (4) κ = 0 from a bulk hypermultiplet (sketch with numbers)
**The mechanism:**
- **No bulk cubic.** In 5D N = 1 SUSY a bulk hypermultiplet has no bulk superpotential, so tr S³ can only arise on a brane.
- **Volume suppression.** On a brane, each leg of a bulk field carries (πM_*R)^{−1/2}, so **κ_eff = c(πΛR)^{−3/2} = 0.0057 / 0.0043 / 0.0034 c** at ΛR = 10 / 12 / 14. That is safely below the 0.01 tolerance (Pass 12907) for c ≲ 2–3.
- **λ follows.** With Σ on the brane and S in the bulk, λ_eff ~ (πΛR)^{−1/2}c′ = **0.15–0.18**.

**The prediction checks out.** The κ = 0 scan (Pass 12906) unifies **best at small λ**: 66% in 4D and **84% with the orbifold** for λ ∈ [0.1, 0.25], against 58% and 79% for λ ∈ [0.5, 1.25].

**A brane-localised 54 is the wrong choice.** It would see the cutoff M_* = Λ ≈ 10¹⁷ GeV directly and get κ_eff ≈ 1.6c from tr S⁴/M_*.

**Open (an unbuilt half, named):**
- that the orbifold parities keep the 54's Pati–Salam-singlet zero mode;
- that its KK tower is SO(10)-complete enough not to disturb the ΛR ≈ 10–14 window.

## (5) DW no-go: more groups, and a review request
| group | result |
|---|---|
| Z₂ × Z₂ × Z_N (N = 2, 4, 6, 8, 10, 12), Z₂⁴, Z₃³, Z₂² × Z₃² | **none passes** |

- **Structural exclusions:**
  - in Z₂^k every element has order 2, so 10·10 is always allowed;
  - odd-order groups cannot charge Σ.
- **Quality exclusions:** in the others, the X insertions cap the harmful dimension at 6–10.
- **Control:** Z₂² × Z₁₀ has 8,960 assignments that reach dimension 12 without X.
- **Review request:** `CROSS_TRACK_12908_DW_REVIEW_REQUEST.md` asks the other track for counterexamples from its exceptional or orbifold structures, or an objection to the identity.

## Status (W = 15 GeV)
- **Evidence:** A 0.025–0.039 ≈ B′ 0.023–0.034 > hybrid + axion 0.011 > hybrid + bino 0.003–0.004.
- **The hybrid's preferred form:** a bulk 54 (κ ≈ 0) plus orbifold doublet–triplet splitting plus axion dark matter.
- **The decisive measurements:**
  - a TeV vectorlike quark (A vs the rest);
  - y′ at ≤ 5% systematics (hybrid vs B′);
  - Belle II's inclusive B → baryon + missing energy (B′).

## Prior art
- **y′ at FCC-hh:** Pass 12752.
- **Mesogenesis constraint:** Belle 2601.07104, via Pass 12733.
- **Volume suppression of bulk-field brane couplings:** standard in orbifold GUTs (Hall–Nomura; Hebecker–March-Russell).
- **Axion string simulations:** as cited on the status page (Pass 12755: 36–219% of DM at 230 μeV; m_a ranges 40–180 μeV, Buschmann et al.).
- **DW no-go:** Passes 12719 and 12904–12907.
