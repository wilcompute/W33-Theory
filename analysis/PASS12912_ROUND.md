# Pass 12912: B′'s second dark-matter component was never charged; with its density factor (0.11–0.16) B′ falls to 0.014–0.036 and A : B′ = 1.35 (a tie again); no projected haloscope covers A's 230 μeV at KSVZ coupling, so Belle II's inclusive search becomes the most informative near-term measurement; one script now regenerates the whole ledger; B′'s coupled-ULA growth signal reaches 2–3σ only with DESI + Euclid or Simons Observatory

Claude track. Follows Pass 12911. **Not a theory of everything.**
- Scripts:
  - `analysis/toe_pass12912_round.py` (≈5 s);
  - **`analysis/toe_ledger.py`** (new; regenerates `analysis/TOE_LEDGER.md` and `data/toe_ledger.json` from the certificates).
- Certificate: `data/toe_pass12912_round.json`.
- Tests: `tests/test_toe_pass12912.py`, 4 tests passing.
- Note: **`analysis/NOTE_BELLE2_INCLUSIVE_MESOGENESIS.md`** (one-page proposal).

## (1) Stress test of B′: the second dark-matter component
**Why it is needed.** Minimal mesogenesis gives Ω_ψ/Ω_DM = (m_ψ/m_p)/5.36 = **0.19–0.50** for the allowed m_ψ ≤ 2.5 GeV (Belle 2026). So at least half of the dark matter must come from elsewhere.

**Why it is a cost.** The ledger had that component at factor 1 ("generic"), while A pays 0.082 for its axion. That is an inconsistency of the same kind as the one fixed in Pass 12911.

**B′'s own candidate (Passes 12740–12744):**
- **What it is:** a geometric ultralight ALP, with Ωh² = 0.1(f/10¹⁷ GeV)²(m/10⁻²² eV)^{1/2}θ².
- **Priors:** log-flat f ∈ [10¹⁴, 10¹⁸] GeV, m ∈ [5×10⁻²¹, 0.02] eV, θ uniform.
- **DM factor:** **0.109**. A generic axion (Pass 12907 recipe) would give 0.155.

**Prior-range sensitivity of B′'s other factors:**
- **Dark-dimension coupling range:** 0.34 for the ledger prior [10⁻⁴, 1]; 0.23 for [10⁻⁶, 1]; 0.12 for [10⁻³, 1].
- **Baryogenesis factor:** 1.01 / 1.35 / 2.00 for A_CP priors starting at 10⁻⁴ / 10⁻³ / 10⁻².

**Evidence:**

| | A | B′ | A : B′ |
|---|---|---|---|
| Pass 12911 | 0.026–0.040 | 0.125–0.23 | 0.18 |
| **Pass 12912 (second DM charged; `toe_ledger.py`)** | **0.026–0.040** | **0.014–0.036** | **1.35** |

**A and B′ are tied within the prior-range spread** (B′ moves by ×0.35–1.5 under the alternative priors above). Neither preference reported in Passes 12909–12911 survives a consistent accounting. **The data do not yet distinguish them.**

## (2) Belle II proposal
`NOTE_BELLE2_INCLUSIVE_MESOGENESIS.md` sets out the case for an inclusive search:
- **What to sum:** p, Λ, Σ, Λ_c and up to two pions, with combined hadronic and semileptonic tags, fitting M²_miss for m_ψ ≤ 2.5 GeV.
- **What it reaches:** 10⁻⁷–10⁻⁶ by 50 ab⁻¹, covering 46–100% of B′.

## (3) Haloscope coverage of A's 230 μeV axion
**The projected experiments:**
- ALPHA: up to ~200 μeV, with Phase I at 40–80 μeV ([2608.10292](https://arxiv.org/pdf/2608.10292); review [2203.14923](https://arxiv.org/pdf/2203.14923));
- MADMAX: 50–100 μeV (its early design aimed at 40–400 μeV, [1611.04549](https://arxiv.org/pdf/1611.04549));
- BREAD: from ~1 meV.

**No projected experiment reaches 230 μeV at KSVZ coupling.** P(covered by ~2035) is taken as 0–0.3, down from Pass 12728's 0.6. **A sits in a coverage gap,** so its near-term test is weaker than the status page implied.

**Expected information** (A vs B′ only, at A : B′ = 1.35; from `TOE_LEDGER.md`):

| experiment | bits |
|---|---|
| FCC-hh top partner | 0.98 |
| broadband haloscopes to 1.5 meV (~2045) | 0.85 |
| Belle II inclusive, 50 ab⁻¹ | 0.68 |
| **Belle II inclusive, 10 ab⁻¹** | **0.48** |
| haloscopes covering 230 μeV by ~2035 | 0.07 |
| HL-LHC top-partner discovery | 0.03 |

## (4) One regenerable ledger
`analysis/toe_ledger.py` reads the certificates of Passes 12733–12912. It lists every factor with its source and writes `TOE_LEDGER.md`.
- **Control:** it reproduces A (0.026–0.040) and the hybrid (0.0019–0.0038) exactly.
- **Rule from now on:** ledger changes go through this script, not through prose.

## (5) B′ tests before 2032
B′'s coupled ULA predicts fσ8 2–3% low and the CMB-lensing amplitude 1.5–3.5% low (Passes 12744–12747). The precisions below are assumptions, not collaboration forecasts:

| probe (assumed precision) | B′ signal |
|---|---|
| fσ8, DESI DR2-era full shape (3%) | 0.7–1.0σ |
| fσ8, DESI final (1.5%) | 1.3–2.0σ |
| fσ8, DESI + Euclid (1%) | 2.0–3.0σ |
| CMB lensing, ACT DR6 (2.3%) | 0.7–1.5σ |
| CMB lensing, Simons Observatory (1%) | 1.5–3.5σ |

**No test reaches 3σ before about 2030.** The growth and lensing signals are tied to the same second component that now costs B′ its lead. Belle II remains its sharpest test.

## Status (W = 15 GeV, `TOE_LEDGER.md`)
- **Evidence:** A 0.026–0.040 ≈ B′ 0.014–0.036 ≫ hybrid 0.002–0.004 (closed).
- **Decisive measurements:**
  - Belle II's channel-summed inclusive search (B′, 2030s);
  - broadband haloscopes and the FCC-hh top partner (2040s–2070s).

## Prior art
- **Mesogenesis share:** Pass 12733 and Belle 2601.07104.
- **ULA relic scaling:** Hui et al. 2017.
- **B′'s ULA:** Passes 12740–12747.
- **Haloscope projections:** 2203.14923, 2608.10292 and 1611.04549.
- **Belle limits:** 2110.14086 and 2306.08490.
- **Ledger factors:** as listed in `TOE_LEDGER.md`.
