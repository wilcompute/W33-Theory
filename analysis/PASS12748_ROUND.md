# Pass 12748 (Claude track): B′ makes a DESI-shaped apparent phantom crossing but at half amplitude; the flipped sign does not help; y′ floor band vs mass; collider reach; ternary codes

Scripts: `analysis/explore_pass12748_round.py`, `analysis/explore_pass12748_floor.py`, plus a signed-β model (`Bsigned`) added to `analysis/explore_pass12747_joint.py` → `data/explore_pass12748_*.json`, `data/explore_pass12747_joint_Bsigned.json`; tests: `tests/test_toe_pass12748.py` (4 pass).

## 1. Phantom crossing
- **Apparent w:** w_app(z), computed from ρ_app = 3H² − ρ_b − ρ_c,0 a⁻³ − ρ_r:

  | model | z = 0 | 0.5 | 1.0 | 2.0 | DESI-like crossing |
  |---|---|---|---|---|---|
  | w₀w_a best | −0.857 | −1.026 | −1.111 | −1.197 | yes |
  | **B′ best (β > 0)** | −0.921 | −0.978 | −1.014 | −1.069 | **yes (crosses at z ≈ 0.8)** |
  | coupled β < 0 (three cases) | −0.82 to −0.93 | | | −0.16 to −0.82 | no |
  | f = 0.8, β = 0.10, λ = 0.3 | −0.993 | | | −0.955 | marginal |
- **B′ gets the shape right.** Energy flows from dark matter to the field, so an observer who assumes a⁻³ dark matter sees phantom dark energy at high z and quintessence today.
- **But only half the amplitude.** Reaching the w₀w_a amplitude needs a larger β²f, which is excluded by CMB anchoring (Pass 12744) and by lensing (Pass 12747). That is the whole reason w₀w_a beats B′.
- **NEC:** a canonical, minimally coupled field cannot truly cross −1. Crossing needs an interaction (apparent crossing), a ghost, or modified gravity, so two-field quintessence gives nothing new.

## 2. Flipped coupling sign (β ∈ [−0.3, 0.3], joint likelihood with lensing, 5000 steps)
- **Best fit:** χ² = 1399.09 at β = +0.075 (f = 0.58, λ = 0.77), the same as B′ (1398.92).
- **β < 0 branch:** it carries P = 0.27 of the posterior, all near ΛCDM, and it never crosses.
- **Convergence:** poor for the widths (R̂ up to 1.73, a bimodal posterior), but the best-fit conclusion is unambiguous.
- **Verdict:** energy flowing *into* dark matter does not help, because it produces quintessence-like w_app.

## 3. Collider reach in the (M_VL, y′) plane (literature-level)
- **Reach:** HL-LHC pair production reaches about 1.9–2.3 TeV; FCC-hh pair production about 8–11 TeV (single production 15–20 TeV at large couplings).
- **Couplings at the floor:** the mixing is κ = 0.041 (1.74 TeV) to 0.016 (4 TeV), and the shift in the top–Higgs coupling, Δκ_t ≈ −κ²/2, is about −8×10⁻⁴ to −1×10⁻⁴. That is far below foreseeable precision.
- **Verdict:** HL-LHC tests the partner only up to about 2.3 TeV. FCC-hh covers the full range past the 6.5 TeV point where the floor meets 0.35. y′ itself is hard to measure; the testable statement is "a partner below about 6.5 TeV" plus a y′ inferred from the width or single production at FCC-hh.

## 4. y′ floor band (24 MC samples per mass: M_t ± 0.26, α_s ± 0.0009, threshold ± 10%)

| M_VL | median | 95% |
|---|---|---|
| 1.74 TeV | 0.397 | 0.346–0.454 |
| 2.5 TeV | 0.405 | 0.348–0.444 |
| 4 TeV | 0.379 | 0.307–0.424 |
| 6 TeV | 0.344 | 0.265–0.400 |
| 8 TeV | 0.331 | 0.223–0.383 |

- **Consistency:** the 1.74 TeV band reproduces the original 0.40 (0.35–0.47).
- **Heavier partners:** above about 6 TeV the median floor falls below the old falsifier. The falsifier must be read off this curve at the measured partner mass.
- **Noise:** with only 24 samples per mass, the 2.5 TeV median sits above the 1.74 TeV one, so the band edges are about ±0.01.

## 5. Ternary codes
- **Density:** the ternary Golay [11,6,5]₃ code is perfect and dense, at 1.16 cells per bit against 1.48–2.14 for binary t = 2 codes.
- **Reliability:** at equal swing and noise, a 3-level cell errs 80–2000× more often (p_b = 10⁻³ to 10⁻⁵). Failure per bit is then 10⁻³ to 10⁻⁴, against 10⁻¹⁰ to 10⁻¹³ for binary BCH.
- **Verdict:** ternary codes help only on channels that are natively ternary at adequate SNR. That is the same window as before.

## Standing
- **B′'s coupled sector:** a physically sensible, but under-powered, mechanism for the DESI shape.
- **The programme's sharpest test:** a top partner below about 6.5 TeV with y′ above the floor band, decided at FCC-hh, with an HL-LHC window to about 2.3 TeV.

Sources: Snowmass VLQ single-production white paper 2209.03333; 2006.09112; 2401.00770; EPJC s10052-021-09385-1; ATLAS PRD 111 012012; act_dr6_lenslike; DESI DR2; Pantheon+; Chen–Huang–Wang 1808.05724.
