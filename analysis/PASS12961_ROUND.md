# Pass 12961 — Dated forecast: Belle II at a realistic 2.5 ab⁻¹ (2030) is the first decisive test (covers 40% of B′); haloscopes by 2035 reach P(signal | A) ≈ 0.43; about half the A/B′ question is resolved by ~2041; α_s unchanged; parallel flag-manifold three families checked (χ = 6)

Claude track. Script: `analysis/toe_pass12961_forecast.py` → `data/toe_pass12961_forecast.json`. Ledger forecast rows were updated in `analysis/toe_ledger.py`; evidence is unchanged. Test: `tests/test_toe_pass12961.py`.

## 0. Parallel 5ee4dc8e4 (read): three families on the flag manifold

- **Construction:** SU(3)/T² (nearly Kähler) with the cyclic-root tangent bundle embedded in E₈. Each of the three cyclic root twists has index +1, giving **three net 27s**.
- **Independent cross-check:** with the standard embedding, heterotic generations = |χ|/2, and χ(SU(3)/T²) = |W(SU(3))| = 6, so 3. (`tests/test_toe_pass12961.py`)
- This is the established flag-manifold heterotic route, which they cite ([arXiv:1107.3573](https://arxiv.org/abs/1107.3573), [arXiv:1210.5933](https://arxiv.org/abs/1210.5933)). They claim no SM spectrum.
- **It is the first three-family route in either track.** It contrasts with the S⁶ triplet twist (1 family, d95b8cc7b) and the EIII index (never 3, Pass 12958).

## 1. Item 1: haloscope row re-derived

- A's band is 44–451 μeV at PDG 2026 M_t (Pass 12960); A's point estimate moves from 230 to 157 μeV. That is out of the 2026 gap and inside the full ALPHA 40–400 μeV design range ([Yale ALPHA](https://axion-dm.yale.edu/alpha-experiment), [Millar et al. 2210.00017](https://arxiv.org/abs/2210.00017)).
- **Assumption:** each stage reaches A's coupling (0.4–1.7 g_KSVZ) with probability q ∈ [0.3, 0.6]:
  - ALPHA Phase I (2027–28, 40–80 μeV): s_A = 0.08–0.16;
  - MADMAX plus full ALPHA (2030s): remaining share 0.23–0.49.
- **P(signal | A) by 2035 = 0.30–0.57, central 0.43** (was 0.30). The ledger information row rises from 0.15 to 0.24 bits.

## 2. Item 2: B′'s tests at realistic luminosity

Belle II recorded about 314 fb⁻¹ in 2026ab and is near 0.9 ab⁻¹ cumulative, with a long shutdown planned for 2032–33 ([KEK 2026](https://www-linac.kek.jp/linac-com/report/b2gm/highlight-plan-okada-260706.pdf)). **Assumed:** ~2.5 ab⁻¹ by 2030, ~4 ab⁻¹ by 2035.

Coverage of B′ (Pass 12911 function), as min / mean / max over background and enhancement assumptions:

| luminosity | coverage |
|---|---|
| 2.5 ab⁻¹ | 0.06 / **0.41** / 0.68 |
| 4 ab⁻¹ | 0.12 / 0.48 / 0.74 |
| 10 ab⁻¹ | 0.25 / 0.62 / 0.86 |

The new ledger row "Belle II ~2.5 ab⁻¹ by ~2030" carries 0.25 bits.

## 3. Item 3: α_s

The PDG average is unchanged at 0.1180 ± 0.0009 (2025 update; [PDG talk](https://indico.cern.ch/event/1536930/contributions/6782347/attachments/3195078/5687473/alpha_s-2025_PDG_202512.pdf), [arXiv:2512.23792](https://arxiv.org/abs/2512.23792v2)). FLAG lattice is 0.1183 ± 0.0007, which C-DM already brackets. **No change.**

## 4. Item 4: dated forecast (central reach q = 0.45; signals decisive)

Starting from A : B′ = 1.41:

| stage | s_A | s_B′ | A : B′ if all null so far | P(A found) | P(B′ found) | still open |
|---|---|---|---|---|---|---|
| 2028 ALPHA Phase I | 0.12 | 0 | 1.25 | 0.07 | 0 | 0.93 |
| 2030 Belle II 2.5 ab⁻¹ | 0 | 0.41 | **2.10** | 0.07 | 0.17 | 0.76 |
| 2035 MADMAX + full ALPHA | 0.35 | 0 | 1.36 | 0.25 | 0.17 | 0.58 |
| 2035 Belle II 4 ab⁻¹ | 0 | 0.13 | 1.56 | 0.25 | 0.20 | 0.55 |
| ~2041 HL-LHC top partner | 0 | 0.05 | 1.65 | 0.25 | 0.21 | 0.54 |

**Pessimistic and optimistic reach:**
- by ~2041, P(A found) = 0.17–0.33 and P(B′ found) = 0.21; 46–62% remains open;
- the null-path odds end at 1.24–2.06.

**Reading:**
- **The first decisive test is Belle II around 2030, and it tests B′.**
- The haloscopes test A mostly in the 2030s.
- If everything comes back null, the ledger ends roughly where it is now: the two kinds of null largely cancel.

## Status

A : B′ = 1.41 (evidence unchanged). The forecast inputs are labelled assumptions (luminosity path, reach probability q).
