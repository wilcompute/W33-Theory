# A vs B′: which result in the 2030s–2070s moves the odds, and by how much (Claude track; Pass 12909, rebuilt in Pass 12911)

**The two completions** of the quartic-zero programme (the Higgs quartic λ vanishing near μ₀ ≈ 2.5×10¹⁰ GeV):
- **A:** an intermediate-scale axion with f_a ≈ μ₀, plus seesaw leptogenesis. It has no new TeV states.
- **B′:** a nanometre-scale dark dimension, a TeV vectorlike top partner fixing y′ ≈ 0.50, and B-mesogenesis dark baryons.

## Where they stand (evidence against the SM, SM top-mass prior width 15 GeV)
| accounting | A | B′ | A : B′ |
|---|---|---|---|
| **adopted (Pass 12911):** baryogenesis charged like dark matter; B′'s old "reheating overlap" factor removed (it double-counted) | 0.026–0.040 | **0.125–0.23** | **0.18** (B′ ≈ 5:1) |
| Pass 12910 (overlap kept) | 0.026–0.040 | 0.031–0.058 | 0.74 |
| ledger before Pass 12910 (baryogenesis not charged) | 0.024–0.037 | 0.023–0.034 | 1.1 |

**All values remain below 1 against the SM.** B′'s preference over A depends on bookkeeping choices that are stated, not on data.

## Belle II's reach for B → baryon + missing energy (Pass 12911 estimate)
**Method.** The reach is scaled from Belle's B⁰ → Λ + invisible limit (3×10⁻⁵ at 711 fb⁻¹), with:
- tagging improved ×2;
- an inclusive gain g = 1–10 from summing baryon channels;
- background-limited (∝ 1/√L) or background-free (∝ 1/L) scaling.

| luminosity | reach | B′ covered |
|---|---|---|
| 10 ab⁻¹ (~2032) | 1×10⁻⁷ – 4×10⁻⁶ | **25–86%** (99% if background-free with g = 10) |
| 50 ab⁻¹ (~2042) | 2×10⁻⁸ – 2×10⁻⁶ | **46–100%** |

## Outcomes (adopted accounting, A : B′ = 0.18; only A and B′ considered)
| experiment | P(signal) | expected information | A : B′ if signal | A : B′ if null |
|---|---|---|---|---|
| FCC-hh top partner up to ~10 TeV (2070s) | 0.84 | **0.62 bit** | 0 (B′) | ∞ (A) |
| broadband haloscopes up to 1.5 meV (~2045) | 0.15 | 0.57 bit | ∞ (A) | 0.007 |
| haloscopes up to ~400 μeV, covering A's 230 μeV (~2035) | 0.09 | 0.30 bit | ∞ (A) | 0.07 |
| Belle II inclusive, 50 ab⁻¹ (~2042) | 0.67 | 0.29 bit | 0 (B′) | 0.89 |
| Belle II inclusive, 10 ab⁻¹ (~2032) | 0.52 | 0.19 bit | 0 (B′) | 0.49 |
| HL-LHC top-partner discovery (2030s) | 0.04 | 0.01 bit | 0 (B′) | 0.19 |

With the overlap kept (A : B′ = 0.74), the ranking is the same, but the two Belle II searches move above the 400 μeV haloscope search.

## What to watch
1. **A haloscope signal near 230 μeV is the one 2030s result that would overturn the current preference.** Its null result alone moves A : B′ to 0.07.
2. **Belle II's inclusive search is B′'s near-term test.** A signal confirms B′ outright. A null at 10 ab⁻¹ moves the odds only about 2.7× toward A, because the coverage is uncertain.
3. **The top-partner search remains the final yes/no:**
   - a ~2 TeV partner ends A;
   - no partner below ~6 TeV ends B′.

   HL-LHC adds almost nothing, because its discovery reach is below the current exclusion.

## Sources
- Coverage and information numbers: `analysis/toe_pass12911_round.py` and `data/toe_pass12911_round.json`.
- Baryogenesis convention: Pass 12910.
- Belle limit: arXiv:2110.14086.
- Belle II scaling cross-check: arXiv:2101.02706.
- Haloscope coverage: Pass 12728.
