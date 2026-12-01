# Pass 12757 (Claude track): the log law emerges (c_eff ≈ 7 trits), islands in a qutrit code, a portal-robust falsifier, published HL-LHC reach, cover summary

- **Script:** `analysis/explore_pass12757_round.py` → `data/explore_pass12757_round.json`.
- **Tests:** `tests/test_toe_pass12757.py` (3 pass).
- **New:** `analysis/COVER_SUMMARY_FOR_SHARING.md`.

## 1. Three-ring {5,4} qutrit code: the log law
- **Construction:** the Poincaré-disk generator at depth 6 produced 1161 tiles. The patch keeps rings [1, 10, 40, 150], i.e. 201 tiles, with **355 boundary qutrits** once the bulk is fixed. It builds in 16 s, using a vectorised GF(3) rank.
- **Interval entropies** (log 3 units):

| L | S(L) |
|---|---|
| 1 | 1.00 |
| 2 | 2.00 |
| 3 | 3.00 |
| 4 | 3.57 |
| 6 | 4.57 |
| 8 | 5.29 |
| 11 | 5.71 |
| 16 | 6.86 |
| 22 | 8.43 |
| 32 | 8.57 |
| 45 | 9.86 |
| 64 | 10.71 |
| 90 | 11.29 |
| 128 | 11.86 |
| 177 | 12.14 |

- **Fits:** S = 2.40 ln L + 0.35. The log fit has residual 1.4, against 26.3 for a linear fit, and the late slope is 0.010 per leg.
- **Verdict:** the CFT-like log law emerges at this size. The two-ring patch (85 legs) was still linear.
- **Effective central charge:** c_eff = 3a ≈ **7.2 (log 3 units)**, i.e. 7.9 nats or 11.4 bits. It is finite-size and measured over about two decades in L, so it is quoted as indicative.

## 2. Islands
- **Set-up:** the two-ring code with the central tile removed (a 5-leg hole, S = 5 trits), bulk fixed, and the 95 boundary qutrits radiated in random order.
- **Result:** the hole becomes decodable from the radiation (I(H:R) = 2S(H)) after **k\* = 53–66** emissions. The Page-curve peak is at k = 44–54.
- **Verdict:** decoding sets in just after the Page time. This is the tensor-network form of the island rule, realised with trits.

## 3. A falsifier that survives the portal
- **Worst case:** until the W33 portal data arrive, quote a robust exclusion as y′ < (lower 2.5% edge − 0.05). The 0.05 is the worst-case portal shift from Pass 12752.

| M | lower 2.5% edge | robust exclusion line |
|---|---|---|
| 1.5 TeV | 0.364 | 0.314 |
| 2.0 TeV | 0.337 | 0.287 |
| 2.5 TeV | 0.316 | 0.266 |
| 4.0 TeV | 0.271 | 0.221 |

## 4. HL-LHC with the published projection
- **Projection:** CMS-PAS-FTR-22-002 (14 TeV, single lepton, equal branching ratios) gives 5σ discovery up to **1.44 TeV**. That is below today's 1.48 TeV exclusion.
- **Correction:** this supersedes Pass 12756's optimistic heuristic (2.0 TeV discovery).
- **What follows:** HL-LHC mainly extends exclusion, to roughly 1.8–2.0 TeV (assumed offset, flagged). The y′-decisive window becomes about 1.9–2.5 TeV and passes to FCC-hh.

## 5. Cover summary
`COVER_SUMMARY_FOR_SHARING.md` lists the four notes, the one-page summary, the page and the coordination request. For each it gives the audience, the claim and what to check first. It also gives a suggested order (qutrit holography first) and the recent corrections to be ready to explain.

Sources: CMS-PAS-FTR-22-002; CMS FTR-16-005; Han et al. 2302.14642; HaPPY 1503.06237; Page hep-th/9306083; island rule (Almheiri–Engelhardt–Marolf–Maxfield 1905.08762; Penington 1905.08255).
