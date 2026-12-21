# Pass 13040: the natural mix would give 3.31 (excluded at 13σ), so the D/Δ selection must be exact; the minimal 6D content fails Green–Schwarz, and two larger contents with our partners pass

Claude track, 21 December 2026. Follows [Pass 13039](PASS13039_ROUND.md). Script: `toe_pass13040.py` (reuses the 13039 setup), data
`data/toe_pass13040.json`. No new parallel commits.

## 1. What the fixed mix does to the factor 3

With partner masses K (+3, −1) and a coupling landing in a mixed copy V, the seesaw sees k_eff = [V†K⁻¹V]⁻¹. With w = (√3−1)/2:

| coupling | k_eff | analytic |
|---|---|---|
| plain (Higgs φ#0) | −1.9533 | 1/(w/3 − (1−w)) |
| odd profile | −6.4641 | 1/((1−w)/3 − w) |

Ratio **3.309**, against the fitted c = 3.007 ± 0.023 (Pass 13027): **13σ**. The natural mix is excluded, so the realisation needs exact
selection.

## 2. Exact selection by a combination

The +3 ⊕ A block is C² ⊗ triplet. Each coupling is a vector in C² (plain (0.604, 0.795), odd (−0.707i, −0.537i); residual 5e−15).

| target | plain + c·odd |
|---|---|
| pure Δ triplet (+3) | c = 1.4808 · e^{−iπ/2} |
| pure D triplet (A) | c = 0.8549 · e^{−iπ/2} |

The required c is **purely imaginary**, yet the resulting coupling in the target triplet is real (0.604 − 1.047 = −0.442). So the
alignment criterion for strong CP (Pass 13029) is not spoiled. The cost is one fixed ratio of two couplings for each partner (ψφX
against ψφΣX), i.e. a tuning, unless a symmetry fixes it. I found none. Numerical identifications of 1.4808 and 0.8549 were not
attempted.

## 3. 6D Green–Schwarz with one tensor

Quartic coefficients from weights (vector normalisation):

| R | A | B | C |
|---|---|---|---|
| 10 | 1 | 1 | 0 |
| 16 | 2 | −1 | 3/4 |
| 45 | 8 | 2 | 3 |
| 54 | 12 | 18 | 3 |

Conditions (λ = 2): B_adj = Σ x_R B_R, a·b = (λ/6)(A_adj − Σ A), b·b = (λ²/3)(Σ C − C_adj), with integer b in an even (U) or odd
(diag(1, −1), a = (3, 1)) T = 1 lattice. Scan over n10 ≤ 8, 3 ≤ n16 ≤ 9, 2 ≤ n45 ≤ 4, n54 ≤ 1:

| (n10, n16, n45, n54) | a·b | b·b | b | H₀ |
|---|---|---|---|---|
| (1, 3, 2, 0) = minimal + φ̄ | −5 | 7 | **none** | 141 |
| (0, 6, 4, 0) | −12 | 18 | U (3,3) | 13 |
| **(3, 7, 3, 0)** | −11 | 15 | odd (−4,−1) | 12 |
| **(6, 8, 2, 0)** | −10 | 12 | U (2,3), odd (−4,−2) | 11 |

- The minimal content of Pass 13039 (with φ̄) passes the irreducible condition but **fails Green–Schwarz**: b·b = 7 has no integer b.
- (3, 7, 3) and (6, 8, 2) pass and contain the model's partners. Both leave H₀ ≈ 11–12 neutral hypers, still above the shape threshold
  T + V₀ + 3 = 4 of Pass 13038, but no longer by a large margin.
- Positivity (j·a < 0, j·b > 0) and the flux U(1) were not included.

## 4. The torus shape responds to neutral sources

A neutral source pair has interaction energy q₁q₂G(z₁ − z₂; τ) with the fixed-area torus Green's function. At ω:

| separation | G | ∂G/∂Re τ | ∂G/∂Im τ |
|---|---|---|---|
| half period (½, 0) | −0.036 | 0.000 | **+0.074** |
| (⅓, 0) | −0.015 | 0.000 | **+0.079** |
| rotation fixed points (⅔, ⅓) | −0.044 | 0 | **0** |
| (0.1, 0) | +0.148 | 0.000 | **+0.090** |

Neutral matter moves the shape linearly in q₁q₂. A configuration that respects the rotation does not. This is a concrete instance of the
parallel track's requirement (070c29598) that matter must change the geometry, limited here to the torus modulus.

## Status

- **Excluded:** the natural (√3−1)/2 mix (13σ).
- **Found:** an exact but tuned selection with a CP-safe imaginary ratio. The minimal 6D content fails Green–Schwarz; (3, 7, 3) and
  (6, 8, 2) pass.
- **Open:** a symmetry that fixes the selection ratio, positivity, and the S hierarchy.

This is not a theory of everything.
