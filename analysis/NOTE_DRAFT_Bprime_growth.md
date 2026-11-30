# A partially coupled ultralight dark-matter component: CMB-anchored fits to DESI DR2 + Pantheon+, and a prediction of suppressed growth

*Draft note (Claude track, Passes 12744–12746). The analysis code is in `analysis/explore_pass1274{4,5,6}_*.py`, and the numbers are reproducible from the public data listed in §6.*

> **Update (Pass 12747), read first.** In a joint MCMC with the lensing likelihood inside every step (distance priors + DESI DR2 + Pantheon+ + ACT DR6/Planck lensing), B′ improves on ΛCDM by Δχ² = −5.8 with 3 parameters (ΔAIC ≈ 0). A plain w₀w_a fluid improves by −8.8 with 2 parameters (ΔAIC +4.8). The model therefore does **not** explain the DESI signal better than generic dynamical dark energy. Its value is as a definite, falsifiable alternative with a growth-suppression signature. This should be stated up front if the note is circulated.

## Abstract
- **The model:** a fraction f of the dark matter has a mass that depends on a thawing quintessence field φ, m ∝ e^{βφ/M_Pl}. The rest is uncoupled. The quintessence potential is V ∝ e^{−λφ/M_Pl}.
- **The fit:** with early ω_m fixed, CMB-anchored DESI DR2 BAO (full covariance) + Pantheon+ (full STAT+SYS) improve on ΛCDM by Δχ² ≈ −18 at (f, β, λ) ≈ (0.5, 0.10, 0.9). With ω_b, ω_c and h free under the Planck 2018 distance priors (MCMC), the gain is **Δχ² = −8.0** for 3 extra parameters.
- **The CMB-lensing cost:** the coupled component drains during matter domination, so clustering today is suppressed. Including the ACT DR6 + Planck PR4 lensing likelihood costs +1.4 to +6.6. The net preference is **Δχ² ≈ −5**: ΔAIC +2 (slightly favouring B′), ΔBIC −14 (against), Laplace ln B ≈ +2.7. This is a hint, not a detection.
- **The selection rule:** points with β²f ≳ 0.008 fail catastrophically, because the CMB-anchored early matter density is incompatible with the late expansion. A CPL compression of the same model hides this and points to fβ ≈ 0.1. The full treatment prefers **fβ ≈ 0.03–0.06 with β²f ≲ 0.005**.
- **The prediction:** relative to Planck-ΛCDM, **fσ8 is 2–3% low at z < 0.7**, falling to about 1% at z ≈ 1.2. The CMB-lensing amplitude is 1.5–3.5% low and S8 ≈ 0.81–0.82. Gravitational slip is zero and μ_eff − 1 ≈ 0.003.

