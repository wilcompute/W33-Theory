# Pass 12960 — Consistent M_t rows at PDG 2026: A : B′ 1.21 → 1.41; neutrino ordering can no longer move A; A's axion band moves to 44–451 μeV, 95% inside MADMAX/ALPHA (was 79%); a haloscope null would bring the ledger to parity (0.99)

Claude track. Scripts:
- `analysis/toe_pass12960_consistent_mt.py`
- `analysis/toe_pass12960_flip_map.py`

Each writes the matching `data/toe_pass12960_*.json`. Ledger rows were updated in `analysis/toe_ledger.py`. Test: `tests/test_toe_pass12960.py`. Control values in tests 12912, 12913, 12941 and 12959 were updated with provenance.

## 0. Parallel d95b8cc7b (read)

- An exact local 10D anomaly-cancelling E₆ relation, with signed multiplicities (−13, 18, −25, −28, 27) on (27, 78, 351, 351′, 650).
- **Independently checked:** the dimension sum is 0, and the quadratic Dynkin-index sum is 0 with indices 3 : 12 : 75 : 84 : 150 (`tests/test_toe_pass12960.py`).
- The canonical S⁶ triplet twist has **exactly one** chiral zero mode. That is one family, not three, consistent with their EIII no-go (verified in Pass 12958).
- Also: KK scalar towers on G₂/SU(3) and a local embedding obstruction to GR. No flavour or ledger content.

## 1. Item 1: consistent M_t rows at PDG 2026 (rule (a); rule (c) for rows that copy A)

| row | was (172.80) | now (172.60) |
|---|---|---|
| A: \|d log₁₀μ₀/dM_t\| | 1.395 | **1.540** (+10%: μ₀(M_t) is curved) |
| B′: \|dy′/dM_t\| | 0.0442 | **0.0419** (−5%) |
| A-U1′, A-LVS ("as A") | 1.395 | 1.540 (rule c) |
| C-DM sharpness ('direct' 172.56 ± 0.31 → PDG 172.60 ± 0.27; toponium kept) | 14.66–21.61 | 14.66–21.72 |

The hybrid is closed, so its row is frozen.

**Ledger now:**
- A 0.0285–0.0419; B′ 0.0045–0.0454; C-DM 0.0029–0.1059; A-U1′ 0.0000–0.0160; A-LVS 0.0002–0.0180.
- **A : B′ = 1.41.**

The two 2026 updates pull in opposite directions: JUNO −5% for A, M_t +16% for A against B′. Still no robust preference.

## 2. Item 4: the ordering cannot flip the ledger

A's factor K(r) = [P_A(NO) + P_A(IO) r]/(½ + ½r) tends to P_A(NO)/½ = **0.8422** as the IO likelihood r → 0. The post-JUNO lower edge is already 0.8423. **Any future normal-ordering result, at any significance, moves A by less than 0.01%.** A's leptogenesis succeeds in NO as well (9% vs 12% in IO), so A is not killed by NO.

## 3. Item 3 extended: flip map and A's axion band

Flipping A : B′ = 1.41 requires one A row to move by ×0.71, or one B′ row by ×1.41.

| future observation | A : B′ after |
|---|---|
| neutrino ordering at any significance | 1.41 (no effect) |
| **haloscope null over A's whole band** (P(signal \| A) ≈ 0.3) | **0.99**: parity |
| null over the ALPHA Phase I share only | 1.30 |
| Belle II inclusive / HL-LHC top partner | B′'s decisive tests (information 0.68 / 0.03 bits, ledger table) |

**A's axion band moves with M_t.** Since f_a ~ μ₀ and μ₀ rose by a factor 1.46, the band shifts from 64–658 μeV to **44–451 μeV**. Log-uniform coverage:
- **MADMAX and full ALPHA (40–400 μeV, [CERN Courier 2026](https://cerncourier.com/a/in-pursuit-of-the-post-inflation-axion/)): 0.95**, up from 0.79;
- **ALPHA Phase I (10–20 GHz ≈ 40–80 μeV, [arXiv:2608.10292](https://arxiv.org/pdf/2608.10292); axion data 2027–28): 0.26.**

**The lower PDG 2026 M_t makes A more testable by the haloscope programme already under construction.** The ledger's haloscope information row (P(signal | A) ~ 0.3) was not recomputed; this coverage gain would raise it.

## 4. Item 5: parallel review

Done (§0). No flavour claims to judge against the MAGNETIC_FLAVOUR_VERDICT evidence rule.
