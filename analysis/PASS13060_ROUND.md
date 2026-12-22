# Pass 13060: the symmetric de Sitter window exists radially (g_eff ≈ 5550–5610) but no symmetric minimum follows; supersymmetry and a radiative cascade conflict; (9,0) is the consistent E6 content; the K4 tensor modes reproduce; draft updated

Claude track, 21 December 2026. Follows [Pass 13059](PASS13059_ROUND.md). Scripts: `analysis/toe_pass13060.py`, `analysis/toe_pass13060_root.py`
(both use the authors' `check_minimum.py`, scratch copy, not committed); data `data/toe_pass13060*.json`. No new parallel commits.

## 1. A new negative term for hexagonal de Sitter?

**Candidates on the paper's wall are negligible.** The wall gauge coupling is 1/g² = Vol₆/λ_b² ≈ 3.6e19/7.8e5 ≈ 5e13 (in ℓ₁₁ units, at the
paper's lengths), so gaugino condensation goes as e^{−8π²/(b g²)} ≈ 0. M2 instantons on 3-cycles of size ≥ (100 ℓ₁₁)³ give e^{−2π·1e6}.
Both are excluded as the missing term.

**Was the earlier flux scan too coarse?** Along the paper's radial path (X = Y ∝ ρ^{5/2}, the rest ∝ ρ) from a symmetric reference shape,
V ρ¹⁸ = A − Bx + Cx² gives AC/B² ∝ g_eff²: 0.008 at g_eff = 1e3, 0.32 at 6.3e3. **The de Sitter window 1/4 < AC/B² < 49/192 is crossed at
g_eff ≈ 5550–5610** (both n₁ = n₂ = 2/3 and 4/3), below every value scanned in Passes 13056–59.

**Full symmetric solve at the window** (g_eff = 5560, 5580, 5600; 8 starts each, analytic gradients): **no bounded stationary point**. The
radial balance holds at fixed shape, but the shape moduli (U, F, W, Z, shears) are not stabilised in the symmetric configuration, and the
solution runs away. **Conclusion: in the paper's field content no symmetric (hence no hexagonal) de Sitter minimum exists.** A
hexagonal vacuum needs new shape-stabilising terms, not a negative term in the volume direction.

## 2. Supersymmetric family breaking versus the radiative cascade

Pass 13059 found that the cascade's coefficient needs m = M_X, which a supersymmetric Higgs mechanism gives. But in exact supersymmetry,
non-renormalisation forbids radiatively induced tadpoles, so v_{n+1} would vanish. With soft breaking m_s the induced vev scales as
(α/4π)(m_s/M_X)² v_n, so the loop ratio needs m_s ≈ M_X. Supersymmetry broken at the partner scale no longer guarantees m = M_X. **The two
requirements conflict.** The radiative cascade cannot be made natural this way. Combined with Passes 13053–58, the radiative S hierarchy
reduces to unexplained O(1) mass ratios. Closed as not derivable here.

## 3. A complete E6 content

- **(8,1) fails the family count.** An adjoint 78 hypermultiplet together with the 78 vector forms a (1,1) vector, which is non-chiral.
  Its 16₋₃ index cancels the three families (the control of Pass 13049).
- **(9,0) works:**
  - three families from the 78 vector with one flux unit;
  - nine 27 hypers with U(1)′ charge ±1 and opposite second flux give no 16s and 27 chiral 10s (Pass 13050). These cover the D/Δ
    partners and the six chiral Δ pairs the Z12 anomaly needs (Pass 13059);
  - Green–Schwarz and positivity pass (Passes 13044–45);
  - shape rule N = H₀ − T − V₀ − 3 = 79 − 1 − 1 − 3 = 74 > 0 (V₀ = 1 for U(1)′).
- **Open:** none of the 27s may come from the 133 (q′ = ±2). On K3, nine 56s need an SU(2) instanton number 22 in one E8, leaving 2 units
  to be supplied by a line bundle or two five-branes (the latter adds tensors and changes Green–Schwarz).

## 4. Tensor modes on the K4 crystal (reproduced)

Running the parallel track's committed `crystal_constraints.py`: all 342 nonzero grid modes have **2 propagating and 0 static**
polarisations, with gauge and Bianchi identities to 1.3e−15. The nonlinear Jacobi test still fails (−0.011). So the lattice carries the
two tensor polarisations needed after Pass 13059. Nonlinear closure remains open.

## 5. Draft

The baryogenesis paragraph now states the Z12 = Z4 (torsion) × Z3 (E6 centre) protection and its requirement of six Δ pairs (E6 bulk with
nine 27s). Recompiled.

## Status

| item | verdict |
|---|---|
| hexagonal de Sitter | the radial window exists (g_eff ≈ 5.6e3), but no symmetric minimum: shape moduli unstabilised; new shape terms needed |
| SUSY cascade | conflict (non-renormalisation vs m = M_X); radiative S hierarchy not derivable here |
| E6 content | (9,0) consistent on all checks except the K3 instanton split; (8,1) excluded |
| K4 tensors | 2 polarisations reproduced; nonlinear closure fails |
| draft | Z12 and E6 requirement added |

This is not a theory of everything.
