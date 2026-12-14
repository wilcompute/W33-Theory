# Quartic-zero ledger: history and decision schedule (Claude track, as of Pass 12963, 2026-12-13)

A one-page operating sheet. When new data arrive, find the row below and update the ledger mechanically. Rules live in `analysis/toe_ledger.py`: (a) new data, (b) outside objection, (c) consistency across models.

## History of A : B′ under the change policy (Pass 12915 onward)

| pass | change | rule | A : B′ |
|---|---|---|---|
| 12941–12942 | B′ radion row; C-DM prescription posterior | c / a | 1.27 |
| 12959 | post-JUNO global ordering fit (Δχ² 4.6 / 9.4): A's ordering factor 0.843–0.916 → 0.842–0.852 | a | 1.21 |
| 12960 | PDG 2026 M_t = 172.60 ± 0.27 in **both** slope rows (A 1.395 → 1.540, B′ 0.0442 → 0.0419; A-variants follow; C-DM direct → PDG) | a, c | **1.41** |
| 12961 | forecast rows only (haloscope P(signal\|A) 0.30 → 0.43; Belle II at realistic luminosity) | — | 1.41 |
| 12971 | ACT DR6 lensing A_lens = 1.013 ± 0.023 (arXiv:2304.05202) on B′'s ULA second-DM branch, ×0.13–0.70 (previously forecast only) | a | **1.53** |

**Saturated inputs** (can no longer move the ratio):
- neutrino ordering: A's factor is at its normal-ordering-certain limit 0.842 (Pass 12960);
- α_s: 0.1180 unchanged (Pass 12961).

## Decision schedule (signals are decisive; nulls multiply the odds)

| when | experiment | tests | P(signal \| model) | A : B′ after a null (central path) | source |
|---|---|---|---|---|---|
| 2027–28 | ALPHA Phase I, 40–80 μeV | A | 0.08–0.16 | 1.25 | 12961 |
| ~2027–30 | DESI DR3 / Euclid, evolving DE | C-DM prescription factor (0.25–1.0) | — | (C-DM only) | 12928, 12962 |
| ~2030 | **Belle II ~2.5 ab⁻¹**, B → baryon + invisible | **B′** | 0.41 (0.32–0.46 for 1.5–3.5 ab⁻¹) | **2.10** | 12961–12962 |
| 2030s | MADMAX + full ALPHA, 40–400 μeV | A | remaining share 0.23–0.49 | 1.36 | 12961 |
| ~2035 | Belle II ~4 ab⁻¹ | B′ | +0.13 | 1.56 | 12961 |
| ≥ 2034 | SHiP heavy neutral leptons | C-DM's optional ARS branch only (enhanced mixing above the seesaw line) | not quantified | — | 12963 |
| ~2041 | HL-LHC top partner | B′ | 0.05 | 1.65 | ledger |
| ≳ 2045 | FCC-ee M_t (± 0.02) | C-DM band 172.50–172.85 | 0.95 vs 0.45 | — | ledger |

**By ~2041 (central):** P(A discovered) ≈ 0.25, P(B′ discovered) ≈ 0.21, and ~0.54 still open. **First decisive test: Belle II ~2030, aimed at B′.**

## How to apply a new result

1. **Measurement of an existing row's input** → rule (a): recompute that row for **every** model that uses the input (rule c), then rerun `py -3 analysis/toe_ledger.py` and update the pinned controls in tests 12912/12913/12941/12959 with provenance.
2. **Signal in a decisive test** → the other model's evidence for that observable is 0. Record it as a new row, not a factor tweak.
3. **Null** → multiply by (1 − s_A)/(1 − s_B′) as in `analysis/toe_pass12961_forecast.py`; replace the forecast row by an evidence row.

## Belle II evidence-row recipe (Pass 12964)

When Belle II publishes a 90% CL upper limit BR_max on inclusive B → baryon + invisible, add the B′ evidence row "Belle II inclusive limit" with factor = P(B′'s required BR < BR_max), using the Pass 12911 prior (`analysis/toe_pass12964_round.py`):

| BR_max | 1e-5 | 3e-6 | 1e-6 | 3e-7 | 1e-7 | 3e-8 |
|---|---|---|---|---|---|---|
| B′ factor | 1.00 | 0.68 | 0.38 | 0.11 | 0.009 | 0 |

With A : B′ = 1.41:
- a limit at 3·10⁻⁶ gives about 2.1;
- one at 10⁻⁶ gives about 3.7;
- one at 10⁻⁷ effectively excludes B′.

Keep the existing m_ψ-window row (a different observable: the mass range, not the rate).
