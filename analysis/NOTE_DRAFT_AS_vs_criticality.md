# Distinguishing an asymptotic-safety boundary condition from "criticality at μ₀" with a measurable top-partner Yukawa

*Draft note (Claude track, Passes 12747–12751). Code: `analysis/explore_pass1274{7,9}_*.py`, `analysis/explore_pass12750_asfloor.py`, `analysis/explore_pass12750_ascombine.py`. Not submitted.*

> **Update (Pass 12752), read first.**
> - **What the fixed point requires:** suppose gravity's Yukawa anomalous dimension f_y is *universal*, as in the standard asymptotic-safety picture. Then the joint interacting fixed point of y_t and y′ requires y′(M_Pl) = y_t(M_Pl), because their beta functions differ only by the exchange 9/2 ↔ 3 and share the gauge terms.
> - **Why that fails:** it needs a low-energy y′ of 0.59–0.85, which drives λ(M_Pl) to between −0.08 and −0.20, so no λ* boundary condition can be met. The Gaussian alternative, y′ → 0, removes the partner Yukawa.
> - **Conclusion: asymptotic safety with a universal Yukawa term is incompatible with this top-partner completion.** The λ-only comparison below applies only if f_y is non-universal or absent.
>
> **Robustness (Passes 12753–12754).**
> - **Partner hypercharge:** giving the partner smaller gauge charges removes the interacting fixed point (y′ → 0). Larger charges give y′/y_t = 1.07–2.11 at the fixed point, which is worse.
> - **Loop order:** the two-loop condition reproduces the one-loop lock to 10⁻⁷.
> - **Portal-scalar rescue fails.** A Higgs-portal sector can restore λ(M_Pl) = 0 only with nκ² ≈ 2–4, and λ still dips to −0.05 … −0.16 at 10⁹–10¹¹ GeV, so the vacuum is unstable.
>
> **Measuring y′ (published cross-sections; Han et al., arXiv:2302.14642).** The partner width is Γ/M ≈ 0.3%, so y′ must come from single production. With 30 ab⁻¹ at 100 TeV and ≤ 8% systematics:
> - y′ can be measured to ±0.017 only for M_VL ≲ 2.5 TeV, combining all channels;
> - for 3–10 TeV, only the existence of the partner can be tested.

## Summary
- **Setting:** the SM plus one vector-like top partner T of mass M_VL with Yukawa y′. Two-loop SM running up to M_VL, matching at M_VL, then one-loop running with the vector-like quark (cross-checked at two loops with PyR@TE, a shift of 0.002 in y′).
- **Criticality at μ₀:** require the Higgs quartic to *touch* zero, λ = β_λ = 0 (a multiple-point-type tangency), somewhere in 10¹¹–10¹³ GeV. This fixes a floor y′_floor(M_VL) = 0.447 − 0.054 ln(M_VL/TeV) (median; 95% band in §3).
- **Asymptotic safety:** a Shaposhnikov–Wetterich-type boundary condition λ(M_Pl) = 0 instead fixes y′_AS(M_VL), which is **0.05–0.06 higher**. For example, y′_AS = 0.464 against y′_floor = 0.413 at M_VL = 1.74 TeV. In this case λ dips to about −0.006 at intermediate scales and β_λ(M_Pl) ≈ +9×10⁻⁴.
- **Measurability:** the gap is stable under input variations, because both predictions shift together. Separating the hypotheses at 3σ requires FCC-ee-era inputs (M_t ± 0.04 GeV, α_s ± 0.0002) *and* y′ measured to about ±0.017. With today's inputs no y′ precision suffices: the prediction uncertainty alone is ±0.025–0.04.

