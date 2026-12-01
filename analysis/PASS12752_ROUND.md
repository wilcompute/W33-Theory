# Pass 12752 (Claude track): asymptotic-safety Yukawa universality excludes the top-partner completion; y′ at FCC-hh; other-track scalars move the floor; FLM in the qutrit code; floor curve to 30 TeV

Scripts: `analysis/explore_pass12752_round.py`, `analysis/explore_pass12752_floorfit.py`, plus `explore_pass12749_floor.py` runs at 10/20/30 TeV → `data/explore_pass12752_*.json` and `data/explore_pass12749_floor_{10000,20000,30000}.json`. Tests: `tests/test_toe_pass12752.py` (4 pass). The note `NOTE_DRAFT_AS_vs_criticality.md` was updated with the no-go up front.

## 1. Asymptotic safety with gravity's Yukawa term: a no-go
- **The structure:** β_yt = y_t(G + 9/2 y_t² + 3y′²) and β_y′ = y′(G + 3y_t² + 9/2 y′²), with identical gauge parts G.
- **The consequence:** with a universal f_y (β ⊃ −f_y·y), a joint interacting fixed point requires **y′(M_Pl) = y_t(M_Pl)**.

| M_VL | y_t(M_Pl) = y′(M_Pl) | y′_low required | λ(M_Pl) |
|---|---|---|---|
| 1 TeV | 0.440 | 0.852 | −0.204 |
| 1.74 TeV | 0.439 | 0.831 | −0.195 |
| 10 TeV | 0.436 | 0.773 | −0.170 |
| 10⁶ GeV | 0.428 | 0.664 | −0.115 |
| 10⁸ GeV | 0.420 | 0.590 | −0.077 |

- **No solution:** λ* = −β_λ(λ=0)/f_λ is small and positive (+10⁻³/f_λ), so no M_VL satisfies the λ condition for any f_λ in {∞, 1, 0.3, 0.1}.
- **The alternative fails too:** the Gaussian fixed point y′(M_Pl) = 0 forces y′ ≡ 0.
- **Verdict: asymptotically safe gravity with a universal Yukawa anomalous dimension is incompatible with the quartic-zero top-partner completion.**
  - At least one of these holds: gravity is not asymptotically safe in this universal form, f_y is non-universal, or the completion is wrong.
  - This supersedes the λ-only comparison of Passes 12749–12751, which now applies only if f_y is non-universal or absent.

## 2. Can y′ be measured at FCC-hh?
- **Width:** Γ ≈ y′²M/16π, i.e. Γ/M ≈ 0.3%, below detector resolution. So y′ must come from single production, with σ ∝ κ² and κ ≈ y′v/(√2M) = 0.016–0.036.
- **Assumptions:** σ_single(κ = 0.1) = 10–100 fb (literature-level, flagged), 30 ab⁻¹, efficiency × BR of 1–5%.
- **Result:** statistics are ample, so δy′ = (y′/2)·δσ/σ is set by systematics: ±0.010 at 5% and ±0.020–0.028 at 10%.
- **Verdict:** the ±0.017 target needs single-production systematics (theory σ, PDFs, BR) of about 8% or better.

## 3. The other track's constituent scalars
- **Spectrum:** scalars at 8.8×10⁴, 7.5×10⁶, 1.2×10⁹, 7.6×10¹⁰ and (1.4–2.9)×10¹² GeV, and higher (from `toe_20261130_scalar_character_intermediate_thresholds.json`).
- **Portal shift:** Δλ = n κ_p²/(32π²) · ln(10¹²/M_S). The floor shifts by:
  - −0.008 to −0.05 for n = 12–78 and κ_p = 0.1 at 10⁹–10¹¹ GeV;
  - −0.035 to −0.05 for states at 10⁵–10⁷ GeV;
  - −0.07 to −0.44 for κ_p = 0.3.
- **Verdict:** the W33 scalar spectrum and its portal couplings must be fixed before the floor can be quoted at the ±0.02 level. The 88 TeV scalar is also an FCC-hh target.

## 4. FLM in the qutrit code
- **Set-up:** the [[5,1,3]]₃ tile with a random mixed bulk state σ, 6 trials.
- **Result:** S(2-leg) = 2 log₂3 = 3.1699 for every σ, and S(3-leg) − S(σ) = 3.1699 exactly.
- **Verdict:** the quantum-corrected Ryu–Takayanagi formula (FLM/JLMS) holds exactly, with the area counted in trits.

## 5. Falsifier curve to 30 TeV (80 MC samples per mass)

| M_VL | median y′_floor |
|---|---|
| 1.74 TeV | 0.420 |
| 3 TeV | 0.386 |
| 4.5 TeV | 0.365 |
| 6.5 TeV | 0.349 |
| 10 TeV | 0.321 |
| 20 TeV | 0.269 |
| 30 TeV | 0.266 |

- **Fits:**
  - median: y′ = 0.450 − 0.057 ln(M/TeV), with a negligible quadratic term;
  - lower 2.5%: 0.403 − 0.095 ln M;
  - upper 97.5%: 0.479 − 0.032 ln M.
- **The band widens fast:** 0.09–0.37 at 30 TeV. Above about 10 TeV the falsifier needs FCC-ee M_t to keep its force.

## Standing
- **Particle physics:** the falsifier curve combined with FCC-hh single production.
- **Quantum gravity:** this completion is incompatible with universal-Yukawa asymptotic safety.
- **Dependency:** the W33 scalar spectrum can shift the floor by 0.01–0.05.

Sources: Eichhorn–Held reviews (2212.07456); Shaposhnikov–Wetterich 0912.0208; FCC-hh single-T studies (EPJC s10052-021-09385-1; 2209.03333; 2401.00770); FLM 1307.2892; JLMS 1512.06431.
