# Pass 12911: B′'s 0.25 "reheating overlap" double-counted what the baryogenesis density now computes; removing it puts B′ at 0.125–0.23 against A's 0.026–0.040 (B′ ≈ 5:1); Belle II covers 25–86% of B′ at 10 ab⁻¹ and 46–100% at 50 ab⁻¹; FCC-hh's top-partner search carries the most information, then broadband haloscopes; A's overclosure factor is unchanged by the 2026 string results

Claude track. Follows Pass 12910. **Not a theory of everything.**
- Script: `analysis/toe_pass12911_round.py` (≈5 s).
- Certificate: `data/toe_pass12911_round.json`.
- Tests: `tests/test_toe_pass12911.py`, 3 tests passing.
- Note: **`analysis/NOTE_A_VS_BPRIME_2030S.md`**, rebuilt.

## (1) Belle II's inclusive reach for B → baryon + missing energy
**Method:**
- **Baseline:** Belle's B⁰ → Λ + invisible limit of 2.1–3.8×10⁻⁵ at 711 fb⁻¹ ([2110.14086](https://arxiv.org/pdf/2110.14086)).
- **Improvements assumed:** tagging ×2, and an inclusive gain g = 1, 3 or 10 from summing p, Λ, Σ, Λ_c, … channels.
- **Scaling:** background-limited (1/√L) or background-free (1/L).
- **Cross-check:** the background-limited, g = 1, 50 ab⁻¹ case (1.8×10⁻⁶) agrees with the [2101.02706](https://arxiv.org/pdf/2101.02706) scaling (~3×10⁻⁶).

| L | case | reach | B′ coverage |
|---|---|---|---|
| 10 ab⁻¹ | background-limited, g = 1 / 3 / 10 | 4.0 / 1.3 / 0.40 ×10⁻⁶ | 25% / 54% / 84% |
| 10 ab⁻¹ | background-free, g = 3 | 3.6×10⁻⁷ | 86% |
| 50 ab⁻¹ | background-limited, g = 1 / 3 / 10 | 1.8 / 0.6 / 0.18 ×10⁻⁶ | 46% / 75% / 95% |
| 50 ab⁻¹ | background-free, g = 3 | 7×10⁻⁸ | 100% |

**Coverage is 25–86% at 10 ab⁻¹ and 46–100% at 50 ab⁻¹.** This brackets the status page's 26–61% / 62–89%. What separates "B′ settled by 2032" from "settled only by 2042" is the inclusive gain, i.e. how many baryon channels the analysis sums.

## (2) B′'s ledger factors
**The 0.34 is genuine.** The dark-dimension coupling λ ∈ [10⁻⁴, 2.3×10⁻³] (R = 0.009–0.2 μm) occupies 0.34 of a log prior on [10⁻⁴, 1] (Passes 12707 and 12709). It stays.

**The 0.25 double-counts.**
- **What it was:** the "mean overlap of B′'s reheating window with Dark_CP's 5–60 MeV" (Pass 12709), a stand-in for whether mesogenesis works inside B′'s T_RH window.
- **Why it no longer fits:** the Pass 12910 density convention computes exactly that viability, integrating T_R over B′'s own window, 6–17 MeV. Keeping both counts the T_R requirement twice.
- **A parallel:** A was never charged a T_RH-window factor for its leptogenesis (2.5×10⁶–2.5×10¹⁰ GeV, Pass 12901).

| accounting | A | B′ | A : B′ |
|---|---|---|---|
| 0.25 kept (Pass 12910) | 0.026–0.040 | 0.031–0.058 | 0.74 |
| **0.25 removed (adopted)** | 0.026–0.040 | **0.125–0.23** | **0.18** |

**B′ leads A by about 5:1** under the consistent accounting. All values remain below 1 against the SM, and the lead rests on bookkeeping choices that are stated, not on data.

## (3) A vs B′ outcome table, rebuilt
`NOTE_A_VS_BPRIME_2030S.md` now lists three things for each experiment:
- the expected information (mutual information between model and outcome, A and B′ only, at A : B′ = 0.18);
- the odds after a signal;
- the odds after a null result.

| experiment | expected information |
|---|---|
| FCC-hh top partner to ~10 TeV | **0.62 bit** |
| broadband haloscopes to 1.5 meV | 0.57 |
| haloscopes to ~400 μeV (A's 230 μeV) | 0.30 |
| Belle II inclusive, 50 ab⁻¹ | 0.29 |
| Belle II inclusive, 10 ab⁻¹ | 0.19 |
| HL-LHC top-partner discovery | 0.01 |

- **The FCC-hh top-partner search carries the most information**, because it settles the question either way.
- **Over the next decade the haloscopes and Belle II are about equal** (~0.3 bit each).
- **HL-LHC adds almost nothing,** because its discovery reach (1.44 TeV) is below today's exclusion.

## (4) Expected information, the decision-value statement
At today's odds, the single most valuable measurement is one that **covers A's 230 μeV axion with KSVZ-like sensitivity**:
- a null result moves A : B′ from 0.18 to 0.07;
- a signal confirms A.

Belle II's inclusive analysis matters as much, but only if it sums enough baryon channels (g ≳ 3) to cover more than half of B′ at 10 ab⁻¹. **Recommendation:** push Belle II for a channel-summed inclusive B → baryon + E_miss analysis. It is the cheapest large information gain.

## (5) A's overclosure factor against 2026 string results
**The newest range:** 2026 work quotes the post-inflationary axion DM mass as m_a ≈ 95–450 μeV ([2603.15585](https://arxiv.org/pdf/2603.15585), an AQN-framed paper restating the [2502.02398](https://export.arxiv.org/pdf/2502.02398) range).

**The ranges Pass 12744 already used:**
- 95–450 μeV, giving P(≤ 100% of DM) = 0.57;
- AMR with walls (≤ 300 μeV), giving 0.77;
- Hoof et al. with walls, giving 0.53.

**Nothing new moves them, so A's overclosure factor is unchanged.** The open issue is still the string and wall dynamics at the QCD transition.

## Status (W = 15 GeV, adopted accounting)
- **Evidence:** B′ 0.125–0.23 > A 0.026–0.040 ≫ hybrid 0.002–0.004 (closed).
- **Decisive next results:**
  - a 230 μeV haloscope result (A);
  - a channel-summed Belle II inclusive search (B′);
  - finally, the FCC-hh top partner.

## Prior art
- **Mesogenesis formulas and windows:** Passes 12707–12709.
- **Baryogenesis density convention:** Pass 12910.
- **Belle limit:** 2110.14086.
- **Reach scaling:** 2101.02706.
- **Axion string ranges:** Pass 12744; 2502.02398; 2603.15585.
