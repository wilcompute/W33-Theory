# Pass 12737: the "flux = Koide ratio" rule. The 10⁻⁵ residual cannot be identified (2 of 12 natural forms fit within 20%). A no-go theorem: no invariant of the ring gives Φ = Q at an extremum. Applied to neutrinos the rule gives a zero-parameter prediction, normal ordering with Σ = 70.5 ± 0.5 meV (above DESI ΛCDM's 64 meV, allowed in w₀w_a), distinct from Koide-2/3's 59.3 meV. m_μ is predicted from m_e and m_τ to 0.4σ. A note draft is written.

Claude track. **Not a theory of everything.**
- Script: `explore_pass12737_round.py`.
- Note: `NOTE_DRAFT_lepton_triangle.md`.
- Tests: `tests/test_toe_pass12737.py`, 4 tests passing.
- Page: version 15.

## (1) The 10⁻⁵ residual
- **The miss:** (B² = 2, δ = 2/9) predicts m_e/m_μ low by **9.83×10⁻⁶**.
- **Catalogue of 12 natural small corrections** (ratio to the residual):
  - (α/π)·m_e/m_μ: **1.14**;
  - (α/π)²π²/6: **0.90**;
  - (α/π)²: 0.55;
  - (α/π)² ln(m_μ/m_e): 2.9;
  - α/(4π)·m_e/m_μ: 0.29;
  - weak and hadronic terms: ≤ 0.01.
- **Two of 12 land within 20%, which is what chance gives, so the residual cannot be identified from its size.** A real identification needs a model that computes the coefficient.

## (2) No-go: Φ = Q cannot come from the ring alone
- **Scan:** over Φ ∈ [0, 2π] at B² = 2, tr H² is constant. tr H³, tr H⁴ and det H are stationary only at **Φ = π**. log|det H| also has singular points at the zero modes (π/4 and 7π/4).
- **The theorem:** every gauge-invariant function of H depends on Φ only through cos Φ, so its extrema lie at 0 or π.
- **Consequence:** **Φ = Q = 2/3 needs an explicit flux action,** such as S = Φ²/2 − QΦ (the Koide ratio acting as a background charge for the flux) or a tuned Chern–Simons level. This is a concrete requirement on any mechanism.

## (3) Active neutrinos under the single rule (zero free parameters)
- **Method:** solve for A and Q (δ = Q/3, B² = 6Q − 2) to match Δm²₂₁/Δm²₃₁ (JUNO 2025 and NuFIT 6.1). We tried all orderings, permutations and single sign flips.
- **The unique solution:** normal ordering, Q = 0.395, **m = (7.88, 11.70, 50.90) meV, Σ = 70.5 ± 0.5 meV, m_β = 11.8 meV, m_ββ = 0.7–10.0 meV**.
- **Against data:** it is **disfavoured by DESI DR2 + CMB in ΛCDM** (Σ < 64 meV at 95%) and allowed in w₀w_aCDM (Σ < 163 meV). The DESI data itself prefers the w₀w_a model.
- **It is distinct from Koide Q = 2/3 for neutrinos** (Σ = 59.3 meV): the rule does not give Q = 2/3 for neutrinos. Cosmology at σ(Σ) ≲ 5 meV separates the two. Today's 64 meV ΛCDM bound already leans against the rule.
- **Double beta decay:** the top of the m_ββ range (10 meV) reaches LEGEND-1000 and nEXO.

## (4) m_μ from m_e and m_τ
- **Result:** the rule gives **m_μ = 105.6562 ± 0.0052 MeV**, against the measured 105.6584 (−0.41σ). The error comes entirely from m_τ and shrinks to ±0.0006 MeV with a 10 keV m_τ.

## (5) Note draft
- **File:** `analysis/NOTE_DRAFT_lepton_triangle.md`, written for outside physicists. It covers set-up, precision, look-elsewhere, the blind test, failure modes (residual, scheme, the no-go, the absence of a ternary phase), predictions and references.
- **Not yet submitted:** posting to arXiv is the owner's decision.

## Status
- **What the rule does:** "flux = Koide ratio" reproduces the charged leptons (Q = 2/3 to 10⁻⁷, m_τ and m_μ to 0.4σ).
- **What it lacks:** it is not exact, and the no-go theorem means it needs an explicit flux action.
- **Neutrinos:** it predicts Σ = 70.5 meV, which already strains DESI ΛCDM.
- **Next decisive data:**
  - DESI and CMB Σ bounds, in ΛCDM against w₀w_a;
  - JUNO mass ordering;
  - a 10 keV m_τ.
