# Pass 12746 (Claude track): real ACT DR6 lensing, distance-prior MCMC, outside note, BitNet energy — B′ drops from Δχ² −18 to a ~−5 hint

Scripts: `analysis/explore_pass12746_lensing.py`, `analysis/explore_pass12746_mcmc.py`, `analysis/explore_pass12746_ternary.py` → `data/explore_pass12746_*.json`; tests: `tests/test_toe_pass12746.py` (3 pass). Note for cosmologists: `analysis/NOTE_DRAFT_Bprime_growth.md`.

## 1. Real CMB-lensing likelihood (ACT DR6 + Planck PR4, act_dr6_lenslike v1.2, actplanck_baseline; data from NASA LAMBDA)
- **Baseline:** ΛCDM (CAMB at the anchored point) gives χ² = 19.9 for 19 bandpowers. An amplitude scan gives Δχ² of +15.3, +7.6, +2.5, 0, +0.2 and +3.1 for A = 0.94, 0.96, 0.98, 1.00, 1.02 and 1.04.
- **B′:** C_L^κκ ×0.961–0.987, with an almost flat L-dependence.

| point | Δχ² lensing | Δχ² BAO+SN | net |
|---|---|---|---|
| (0.9, 0.10, 0.5) | +6.6 | −18.3 | **−11.7** |
| (0.9, 0.06, 0.8) | +5.9 | −18.0 | **−12.1** |
| (0.5, 0.08, 0.5) | +3.3 | −14.6 | **−11.3** |
| (0.5, 0.06, 0.5) | +1.4 | −10.7 | **−9.3** |
- **Bug fixed during the pass:** CAMB with `raw_cl=True` returns raw C^φφ. The first run passed C^κκ about 10⁸× too small, which gave Δχ² ≡ 0. Sanity checks against the likelihood's fiducial spectra now pass.

## 2 + 4. Planck 2018 distance priors and MCMC (emcee)
- **Likelihood:** (R, ℓ_A, ω_b) from Chen–Huang–Wang with their correlations, plus DESI DR2 and Pantheon+.
- **Parametrisation:** early densities directly, with radiation in the field ODE. One likelihood call takes 2–6 ms.
- **Sound horizons:** fitting formulae calibrated to CAMB (r_d ×0.943, r_s* ×0.967).
- **ΛCDM** (ω_b, ω_c, v0 free): best χ² = 1402.9 (distance priors 2.0, BAO 11.7, SN 1389.3). ω_c = 0.1186 ± 0.0007, h ≈ 0.684.
- **B′** (+ f, β, λ): best χ² = 1394.9, so **Δχ² = −8.0**.
- **Posterior:**
  - fβ in [0.011, 0.062] (95%);
  - β²f < 0.0069 (95%);
  - f = 0.68 ± 0.22, β = 0.066 ± 0.035, λ = 0.72 ± 0.23;
  - P(β > 0.02) = 0.96.
- **Model comparison:** ΔAIC = +2.0 (slightly favours B′), ΔBIC = −14 (against), Laplace ln B ≈ +2.7 (rough).
- **What changed:** freeing ω_c lets ΛCDM absorb much of the DESI pull. The fixed-anchoring grid of Passes 12744–12745 overstated the gain (−18). The window found there (fβ 0.03–0.06, β²f ≲ 0.005) is confirmed by the posterior.
- **Net with lensing** (about +3 at the posterior mean): **Δχ² ≈ −5**, a 2σ-level hint. For comparison, DESI's own w₀w_a gain is about −10.7 with 2 parameters.

## 3. Note for outside cosmologists
- **Contents:** `analysis/NOTE_DRAFT_Bprime_growth.md` covers the model, data, the grid with lensing, the MCMC, the dated prediction (fσ8 2–3% low at z < 0.7, lensing 1.5–3.5% low) and the caveats.
- **Status:** not submitted.

## 5. Ternary-weight hardware (BitNet b1.58)
- **Energy per MAC** in memory-bound decode, scaled from the 45 nm figures:

  | scheme | HBM3 | SRAM-resident |
  |---|---|---|
  | ternary | 6.26 pJ | 0.26 pJ |
  | INT4 | 15.7 pJ | 0.66 pJ |
  | INT8 | 31.3 pJ | 1.32 pJ |
  | FP16 | 63 pJ | 3.0 pJ |
- **Where the gain comes from:** ternary's ×2.5 over INT4 is entirely weight traffic (1.6-bit packing in *binary* memory). The multiplier-free MAC is 0.4% of the energy.
- **Scale check:** a 2B-parameter ternary model moves about 16 mJ of weights per token on LPDDR5.
- **Verdict:** the ternary win in AI is density, and it is real (×2.5), as found in Passes 12741–12744. Ternary *logic* is irrelevant there.

## Status
- **B′:** still the leading completion. Its cosmological support is now a Δχ² ≈ −5 to −8 hint, with a sharp dated growth prediction.
- **A:** 0.030–0.043, or tuned pre-inflation.

Sources: act_dr6_lenslike / ACT DR6 (LAMBDA); Chen–Huang–Wang 1808.05724; DESI DR2 (CobayaSampler/bao_data); Pantheon+; BitNet b1.58 2B4T 2504.12285; bitnet.cpp 2410.16144; Horowitz ISSCC 2014 energy table.
