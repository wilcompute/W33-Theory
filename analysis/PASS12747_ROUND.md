# Pass 12747 (Claude track): joint MCMC with lensing inside — B′ Δχ² −5.8, but plain w₀w_a −8.8 with fewer parameters; y′ floor falls with top-partner mass

Scripts: `analysis/explore_pass12747_joint.py` (one run per model) and `analysis/explore_pass12747_round.py` → `data/explore_pass12747_*.json`; tests: `tests/test_toe_pass12747.py` (4 pass).

## 1–3. Joint likelihood
- **Components:** Planck 2018 distance priors (R, ℓ_A, ω_b), DESI DR2 BAO (full covariance), Pantheon+ (STAT+SYS) and ACT DR6 + Planck lensing.
- **Lensing term:** a parabola fitted to the Pass 12746 act_dr6_lenslike amplitude scan, A₀ = 1.005 ± 0.020. Each sample's A comes from a Limber integral of the model's growth, calibrated to CAMB in ω_c (exponent −0.78).
- **Runs:** emcee with 32 walkers; 3000 steps for ΛCDM and w₀w_a, 7000 for B′.

| model | extra params | best χ² | Δχ² vs ΛCDM | parts (dist / BAO / SN / lens) | ΔAIC | convergence |
|---|---|---|---|---|---|---|
| ΛCDM | 0 | 1404.69 | 0 | 1.41 / 12.85 / 1388.94 / 1.48 | 0 | R̂ ≤ 1.02, n_eff 2439 |
| **w₀w_a** | 2 | 1395.92 | **−8.8** | 0.37 / 9.12 / 1386.42 / 0.01 | **+4.8** | R̂ ≤ 1.03, n_eff 1644 |
| B′ | 3 | 1398.92 | −5.8 | 0.13 / 9.62 / 1386.06 / 3.11 | −0.2 | τ ≤ 396, R̂ ≤ 1.15, n_eff 470 (marginal) |

- **w₀w_a validates the pipeline.** It gives w₀ = −0.85 ± 0.05 and w_a = −0.54 ± 0.19, matching DESI's DR2+CMB+Pantheon+ result (−0.84, −0.62).
- **B′ posterior** (7000 steps):
  - fβ = 0.039, with 95% range 0.006–0.061;
  - β²f < 0.011 (95%);
  - P(β > 0.02) = 0.95;
  - best point (f, β, λ) = (0.88, 0.052, 0.78).
  The best χ² is stable between the 3000- and 7000-step runs. The posterior widths are still marginally converged.
- **Verdict (the main result of the pass):** with lensing inside the fit, **B′ explains the DESI pull less well than a generic w₀w_a fluid, and with more parameters.** The difference comes almost entirely from lensing: B′'s growth suppression costs +3.1, while w₀w_a costs 0.0.
  - Uncoupled thawing quintessence is worse than ΛCDM (Passes 12744–12745), and coupling the dark matter buys back only Δχ² ≈ −6.
  - B′'s cosmology is therefore **not supported beyond ΛCDM** (ΔAIC ≈ 0). The DESI signal points to phantom-crossing dynamics that B′ does not produce.
- **Status change:** the B′ completion keeps its particle-physics role (dark dimension plus a mesogenesis share). Its coupled-dark-matter component goes from "preferred" to "allowed, not favoured", with fβ ≲ 0.06.

## 4. y′ floor against top-partner mass
- **Floor values:** the minimum y′ zeroing λ between 10¹¹ and 10¹³ GeV (central inputs) is:

  | M_VL | y′ floor |
  |---|---|
  | 1.74 TeV | 0.413 |
  | 2.1 TeV | 0.404 |
  | 2.5 TeV | 0.396 |
  | 3.0 TeV | 0.387 |
  | 4.0 TeV | 0.373 |
- **The floor falls** with partner mass, by about −0.048 per e-fold, and would reach the 0.35 falsifier near **6.5 TeV**. The falsifier is mass-dependent and should be quoted as y′_floor(M_VL).
- **Collider limits:** the implied mixing y′v/(√2 M) is 0.02–0.04, far below the κ = 0.5 benchmark of ATLAS's 2.1 TeV single-T limit. Pair production (about 1.5 TeV) is the binding limit, and 1.74 TeV remains allowed.

## 5. Native 3-level cell vs packing

| levels | bits/cell | bits per sense op (binary search) | noise margin |
|---|---|---|---|
| 2 | 1.000 | 1.00 | 1 |
| 3 | 1.585 | 0.79 | 1/2 |
| 4 | 2 | 1.00 | 1/3 |
| 8 | 3 | 1.00 | 1/7 |

- **Packing:** 5 trits per byte on binary cells loses only 0.9%.
- **Verdict:** native ternary cells pay off only where the SNR supports exactly 3 levels.

## Evidence and standing
- **Cosmology:** neither completion is preferred over ΛCDM. The best late-universe description is a w₀w_a fluid, which none of our completions produces.
- **Particle physics:** the programme's sharpest test remains the y′ floor, now mass-dependent: 0.41 at 1.74 TeV, falling to 0.37 at 4 TeV.

Sources: act_dr6_lenslike (LAMBDA); Chen–Huang–Wang 1808.05724; DESI DR2 (CobayaSampler); Pantheon+; ATLAS PRD 111, 012012 (single-T combination); 2412.01761 (VLQ review); CMS B2G-22-001.
