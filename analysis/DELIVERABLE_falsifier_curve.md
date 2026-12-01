# Deliverable: the quartic-zero falsifier curve (Claude track, Pass 12761)

**Figure:** `analysis/figures/pass12761_falsifier_curve.png`.
**Data:** `data/explore_pass12752_floorfit.json`, `data/explore_pass12761_round.json`.

## The prediction
- **The claim:** if the Higgs quartic's zero at μ₀ ≈ 2.5×10¹⁰ GeV is a criticality point (λ = β_λ = 0) caused by a vector-like top partner of mass M_VL, the partner's Yukawa must satisfy y′ ≥ y′_floor(M_VL).
- **The floor** (80-sample Monte Carlo over M_t = 172.80 ± 0.26 GeV, α_s = 0.1180 ± 0.0009, threshold ± 10%; 1.74–30 TeV):
  - median: 0.450 − 0.057 ln(M/TeV);
  - 2.5% edge: 0.403 − 0.095 ln M;
  - 97.5% edge: 0.479 − 0.032 ln M.

## Robustness to extra scalars (W33 benchmark, provided by the other track, a1f3f0678)
- **The benchmark:** 48 real (3,2,1/6) scalars at 2.5×10⁹ GeV and 96 real (8,2,−½) at 2.147×10¹² GeV.
- **Gauge-running effect alone:** the floor rises by +0.010 (1.74 TeV) and +0.013 (4 TeV).
- **With an EFT Higgs portal κ** (δβ_λ = 48κ²/32π²), at 1.74 TeV the floor rises by:

  | κ | 0.05 | 0.1 | 0.2 | 0.3 |
  |---|---|---|---|---|
  | rise | +0.031 | +0.066 | +0.150 | +0.231 |
- **Every effect raises the floor.** A measured **y′ below the base 2.5% edge therefore excludes μ₀ criticality whatever the portal sector**. *(Correction: Passes 12752–12757 had this sign wrong.)*
- **What a high y′ doesn't do:** a y′ above the floor does not confirm the model, because an unknown portal can raise the floor substantially.
- **Two-sided use (Pass 12762):** a measured y′ above the scalars-only floor measures the portal. At 1.74 TeV, y′ = 0.46, 0.50, 0.55 and 0.60 (± 0.017) imply κ ≈ 0.07, 0.12, 0.18 and 0.25 (1σ upper bounds 0.10, 0.15, 0.20, 0.27).

## Experimental status and reach
- **Excluded:** M_VL < 1.48 TeV (CMS Run 2, singlet T).
- **HL-LHC:** 5σ discovery to 1.44 TeV (CMS-PAS-FTR-22-002), i.e. mainly extending the exclusion.
- **FCC-hh:** single production (Han et al. 2302.14642) measures y′ to ±0.017 with ≤ 8% systematics for **M_VL ≈ 1.5–2.5 TeV, the decisive window**. Between 3 and 10 TeV only the partner's existence can be tested.
- **Quantum-gravity corollary:** asymptotic safety with a universal Yukawa anomalous dimension is incompatible with this completion (Passes 12752–12755).
