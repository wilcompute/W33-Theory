# Pass 12958 — Clustered magnetic centres do not give FN additivity (the light pair stays together, P ≤ 0.00125); two-loop top-only onset 0.35–1.5 decades below μ₀; parallel EIII index verified; magnetic-flavour branch paused with a pre-registered look-elsewhere rule

Claude track. Scripts:
- `analysis/toe_pass12958_clustered_centres.py`
- `analysis/toe_pass12958_onset_two_loop.py`

Each writes the matching `data/toe_pass12958_*.json`. Verdict: `analysis/MAGNETIC_FLAVOUR_VERDICT.md`. Test: `tests/test_toe_pass12958.py`.

## 0. Parallel commits 86b436760, 517c3ff8b, eeea8b5bd, b6e8ee602, c12c6b04e (read)

These cover Albert exchange and composite gauge links, Chern topology on S⁴ × S⁶ (an exact Whitehead-product feasibility frontier (1,12) … (12,1)), Grassmann/Jordan Lorentz sectors, a generalised self-dual S⁶ minimiser, and a tuned 10D Einstein–Yang–Mills radion comparator. None of it is flavour or ledger content.

**Family number:**
- Their EIII twisted-Dirac index χ(O(q−6)) = ∏(k+h)/h over the 16 heights (1, 2, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 10, 11). **Independently verified with exact rationals:** 0 for |q| ≤ 5, then 1, 27, 351, 3003 for |q| = 6–9. **Never 3.**
- They state honestly that three families are **not** derived: the degree-3 torus covering is chosen by hand. Their OP² index-0 no-go is stated for that twist only.

## 1. Item 1: clustered centres as an FN mechanism

**Idea:** cluster the three coherent centres within a radius r. The Taylor expansion L = 1p₀ᵀ + rG + r²H then suggests charge-additive Y_ij ~ r^(aᵢ+bⱼ). Q is shared and up and down use independent clusters around a common point.

**Measured:**
- **O(1) coefficients:** m₂/m₁ ∝ r² (0.00014 → 0.11 across r-bands), but **m₃/m₂ ≈ 0.065–0.094, independent of r**. The two light families scale together, so there is no third step. |V_us| ≈ 0.5 at every r (O(1) mixing inside the near-degenerate light block). P ≤ 0.0005.
- **Chain coefficients** (parallel's c): P = 0 in all bands.
- **Independent r_u, r_d over 16 band pairs:** best P = 0.00125, which is 0.0001 after look-elsewhere.

**Suspected reason (not proved):** three points give only two independent offset directions, so the light pair enters at the same Taylor order. **Clustering does not produce FN additivity in this geometry.**

## 2. Item 3: two-loop onset of top-only selection

Run with the NNLO-calibrated pipeline of Pass 12685. The ratio r(μ) = 3y_t⁴/(8π²λ) is 0.228 at m_t. Onset relative to μ₀ = 3.33·10¹⁰ GeV:

| threshold | onset | gap below μ₀ |
|---|---|---|
| 0.5 | 1.1·10⁹ GeV | 1.50 dex |
| 1 | 6.4·10⁹ GeV | 0.72 dex |
| 2 | 1.5·10¹⁰ GeV | 0.35 dex |
| 5 | 2.4·10¹⁰ GeV | 0.14 dex |

The M_t ± 0.23 dependence of the gap is ±0.02 dex. **The error is dominated by the threshold normalisation, not by M_t.** The one-loop estimate in Pass 12957 (0.3–1.2 dex) is confirmed.

## 3. Items 2 and 5: verdict and pre-registration

See `MAGNETIC_FLAVOUR_VERDICT.md`:
- **Every magnetic completion tested in either track stays at P ≤ 0.015**, against 0.20 for textbook FN.
- **The masses can be produced, the mixing cannot.**
- The branch is paused on the Claude track, with a pre-registered evidence rule: P ≥ 0.20 for a pre-declared class, or P ≥ 0.02 with no added choices.

## 4. Item 4: coloured-triplet Yukawas

Not computed. The Pass 12957 bound (M_HC ≳ 2.3·10¹⁰ GeV at M_S = μ₀) stands.

## Status

A : B′ = 1.27, unchanged.
