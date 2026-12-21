# Pass 13044: the paper's wall elements are our parity and the needed C×(L↔R); an equal flux triple makes a twisted-torus base hexagonal; an E6 bulk removes the Green–Schwarz tension

Claude track, 21 December 2026. Follows [Pass 13043](PASS13043_ROUND.md). Script: `toe_pass13044.py`, data `data/toe_pass13044.json`.

## 0. Parallel track (ec4adb634)

`FRONTIER_COMPARISON.md` tests the paper's actual quotient. In the sectors with one unit of u or v momentum, the twelve fibre-charge-3
modes survive as 3 states with K = 3 and 9 with K = −1. But on the paper's rectangular base (X/Y ≈ 203), a local profile implementing
D's parity-odd link has Fourier weight at most 2.8e−12 per harmonic, and is impossible with one-third-periodic frequencies. This is the
quantitative form of the warning in Pass 13043. It makes a hexagonal base (section 2) necessary, not optional. Their `CRYSTAL_GRAVITY.md`
(K4 crystal Green function and a static self-energy obstruction) was read; it is not used here.

## 1. The wall elements J and τ (arXiv:2612.30255, eqs. A.10–A.11)

| element | check | meaning for us |
|---|---|---|
| J: e_j → −e_{−j} | det 1, J² = 1, JDJ⁻¹ = D⁻¹, JSJ⁻¹ = S⁻¹ | **the qutrit parity**, i.e. our 180° rotation on the families |
| τ: (g₁,g₂,g₃) → (ḡ₁, ḡ₃, ḡ₂) | maps the 27 to itself, permuting its three pieces | **charge conjugation × (L↔R)**, inner in E6 |

Pass 13043 showed that no SO(10) element flips B−L with both SU(2)s fixed, and that every flip swaps L and R. In E6 the required
element is τ. So the full G162 (with the 60° rotation) is compatible with the odd B−L background if the rotation is accompanied by τ.
Caveat: τ includes L↔R, i.e. Higgs Parity, which v_R breaks spontaneously. The protection of the lepton δ term is then exact only above
v_R. Its size below v_R was not estimated.

## 2. A twisted torus with a hexagonal base

The nilmanifold curvature R = −½(NF/XY)² depends on the base area only, not on its shape τ. The shape is set by the base fluxes. For flux
quanta along base one-forms, E(τ) = Σ_k |n_k τ − m_k|²/Im τ:

| base fluxes | minimum |
|---|---|
| equal quanta along x, y and x + y | **τ = ω** (grid 0.500 + 0.865i), Hessian isotropic 4.62·𝟙, positive |
| x and y only (the paper's pattern) | τ = i, the square (the energy (|τ|²+1)/Im τ) |

A rotation-symmetric flux triple fixes the base hexagonal with no tuning. The paper's glides A, B contain reflections incompatible with
the 120° rotation, so the quotient would have to be replaced by a rotation-compatible one. Not constructed.

## 3. Green–Schwarz beyond SO(10) with one tensor

- **SO(10), T = 2, 3** (odd lattices, a = (3, 1^T)): no role-complete content passes.
- **E6 bulk, T = 1** (λ = 6, A₂₇ = 1, C₂₇ = 1/12, A₇₈ = 4, C₇₈ = 1/2; E6 has no independent quartic Casimir, so the irreducible condition
  is automatic). Passing (n₂₇, n₇₈, H₀) include (3, 3, 7), (6, 2, 4), (8, 1, 28), (9, 1, 1) and n₇₈ = 0 cases.

Under E6 → SO(10) × U(1): 27 = 16 + 10 + 1 and 78 = 45 + 1 + 16 + 1̄6. So **3 × 27 + 3 × 78** holds ψ, X and a spare 27; three 45s (X̃,
Σ_a, Σ_b); and φ, φ̄ inside the 78s. H₀ = 7 > T + V₀ + 3 = 4, so the shape rule (Pass 13038) holds. This removes the SO(10) tension of
Passes 13040 and 13043, and matches the paper's E6 wall (SU(3)_m × E6 ⊂ E8). Not checked: positivity, the Δ-side vacuum within this
content, and the U(1) factors.

## Status

- **Identified:** the paper's J and τ supply our parity and the needed C × (L↔R).
- **Shown:** an equal flux triple makes a twisted-torus base hexagonal.
- **Passes:** an E6 bulk satisfies Green–Schwarz with the model's fields.
- **Open:** a rotation-compatible quotient, the δ term below v_R, positivity, and the S hierarchy.

This is not a theory of everything.