## 1. Set-up
- **Inputs:** M_t = 172.80 ± 0.26 GeV (toponium-corrected pole mass), α_s(M_Z) = 0.1180 ± 0.0009, M_H = 125.20 GeV.
- **Threshold at M_VL:** δλ = (5/6)·3y′⁴/16π² − z_f·2λ·3y′²/(3·16π²), with z_f = 1 ± 10% (today) or ± 3% (FCC-ee).
- **Floor definition:** the minimum y′ for which λ reaches zero between 10¹¹ and 10¹³ GeV. Numerically this is a tangency, λ_min = 0 with β_λ = 0.
- **AS condition:** λ(M_Pl = 2.435×10¹⁸ GeV) = 0.

## 2. Results (central inputs)

| M_VL | y′_floor | y′_AS | β_λ(M_Pl) at y′_AS | min λ below M_Pl |
|---|---|---|---|---|
| 1.74 TeV | 0.413 | 0.464 | +9.1×10⁻⁴ | −0.0062 |
| 3 TeV | 0.387 | 0.442 | +8.8×10⁻⁴ | −0.0058 |
| 4 TeV | 0.373 | 0.431 | +8.7×10⁻⁴ | −0.0056 |
| 10 TeV | — | 0.395 | +8.3×10⁻⁴ | — |
| 100 TeV | — | 0.300 | +7.5×10⁻⁴ | — |

**The multiple-point principle does not fix M_VL.** Tangency at μ₀ holds along the whole floor curve. Tangency at M_Pl (λ = β_λ = 0 there) never occurs for M_VL between 1.7 TeV and 1000 TeV, because β_λ(M_Pl) stays positive.

## 3. Uncertainties and discrimination (40 shared Monte Carlo draws per point)

| M_VL | inputs | y′_floor | y′_AS | gap | y′ precision for 3σ |
|---|---|---|---|---|---|
| 1.74 TeV | today | 0.417 ± 0.025 | 0.467 ± 0.018 | 0.050 ± 0.008 | not achievable |
| 1.74 TeV | FCC-ee | 0.413 ± 0.005 | 0.464 ± 0.004 | 0.051 ± 0.002 | ±0.016 |
| 4 TeV | today | 0.371 ± 0.041 | 0.432 ± 0.023 | 0.061 ± 0.018 | not achievable |
| 4 TeV | FCC-ee | 0.372 ± 0.008 | 0.431 ± 0.005 | 0.059 ± 0.003 | ±0.018 |

**Falsifier curve for criticality (80 draws per mass):**
- median y′_floor = 0.447 − 0.054 ln(M/TeV);
- lower 2.5% edge 0.401 − 0.092 ln M;
- upper 97.5% edge 0.477 − 0.029 ln M.

## 4. Experimental access
- **Pair production:** HL-LHC reaches M_VL ≈ 2–2.3 TeV and FCC-hh about 8–11 TeV (literature-level).
- **The hard part is y′ itself.** The implied mixing κ ≈ y′v/(√2 M) is 0.02–0.04, and the top–Higgs coupling shift −κ²/2 is 10⁻⁴–10⁻³.
- **Realistic handles:** the partner's total width and single-production rate at FCC-hh, normalised to pair production.
- **Open question for experts:** whether ±0.017 on y′ is achievable at FCC-hh for M_VL ≲ 4 TeV is the key question this note poses.

## 5. Caveats
1. **Running order:** the vector-like sector is run at one loop above M_VL; the two-loop cross-check shifts y′ by about 0.002.
2. **Gravity's contribution is idealised:** the AS condition is implemented only as λ(M_Pl) = 0. Gravity's anomalous dimensions, f_λ and f_y, are not included and would shift y′_AS. The gap therefore indicates the size of the effect, not a precision prediction of any particular AS model.
3. **Model scope:** a single singlet top partner. Other representations change the coefficients but not the logic.

## References
- Shaposhnikov & Wetterich, PLB 683 (2010) 196 [0912.0208].
- Eichhorn & Held reviews on asymptotic safety with matter, e.g. 2212.07456.
- Froggatt & Nielsen, PLB 368 (1996) 96 (multiple-point principle).
- ATLAS, PRD 111 (2025) 012012 (single-T combination).
- VLQ reach studies 2209.03333 and 2006.09112.