## 1. Model
- **Field equation:** φ'' + (3 + H'/H)φ' = −(V_φ + βρ₁)/H², with ρ₁ ∝ a⁻³e^{βφ}, starting from φ = φ' = 0 at z ≈ 1500.
- **Coupled component:** a geometric ultralight ALP (decay constant f_a(φ), φ-independent confining scale), so the mass coupling is radiatively stable. The allowed masses are roughly 3×10⁻¹⁹–6×10⁻¹³ eV and 2×10⁻¹¹–2×10⁻² eV, between dwarf-galaxy heating, black-hole superradiance and the naturalness ceiling. Its wave scale is far below the scales relevant here.
- **Mechanism:** fixing the early density means today's coupled density is lower by e^{βΔφ}. That lowers Ω_m h² at late times, which DESI prefers, without needing phantom crossing. The same drain suppresses growth.

## 2. Data and method
- **CMB anchoring:** CAMB 2.0.5 r_d, r_s*, z* and θ* (ω_b = 0.02237, ω_c,early = 0.1200, mν = 0.06 eV). In the grid analysis, h and Ω_m(today) are solved so that the early ω_m and θ* are reproduced exactly. Profiling ω_m with a Planck prior (0.1430 ± 0.0011, CAMB rerun at each value) changes Δχ² by less than 0.3.
- **BAO:** DESI DR2, mean and covariance from CobayaSampler/bao_data.
- **SNe:** Pantheon+ at z > 0.01 with calibrators excluded and M marginalised analytically.
- **Lensing:** act_dr6_lenslike v1.2 (actplanck_baseline). The ΛCDM C_L^κκ comes from CAMB and the B′ spectrum is that times a Limber ratio R(L) from the coupled growth.
- **MCMC cross-check:** emcee on Planck 2018 distance priors (R, ℓ_A, ω_b) + DESI + Pantheon+; see §4.

## 3. Results (grid, CMB-anchored)

| (λ, β, f) | fβ | β²f | Δχ² BAO | Δχ² SN | Δχ² lensing | total |
|---|---|---|---|---|---|---|
| (0.9, 0.10, 0.5) | 0.050 | 0.0050 | −16.9 | −1.4 | +6.6 | −11.7 |
| (0.9, 0.06, 0.8) | 0.048 | 0.0029 | −16.7 | −1.3 | +5.9 | −12.1 |
| (0.5, 0.08, 0.5) | 0.040 | 0.0032 | −14.7 | 0.0 | +3.3 | −11.3 |
| (0.5, 0.06, 0.5) | 0.030 | 0.0018 | −10.0 | −0.7 | +1.4 | −9.3 |
| (0.9, 0.10, 0.8) | 0.080 | 0.0080 | +32.8 | +0.6 | — | excluded |
| uncoupled thawing (λ = 0.5–0.9) | 0 | 0 | +2.6 to +10.7 | −1.4 to +2.1 | — | worse than ΛCDM |

**Growth at (0.9, 0.10, 0.5):**
- fσ8/fσ8_ΛCDM = 0.970 (z = 0.3), 0.972 (0.5), 0.977 (0.7), 0.982 (0.9), 0.989 (1.2), 0.993 (1.5).
- σ8 ×0.990 and S8 = 0.818.
- In the RSD compilation, KiDS-Legacy and DES Y6 (wCDM S8) the growth Δχ² is −0.3, −1.1 and −2.7 respectively.

## 4. MCMC (distance priors)
- **Set-up:** emcee with 24 walkers × 1100 steps, the first third discarded. ω_b, ω_c and v0 are free under the Planck 2018 distance priors (R, ℓ_A, ω_b with their correlation), together with DESI DR2 and Pantheon+. The priors are f ∈ [0.2, 1], β ∈ [0, 0.3] and λ ∈ [0, 2].
- **ΛCDM:** best χ² = 1402.9 (distance priors 2.0, BAO 11.7, SN 1389.3).
- **B′:** best χ² = 1394.9 (distance priors 0.0, BAO 8.9, SN 1386.1), i.e. **Δχ² = −8.0** for 3 extra parameters.
- **Posterior:** fβ = [0.011, 0.062] (95%), β²f < 0.0069 (95%), P(β > 0.02) = 0.96, f = 0.68 ± 0.22, λ = 0.72 ± 0.23.
- **Model comparison:** ΔAIC = +2.0 in favour of B′ and ΔBIC = −14 against it. The Laplace evidence is ln B ≈ +2.7, which is rough because the posterior is degenerate.
- **Comparison with the grid:** freeing ω_c lets ΛCDM absorb part of the DESI preference, so the fixed-anchoring grid overstates the gain (−18 → −8). With the lensing cost at the posterior mean (fβ ≈ 0.045, about +3), **the net preference is Δχ² ≈ −5**, a 2σ-level hint and not evidence.

## 5. Falsification
- **The test:** DESI full-shape fσ8 (Y3/Y5) and Euclid. At 1% per Δz ≈ 0.2 bin the predicted −3% to −1% pattern is a 3–5σ effect.
- **What would kill the model:** fσ8 consistent with Planck-ΛCDM to better than 1% at z < 0.7, *or* a CMB-lensing amplitude at 1.00 ± 0.01. Either excludes the preferred region.
- **What would kill the late-time expansion signal:** if it fades in DESI DR3, the model reduces to ΛCDM (β → 0).

## 6. Caveats
1. **CMB treatment:** only θ*, ω_m and the lensing likelihood are used. The full CMB TT/TE/EE response (ISW, lensing smoothing of the acoustic peaks) is not computed, because no public Boltzmann code ships this coupling.
2. **Growth:** linear, scale-independent and sub-horizon. The lensing ratio uses Limber with a crude spectral shape (the ratio is insensitive to it at the 0.1% level across L = 40–763).
3. **Model structure:** the coupled fraction f, its mass window and the quintessence slope are phenomenological. The model has 3 parameters beyond ΛCDM.

## References and data
- DESI DR2 BAO (PRD 112, 083514; CobayaSampler/bao_data).
- Pantheon+ (Scolnic et al. 2022; PantheonPlusSH0ES/DataRelease).
- ACT DR6 lensing (act_dr6_lenslike, LAMBDA).
- Planck 2018 distance priors: Chen, Huang & Wang 1808.05724.
- KiDS-Legacy 2503.19441.
- DES Y6 2601.14559.
- Amendola, PRD 62 (2000) 043511 (coupled quintessence).
- Superradiance: 1510.07633, 2406.10337.
- CAMB (Lewis, Challinor, Lasenby 2000).
