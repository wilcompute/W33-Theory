# Pass 12745 (Claude track): real DESI DR2 covariance + Pantheon+ keep B′ at Δχ² ≈ −18; anchored B′ predicts LOWER growth; pre-inflation A; ternary FEC case

Scripts: `analysis/explore_pass12745_round.py` (main) and `analysis/explore_pass12745_floatwm.py` (ω_m profiled + growth) → `data/explore_pass12745_*.json`; tests: `tests/test_toe_pass12745.py` (5 pass).

Data (downloaded to the session scratchpad):
- DESI DR2 BAO mean and full covariance from CobayaSampler/bao_data. The means equal the values used in Pass 12744; only the covariance was approximated there.
- Pantheon+ (PantheonPlusSH0ES/DataRelease) with the full STAT+SYS covariance: 1580 SNe at z > 0.01 with calibrators removed, M marginalised analytically.

## 1. CMB-anchored fit with real data
- **Anchoring:** CAMB r_d, r_s*, z* and θ*, with the early ω_m fixed, and later profiled with a Planck prior of 0.1430 ± 0.0011 (CAMB rerun at each value).
- **ΛCDM:** h = 0.675, Ω_m = 0.314. χ²_BAO = 25.6 for 13 points and χ²_SN = 1387.5 for 1580 SNe.
- **Uncoupled thawing:** +1.2 to +12.8, i.e. worse than ΛCDM.
- **B′ (Δχ² vs ΛCDM):**

  | (λ, β, f) | BAO | SN | total |
  |---|---|---|---|
  | (0.9, 0.10, 0.5) | −16.9 | −1.4 | **−18.3** (ω_m profiled: −18.0) |
  | (0.9, 0.06, 0.8) | −16.7 | −1.3 | **−18.0** (ω_m profiled: −17.7) |
  | (0.5, 0.08, 0.5) | −14.7 | 0.0 | −14.6 |
  | (*, 0.10, 0.8), β²f = 0.008 | | | +18 to +56 |
- **Robustness:** the preference survives the real covariance, the supernovae and the ω_m profiling. The β²f ≲ 0.005 ceiling from Pass 12744 holds.
- **Caveat:** the CMB enters only through θ* and ω_m. A full CMB likelihood (lensing smoothing, ISW, n_s and ω_b freedom) could reduce the gain. For scale, DESI's own w₀w_a with CMB+DESI+Pantheon+ gains about −10.7.

## 2–3. Growth: anchored B′ predicts *suppressed* growth
These are the opposite signs from the Om-fixed CPL toy of Passes 12725–12743. Because early matter is fixed, the coupled component drains, so less matter clusters today.

- **Best point (0.9, 0.10, 0.5):**
  - σ8 ×0.990 and S8 = 0.818;
  - fσ8 lower by 3.0% (z = 0.3), 2.8% (0.5), 2.4% (0.7), 1.8% (0.9), 1.2% (1.2) and 0.3% (1.8);
  - C_L^φφ (L ≈ 150) ×0.963;
  - μ_eff − 1 = 0.003 (negligible) and Σ = 1.
- **Growth Δχ²:**

  | point | RSD | KiDS | DES Y6 | CMB lensing (assumed 1.01 ± 0.02) | net |
  |---|---|---|---|---|---|
  | best | −0.3 | −1.1 | −2.7 | +5.2 | **+1.2** |
  | (0.5, 0.08, 0.5) | −0.3 | −1.1 | −3.4 | +2.7 | **−2.1** |
- **S8 tension:** B′ eases it on its own.
- **Dated falsifier:** DESI Y5 / Euclid fσ8 about 2–3% *below* Planck-ΛCDM at z < 0.7, which is 5σ at 1% per bin, together with a CMB-lensing amplitude 2.5–3.5% low. Lensing already pulls against the strongest-coupled points.

## 4. Pre-inflation escape for A
- **Tuning:** 100% axion dark matter at f_a = μ0 needs θ_i = 0.992π, a tuning of 0.8%.
- **Inflation scale:** isocurvature then requires H_I < 2.2×10⁶ GeV (r ≈ 10⁻¹⁶).
- **Higgs inflection at μ0 (toy):** H_I ≈ 0.2 GeV, but it needs ε ≈ 5×10⁻³². There is no natural link.
- **Verdict:** A survives only at a cost of about 10⁻² in tuning plus very low-scale inflation.

## 5. Ternary FEC system case (stated assumptions: 6 pJ/bit, 30% driver share, 1.5 TB/s)
- **Power:** I/O ≈ 72 W, and 0.9 dB cuts launch power by 19%, saving about 4 W before the costlier non-binary decoder.
- **Alternative:** about 5.6% more rate at fixed power.
- **Verdict:** real but modest; a feature rather than a product.

## Status
- **B′:** a geometric ultralight ALP making up 50–80% of the dark matter with β = 0.06–0.10. It is preferred over ΛCDM by Δχ² ≈ −15 to −18 on CMB-anchored BAO + supernovae, with growth roughly neutral.
- **A:** 0.030–0.043 (post-inflation) or tuned pre-inflation.

Sources: CobayaSampler/bao_data (DESI DR2); PantheonPlusSH0ES/DataRelease; CAMB 2.0.5; DESI DR2 Lyα full-shape validation 2607.27411; DES Y6 2601.14559; KiDS-Legacy 2503.19441.
