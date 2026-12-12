# Pass 12909: the bulk-54 route to κ ≈ 0 fails (it lifts Q to ~5×10¹⁵ GeV; Pass 12908 §4 retracted), so the hybrid ends at 0.002–0.004 for generic κ; A's re-audit leaves it level with B′ (A : B′ ≈ 1.1), or behind B′ (≈ 0.36) if baryogenesis is charged for both; NLO single-production uncertainties make FCC-hh's ±0.017 realistic but its decisive 5% needs the flavour-scheme spread resolved; a note on which 2030s results move A vs B′

Claude track. Follows Pass 12908. **Not a theory of everything.**
- Script: `analysis/toe_pass12909_round.py` (≈5 s).
- Certificate: `data/toe_pass12909_round.json`.
- Tests: `tests/test_toe_pass12909.py`, 2 tests passing.
- Notes:
  - **`analysis/NOTE_A_VS_BPRIME_2030S.md`**;
  - an update to `analysis/HYBRID_STATUS_12906.md`;
  - a retraction box in `PASS12908_ROUND.md`.

## (1) The bulk-54 zero mode: the mechanism fails (retracts Pass 12908 §4)
**Why the 54's spectrum splits.**
- **The orbifold must break SO(10).** Doublet–triplet splitting requires an orbifold parity P′ that splits the 10, here to Pati–Salam.
- **Effect on a bulk 54:** with its PS-singlet zero mode (the VEV direction diag(1₆, −3/2·1₄)), the 54's (6,2,2) block is P′-odd. Its KK modes sit at (2n+1)/R only, with no zero mode.

**Q couples to that tower (computed).**
- **The vacuum:** in the κ = 0 benchmark (μ, λ) = (−1.3, 1), the 30 zero modes include 12 Q-type (|Y| = 1/6) pseudo-Goldstones.
- **The coupling:** each has a linear (6,2,2) source |P₆₂₂(Σ₀δQ + δQΣ₀)| = **0.71a**.
- **The consequence:** tree-level exchange of the odd tower through the brane coupling λ tr(Σ²S) gives W_eff ∝ λ²R Σₙ 1/(2n+1)·[P₆₂₂(Σ²)]². That term is not SO(10)-invariant.

| ΛR | M_c | λ_eff (volume-suppressed) | m_Q |
|---|---|---|---|
| 10 | 1.0×10¹⁶ | 0.18 | **5×10¹⁵ GeV** |
| 12 | 8.3×10¹⁵ | 0.16 | 5×10¹⁵ GeV |
| 14 | 7.1×10¹⁵ | 0.15 | 5×10¹⁵ GeV |

- **The Goldstone protection is destroyed at tree level.** The 54, and any field coupled to Σ, must sit on the SO(10)-symmetric brane.
- **The cost:** κ then sees the brane cutoff Λ ≈ 10¹⁷ GeV, so κ_eff ≈ 1.6c. Unless c ≲ 0.006, κ is generic and flows to its IR value ≈ 0.46.

**Final hybrid number** (orbifold + axion dark matter, m_t factor 0.0536):
- **0.0019–0.0038** for a generic κ (F = 0.15–0.21);
- **0.012** only for κ = 0 exactly, which needs an unexplained c ≲ 0.006.

## (2) A's ledger re-audited
- **m_t factor:** |d log₁₀ μ₀/dM_t| = **1.395** at M_t = 172.80 (μ₀ = 3.44×10¹⁰ at 172.70 and 1.81×10¹⁰ at 172.90). Pass 12707 had 1.564 at 172.57, and the ledger used 1.47. **A = 0.024–0.037** (from 0.025–0.039).
- **Baryogenesis was never charged, for either A or B′.**
  - A's MFV leptogenesis succeeds in 9.0% (NO) to 12.3% (IO) of its space (Passes 12705 and 12902).
  - B′'s mesogenesis needs A_CP·BR ≥ 0.5–1.4×10⁻⁷ (Pass 12709). Under log priors A_CP ∈ [10⁻³, 1] and BR ∈ [10⁻⁹, 10⁻⁴], that holds in **27–36%** of the space.
  - **Charging both:** A 0.0021–0.0046 against B′ 0.0064–0.012, so **B′ is ahead about 3:1**.
  - **Without the charge (the ledger's convention since Pass 12733):** A : B′ ≈ 1.1.
- **Both conventions are reported.** Neither is forced, but charging both is the more consistent choice: it treats baryogenesis the way the dark matter is already treated.

## (3) A vs B′ in the 2030s–40s
`NOTE_A_VS_BPRIME_2030S.md` tabulates the odds after each outcome (A : B′ from 1.1 today):
- Belle II null at 10 ab⁻¹ → **1.9**;
- high-mass haloscope null to 400 μeV → **0.43**;
- Belle II null at 50 ab⁻¹ → 4.4;
- broadband haloscope null to 1.5 meV → 0.04.

**A top partner at ~2 TeV ends A.** Its absence below 6 TeV ends B′ (and the hybrid). The top-partner search is the only yes/no discriminator, and the two 2030s experiments each move the odds by 2–5×.

## (4) Can FCC-hh reach the 5% single-production systematic?
**Literature, read verbatim:**
- **Cacciapaglia et al.** ([arXiv:1811.05055](https://arxiv.org/abs/1811.05055), Table I, 13 TeV, T + jet → Wb):
  - 5-flavour NLO: scale +1.9/−1.0% and PDF ±1.9–2.5% at m_T = 1.6–2 TeV;
  - 4-flavour NLO: scale ±13–15%;
  - the central values of the two schemes differ by about **25%** (3.65 vs 2.71 pb at 1.6 TeV).
- **Zidi** ([arXiv:1805.04972](https://arxiv.org/abs/1805.04972), Table 1, 13 TeV, single T with a top): scale ±4.6–5.2% and PDF ±3.5–5.1% in the s-channel-dominated configuration. Its 100 TeV table could not be confirmed verbatim.

**Reading:**
- **8% total (σ(y′) ≈ 0.017) is realistic at NLO.** That gives Bayes factors of 5–8.
- **5% (factor 33–91, a 10:1 verdict) is harder.** It needs the 4-flavour/5-flavour scheme spread resolved, which is an NNLO-level matched calculation, plus ≤ 3% experimental systematics on luminosity, efficiency and branching ratio.
- **Verdict:** **plausible with dedicated theory work, not guaranteed.**

## Status (W = 15 GeV, ledger convention)
- **Evidence:** A 0.024–0.037 ≈ B′ 0.023–0.034 > hybrid 0.002–0.004 (0.012 only if κ = 0 exactly).
- **With baryogenesis charged:** B′ 0.006–0.012 > A 0.002–0.005 > hybrid.

## Prior art
- **Orbifold parities and KK spectra of bulk fields:** standard (Kawamura; Hall–Nomura; Dermisek–Mafi for SO(10) → PS).
- **Single-VLQ NLO:** [1811.05055](https://arxiv.org/abs/1811.05055) and [1805.04972](https://arxiv.org/abs/1805.04972).
- **Upstream passes:** μ₀ machinery from Passes 12685 and 12703; coverage fractions from Passes 12723–12728; evidence recipe from Passes 12733 and 12903–12908.
