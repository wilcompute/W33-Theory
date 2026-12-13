# Pass 12927 — C-DM's leptogenesis, a selection test for μ₀, inflation, timelines, and a watcher run

Claude track. Script `analysis/toe_pass12927_round.py`. Data `data/toe_pass12927_round.json`. Test `tests/test_toe_pass12927.py`.

**Status:** estimates with stated inputs. Ledger unchanged; the C-DM factors already carry these ranges (Pass 12926).

## 1. Leptogenesis at T_rh ~ 10⁸ GeV: C-DM forces it to low scale

**Non-thermal route** (inflaton → NN, m_φ = 3×10¹³ GeV, Davidson–Ibarra ε₁ ≤ 3M₁m₃/(8πv²)):
- It needs **M₁ ≥ 2.5×10¹¹ GeV**.
- At that mass the N Yukawa shifts m_H² by **4×10¹³ m_h²**, using the Vissani-type estimate y²M²/(4π²).
- Finite naturalness, which is C-DM's own motivation (Passes 12922–12924), allows **M₁ ≲ 7×10⁶ GeV**.

**So within C-DM only low-scale leptogenesis is consistent:** resonant, or ARS with GeV-scale heavy neutral leptons.
- This is the **first laboratory handle C-DM has**. If the HNLs are GeV-scale (ARS), SHiP, DUNE's near detector and FCC-ee at the Z pole can see them.
- **Caveat: it is not a sharp prediction.** Resonant leptogenesis at 10⁶ GeV is invisible.

## 2. Step back: does a selection principle explain where μ₀ sits?

**Setup:**
- At α_s = 0.1180, the quartic vanishes at the Planck scale (M_crit) for M_t = 171.0 GeV.
- μ₀ falls in [10¹⁰, 10¹¹] GeV for a 0.7 GeV-wide strip of M_t.

**Results:**

| hypothesis for the M_t (equivalently λ) prior | P(μ₀ in the observed decade) | Bayes factor vs flat |
|---|---|---|
| flat over ±15 GeV (fair null, the ledger's W) | 0.023 | 1 |
| metastability selection: uniform between criticality and the lifetime bound (~178 GeV) | 0.100 | 4.3 |
| criticality attractor, Gaussian about M_crit, σ = 0.3 / 1 / 3 GeV | — | 0.0 / 2.5 / 3.3 |

**Reading:**
- Selection for a long-lived metastable vacuum helps by about a factor of 4, but only because it shrinks the M_t range. It does not single out 10¹⁰ GeV.
- A sharp criticality attractor (σ = 0.3 GeV) is disfavoured: it predicts μ₀ near M_Pl.
- No selection principle tested explains μ₀ better than "M_t is what it is". The question stays open, and the trials factors in the ledger stand.

## 3. Inflation compatible with C-DM (N ≈ 50)

**Data** ([2512.05108](https://arxiv.org/html/2512.05108v2)): n_s = 0.9679 ± 0.0033 (CMB-SPA) and 0.9726 ± 0.0028 (with DESI DR2), with r < 0.036.

| model | n_s (N = 50) | pulls (SPA / +DESI) | r |
|---|---|---|---|
| Starobinsky / α ≈ 1 attractor | 0.9600 | −2.4 / −4.5σ | 0.005 |
| φ^(1/3) | 0.9767 | +2.7 / +1.5σ | 0.027 |
| φ^(2/3), φ¹ monodromy | 0.973 / 0.970 | within 1.6σ | 0.053 / 0.080: **excluded by r** |

**Reading:**
- The simple families straddle the data: attractors are too red, and the only r-allowed monomial is too blue.
- C-DM needs an intermediate potential, for example a deformed α-Starobinsky model of the kind in [2606.24131](https://arxiv.org/pdf/2606.24131).
- This is a model-building cost, not an exclusion. Note also that the DESI-driven shift in n_s sits on top of a ~2.8σ BAO–CMB tension.

## 4. When do the decisive experiments report? (rough planning dates, Dec 2026)

| ~year | experiment | expected bits (A, B′, C-DM) |
|---|---|---|
| 2033 | haloscopes, MADMAX after LS3 (A's band) | 0.18 |
| 2042 | Belle II, 50 ab⁻¹ (at 0.86 ab⁻¹ in June 2026; upgrades ~2032) ([KEK](https://www.kek.jp/en/press/202606051400)) | 0.66 |
| 2045 | broadband axion search to 1.5 meV | 0.85 |
| 2060 | FCC-ee M_t (FCC-ee preferred by the CERN Council May 2026; decision by 2028; HL-LHC to 2041) ([CERN](https://home.cern/european-strategy-particle-physics-reaches-important-milestone/)) | 0.19 |
| 2075 | FCC-hh top partner | 0.92 |

**Realistic first decisive information is a 2030s haloscope result and then 2040s Belle II.** The dates are planning estimates, not schedules.

## 5. Weekly watchers, run locally (Dec 12)

- **μ₀ inputs:**
  - [2612.04481](https://arxiv.org/abs/2612.04481) is a Tera-Z projection;
  - [2611.40436](https://arxiv.org/abs/2611.40436) is a colour-reconnection method for M_t.
  - Neither reports a new value.
- **τ mass:** no new value; PDG 1776.93 ± 0.09 MeV, −0.43σ vs Koide.
- **Result:** μ₀, the C band and the ledger are unchanged.
- The cloud versions still run on Mondays: 13:00 and 14:00 UTC.
