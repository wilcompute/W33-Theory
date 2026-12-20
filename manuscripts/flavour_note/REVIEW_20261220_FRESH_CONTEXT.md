# Hostile review of the flavour draft, 20 December 2026 (fresh-context reviewer)

Run as an independent Claude instance with no access to the authors' reasoning, on the prompt in `REVIEW_REQUEST.md`,
before the Pass 13022 edits. The reviewer modified nothing. Verdict: **major revision, bordering on reject.**
Responses are in [PASS13022_ROUND.md](../../analysis/PASS13022_ROUND.md).

## What held (re-derived independently)
- All four loop coefficients (−1/2, −3/8, +1/2, +1), from a from-scratch SO(10) Clifford construction, before reading our code.
- Symmetry of the 10-mediated light matrices. Caveat: this holds *before* mixing with the 45 partners. The third-family c_Q factor (real, a function of S) makes K·Y_D non-symmetric; this is minor.
- The universal-coupling cancellation in the two-loop θ̄ of 2109.01630 (T_F, T_H reduce to x²|W_ij|², real).
- Crossed U–Q diagrams: θ̄ ≤ 7e-12 even with misaligned M_Q = r_Q S + c_Q A, for c up to 30 and r_Q from 1/4 to 4.
- No one-loop M_U → M_D transfer; the first transfer is two-loop, ~1e-10 M_D.
- The m_μ/m_e assessment is fair (add the sign choice sp to the look-elsewhere count).

## F1 (major). Universality is unprotected, and x_D amplifies the problem
- The relative deviation δx_D/x_D is what enters, so cutoff corrections are enhanced by 1/x_D ≈ 80.
- S4 allows dimension-5 corrections with flavons. The arrow's flavon near 5e12/y GeV gives ε ≈ 2e-4/y, which sits at the limit.
- The first up partner at 1.75e17 GeV, above the 3e16 matching scale, was undisclosed. It puts flavons near the cutoff.
- The tolerance uses random O(1) loop functions, not the true F, G, H functions of 2109.01630.
- The reviewer asked for a concrete symmetry with charges.

## F2 (major). The significance is mostly Gatto–Sartori–Tonin
- The leave-one-out |V_us| = 0.2240 equals √(m_d/m_s) = 0.2236.
- Null with V_us within ±10% of √(m_d/m_s): 4% fit at χ² < 5 and 2% at χ² < 2, against 0.25–0.5% for the original null.
- With the three angles fixed, the phase alone has a chance of about 1%.
- The 819-texture calibration used only 20 data sets (95% CI 0.1–25%). The sp sign, the V_us branch and v′ are uncounted choices.

## F3 (major). Prior art, and the "vector" over-read
- i[a]× is the general imaginary part of a Hermitian 3×3 matrix. The real content is Re M_D = r(M_U + μ).
- Right-unitarity-triangle and real/imaginary-entry strong-CP papers: 0910.5127, 0904.3172, **1307.0710**.
- Universal seesaw with flavour in the partner masses (Davidson–Wali 1987, Koide–Fusaoka 1996, cited from memory and unchecked).
- The novelty of the universal-coupling θ̄ cancellation should be checked against 1803.08119, 2012.13416 and 2301.13405.

## Inconsistencies between the draft and the code
1. Eq. 1 says x²v′/M; the independent code uses 2x_U²v′/M for up quarks, plus the c_Q and c_T factors.
2. The fit assumes M_Q = M_U, while the θ̄ section scans M_Q/M_U.
3. The γ error is quoted three ways (±0.5, ±0.3/0.4 and ±1.8 in the falsification window).
4. The sp sign and M_U1 > M_match are undisclosed.
5. PASS13017 ("1e-13") and PASS13021 ("1e-2 too large") disagree on cutoff operators.

Ranked: F1 > F2 > F3 and the inconsistencies.
