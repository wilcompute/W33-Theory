# Pass 12966 — The one-bundle flag sums pass anomaly effectivity (curve class 6C₁ + 3C₂) and the instanton condition; Higgs and Yukawas come from the family 27s via 27³ S₂₁S₃₁; the parallel track's "unwanted" massless octet and weak triplet cut the closure's unification mismatch from −6.2 to −0.8 at M_GUT ≥ 10¹⁶

Claude track. Script: `analysis/toe_pass12966_round.py` → `data/toe_pass12966_round.json`. Test: `tests/test_toe_pass12966.py`. No new parallel commits.

## 1. Item 1: anomaly cancellation for the one-bundle sums (Pass 12965)

- **Orientation:** fixed by the index formula, ∫(pω₁ + qω₂)³ = 3pq(p + q). So ∫ω₁³ = ∫ω₂³ = 0 and ∫ω₁²ω₂ = ∫ω₁ω₂² = 1.
- **The class to cancel:** for (−1, −2) ⊕ (0, 2) ⊕ (1, 0), D = c₂(TX) − c₂(V) = 3x₁² + 6x₁x₂ pairs with (ω₁, ω₂) as **(6, 3)**. That is the curve class 6C₁ + 3C₂: **effective**, so five-branes on Schubert P¹'s cancel the anomaly. (Uses c₂(TX) = 0 for the nearly-Kähler tangent bundle, as in the parallel track.)
- **Nearly-Kähler remark (argued):** the three cyclic fibre classes satisfy C_α₁ + C_α₂ + C_{−θ} = 0 in H₂, since the cyclic coroots sum to zero. So for J_NK-holomorphic spheres every class is a non-negative combination; no effectivity obstruction of the CY kind arises.
- **Instanton condition:** homogeneous line-bundle curvature lies inside each root plane, each a J_NK-complex line, so F is (1,1). Its ω-trace is ∝ (λ, Σ cyclic coroots) = 0, so it is primitive. **Every homogeneous line bundle is a nearly-Kähler instanton.** This is derived from the canonical-connection structure (parallel formula F = −λ([X, Y]_h)), not computed numerically.

## 2. Item 2: Higgs and Yukawas

- **No zero modes from the index-0 bundles:** (0, 2) and (1, 0) are **singular** weights (⊥ a root), so by Bott–Borel–Weil (integrable-structure proxy) their cohomology vanishes in every degree.
- **So the Higgs doublets come from the family 27s.** Three H_u/H_d pairs, all with T² charge μ₁, as in the E₆SSM.
- **Yukawa:** 27³ has charge 3μ₁. The only singlet product cancelling it is **S₂₁S₃₁** (charges μ₂ − μ₁ and μ₃ − μ₁), whose zero-mode indices are 10 and 8. So **Yukawas arise at order 27³S₂₁S₃₁/M²**, an FN-type double suppression.
- **Family symmetry:** the three families form an SU(3)-isometry triplet (BWB cohomology of dimension 3). The isometry acts as an SU(3) family symmetry, and the texture is set by the S vevs. A fair-null test needs those vevs, which are not computed.

## 3. Item 4: GUT thresholds; the parallel adjoints help unification

The parallel renormalizable E₆ vacuum (b70f7d2fe §1) leaves a massless (8,1)₀ + (1,3)₀, which they lifted with an engineered degree-16 superpotential. One loop, SUSY at μ₀ = 4.86·10¹⁰ GeV, baseline mismatch α₁⁻¹ − α₂⁻¹ = −6.2 at α₂ = α₃:

| added at intermediate scale | best mismatch | M_GUT |
|---|---|---|
| octet alone | worse (−10.6) | — |
| weak triplet alone at 2.2·10¹¹ | +0.11 | 8.5·10¹⁴ (proton decay excluded) |
| **triplet at μ₀ + octet at 2.6·10¹³** | **−0.82** | **1.0·10¹⁶** |
| triplet at μ₀ + octet at 4.8·10¹³ | −0.47 | 5.5·10¹⁵ (τ_p ≈ 3·10³⁴ yr: marginal, Hyper-K) |

**Reading:** keeping the parallel adjoints light, the weak triplet at the SUSY scale and the colour octet at about 3·10¹³ GeV, removes 87% of the closure's unification mismatch with M_GUT ≥ 10¹⁶. The residual 0.5–0.8 (≈ 2% of α_G⁻¹) is the size of ordinary GUT thresholds and two-loop effects.

**This reverses the reading of those "unwanted" massless directions:** they should be lifted only partially. One-loop estimate; the light adjoints' own masses are supplied, not derived.

## 4. Item 3: dimension-5 texture fair null

Not run: the texture depends on the S₂₁, S₃₁ vevs, which are SU(3)-family flavons. Stated as the next step.

## Status

A : B′ = 1.41, unchanged.

**The flag route now has:**
- three families (one bundle, c₂ ≠ 0, protected);
- anomaly cancellation by effective five-branes;
- an instanton gauge field;
- Higgs doublets in the family 27s;
- Yukawas at 27³SS;
- a unification fix through light adjoints.

**Open:** SM breaking (non-abelian bundle or 4D Higgs), flavon vevs, and two-loop and threshold-level unification.
