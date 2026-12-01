# Pass 12753 (Claude track): the AS no-go is robust (hypercharge, two loops); published FCC-hh numbers; the other track's portal is negligible; JLMS first law in the qutrit code

- **Script:** `analysis/explore_pass12753_round.py` → `data/explore_pass12753_round.json`.
- **Tests:** `tests/test_toe_pass12753.py` (4 pass).

## 1. Can a different hypercharge break the y′ = y_t lock?
- **Set-up:** the partner doublet has hypercharge Y_q and the singlet Y_q + ½. This changes the gauge part of β_y′ by −(3(Y_q² + (Y_q+½)²) − 17/12) g_Y² and the U(1) beta by 4[2Y_q² + (Y_q+½)²] − 2.

| Y_q | floor (1.74 TeV) | AS interacting fixed point |
|---|---|---|
| +1/6 (top-like) | 0.413 | y′_low = 0.831, y′(M_Pl) = y_t(M_Pl) = 0.439, λ(M_Pl) = −0.195 |
| 0, −1/12, −1/4, −5/12 | 0.408–0.410 | none: γ′ − γ_t > 0 for every y′, so y′ flows to the Gaussian point (0) |
| +7/6 | 0.535 | none in range |

- **Verdict: no hypercharge rescues the completion.**
  - Smaller gauge charges remove the interacting fixed point, so y′ → 0.
  - Larger ones force y′(M_Pl) > y_t(M_Pl), which is worse.
  - Under universal-Yukawa asymptotic safety, a non-zero partner Yukawa at M_Pl is always ≥ y_t(M_Pl) ≈ 0.44. That drives the quartic deeply negative.
- **Correction:** an earlier back-of-envelope sign estimate suggesting a rescue at small Y_q was wrong; the numerics above supersede it.

## 2. Two-loop robustness
- The full two-loop condition β_yt/y_t = β_y′/y′ gives y′_low = 0.83087, against 0.83087 for the one-loop lock y′ = y_t. The no-go holds at two loops.

## 3. The other track's portal
- **What it is:** the other track's E6 × SO(10) constituent data contain only a *gauge-induced* portal running, β ≈ 2.11 g⁴/16π². That gives κ_p ≈ 0.02 over five decades.
- **Effect:** a floor shift of about −0.001, which is negligible. Only a tree-level Higgs portal of order 0.1 or more on the sub-μ0 scalars would matter, at −0.01 to −0.05 (Pass 12752).

## 4. JLMS (entanglement first law) in the qutrit code
- **Set-up:** the [[5,1,3]]₃ tile, a full-rank random bulk σ₀, and 5 random traceless perturbations.
- **Result:** δ⟨K_A⟩ for a 3-leg boundary region equals δ⟨K_bulk⟩ to every printed digit (e.g. −6.822167 = −6.822167).
- **Interpretation:** the boundary modular Hamiltonian is the bulk one plus a constant area operator. Together with the exact FLM check of Pass 12752, the code's linearised "Einstein equation" (the entanglement first law) holds with 1/4G = ln 3 per cut bond.

## 5. y′ at FCC-hh with published numbers
- **Source:** Han et al., arXiv:2302.14642: qg → q′Tb̄ with T → tZ(νν̄) at 100 TeV and sin θ_L = 0.1 gives 21.36 fb at 1.5 TeV and 1.96 fb at 2.5 TeV. Cut efficiency is 1.35%, with 30 ab⁻¹.
- **Scaling:** by (sin θ_L/0.1)², with sin θ_L = y′v/(√2M) on the falsifier curve.

| M | sin θ_L | tZ(νν) alone: δy′ (5% / 8% syst) | all channels (×20): δy′ (5% / 8%) |
|---|---|---|---|
| 1.74 TeV | 0.042 | 0.013 / 0.018 | 0.011 / 0.017 |
| 2.0 TeV | 0.036 | 0.016 / 0.020 | 0.011 / 0.017 |
| 2.5 TeV | 0.028 | 0.027 / 0.030 | 0.012 / 0.017 |
| 3.0 TeV | 0.022 | 0.048 / 0.049 | 0.014 / 0.019 |

- **Verdict:** the ±0.017 target is reachable to about 2 TeV in the tZ(νν̄) channel alone, and to about 3 TeV if all T decay channels combine (assuming the table includes the ~5% branching fraction), with systematics of 8% or better.
- **Caveat:** the EPJC singlet-T paper (s10052-021-09385-1) was behind a login and could not be read.

## Standing
- **Two routes to y′ remain.**
  - The asymptotic-safety comparison is closed: universal-Yukawa asymptotic safety is excluded for this completion, robustly in hypercharge and loop order.
  - The y′-measurement route stays open for M_VL ≲ 2–3 TeV at FCC-hh.
- **The qutrit code reproduces the holographic quartet.** RT, FLM and JLMS all hold exactly, with trit-valued area, and the code has an erasure threshold of 23%.
