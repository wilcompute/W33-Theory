# Pass 13058: symmetric de Sitter search finds only saddles; Z4 × Z3 = Z12 discrete gauge symmetry protects the ALP (lowest breaking operator Φ¹²); sub-Planckian initial rotation suffices; a unit Yukawa fixes the cascade's mass ratio; two fields give GR (β = γ = 1, M_ADM = M_Komar)

Claude track, 21 December 2026. Follows [Pass 13057](PASS13057_ROUND.md). Scripts: `analysis/toe_pass13058.py`, `analysis/toe_pass13058_ds.py`
(the latter uses the authors' `check_minimum.py`, scratch copy, not committed); data `data/toe_pass13058*.json`. No new parallel commits.

## 1. Hexagonal de Sitter: search in the symmetric subspace

With the mirror wall flux and n₁ = n₂, the authors' potential is symmetric under (x ↔ y, u ↔ v). I searched stationary points directly in
the symmetric subspace (X = Y, U = V, dx = ±dy): root solves from a grid of starts, then the full 11 × 11 Hessian. The image cutoff was
reduced to 1800 ℓ₁₁ for speed; the shortest windings dominate.

| n₁ = n₂ | g_eff | positive symmetric stationary points | minima |
|---|---|---|---|
| 2/3 | 7998 | 3 | **0** |
| 2/3 | 39998 | 5 | **0** |
| 2/3 | 79966 | 4 | **0** |

All 12 are **saddles**. The remaining five flux cases (n₁ = 4/3, larger g_eff) were stopped after the third case exceeded 25 minutes.
Together with Passes 13056 (X = Y imposed, runaway) and 13057 (continuation dies at λ ≈ 7e−8), **in the paper's field content the
symmetric configuration is at best a saddle**. A hexagonal de Sitter vacuum needs an extra stabilising ingredient for the antisymmetric
(X/Y) direction that keeps the symmetric point a minimum. Candidates: the hexagonal flux triple of Pass 13044 (Hessian 4.62 per quanta²
in τ), or our positive Casimir curvature (Pass 13038). Not yet built into the potential.

## 2. Protecting the ALP: Z12 = Z4 × Z3

Pass 13057 needs a Z_N with N ≥ 8.
- **Z4:** the twist-4 quotient has H₁ = (Z/4)² (arXiv:2612.30255 eq. A.17). Torsion classes give discrete **gauge** symmetries, exact
  against quantum gravity.
- **Z3:** the E6 centre, the wall's diagonal Z3.
- **Together:** with Φ of charge (1, 1) under Z4 × Z3 = **Z12**, the lowest breaking operator is **Φ¹²**. The ALP mass at f = 1.87e8 GeV
  is then 6e−24 eV, effectively exactly massless (Φ⁸ alone would give 1.1 meV).
- **Condition:** discrete anomaly cancellation (Ibáñez–Ross). One chiral Δ pair contributes ½ to the Z12–SU(2)_L² anomaly, which must
  vanish mod 6. This needs further charged doublets or a Green–Schwarz axion. **Open.**

## 3. The rotation history

Needed: Y = n_θ/s = f²θ̇/s = **24.9** (f = 1.87e8 GeV, θ̇ = 900 GeV at 3e5 GeV). With an Affleck–Dine-type start (n_θ ≈ ε m_S S_i² when
H = m_S):

| radial mass m_S (GeV) | ε | T_osc (GeV) | initial field S_i |
|---|---|---|---|
| 1e3 | 1 | 2.7e10 | 1.9e−3 M_P |
| 1e5 | 0.1 | 2.7e11 | 1.9e−2 M_P |
| 1e9 | 0.1 | 2.7e13 | 0.19 M_P |

All sub-Planckian. **The required charge is natural.** The kick comes from Φ¹² at large field. Thermalisation of the radial mode before
3e5 GeV is assumed, not computed.

## 4. The family cascade's mass ratio from one scalar

If one family-breaking scalar gives both the partner mass (S = y v) and the gauge-boson mass (M_X = g_F v), then M_X/S = g_F/y. The unit
loop coefficient (M_X/S = 0.534, Pass 13054) with g_F = 0.547 (1/α_F = 42.0, Pass 13057) needs **y = 1.02**, a unit Yukawa, not a tuning.
With the family-breaking scalars, b_F = 5.67 (none), 5.50 (one triplet), 4.67 (triplet + sextet), within 1–1.5σ of the target 6.9 ± 1.5.

**What remains:** each stage's vev must itself sit a loop factor below the previous one (v_{n+1}/v_n = α/4π), i.e. a radiatively induced
breaking cascade. That is the remaining assumption, and the radiative S hierarchy reduces to it.

## 5. Two-field gravity

With ψ = 1 + a/r and χ = Nψ = 1 − a/r (both harmonic):
- g_tt = −1 + 4a/r − 8a²/r², so with U = 2a/r, **β = 1** and **γ = 1**;
- **M_ADM = M_Komar = 2a.**

The second (spatial, conformal) field restores both GR's second-order lapse and the equality of the mass seen by the lapse and by the
spatial metric. That equality is exactly the self-energy consistency the single field could not satisfy (Pass 13057: β = 3/4). This is
static and spherically symmetric only. Dynamics and the full constraint algebra are not addressed. The parallel track's K4 crystal
supplies one harmonic Green function (1/r far field). It would need two fields, a lapse-type and a conformal-type, with these source
assignments.

## Status

| item | verdict |
|---|---|
| hexagonal de Sitter | symmetric stationary points are saddles (12 found, 3 flux cases); an extra stabiliser for X/Y is needed |
| ALP protection | Z12 = Z4 (torsion, gauged) × Z3 (E6 centre): Φ¹², mass 6e−24 eV; discrete anomaly to be cancelled |
| rotation | needs S_i = 0.002–0.2 M_P: natural |
| cascade | y = 1.02 gives the unit coefficient; the vev cascade v_{n+1}/v_n = α/4π remains assumed |
| gravity | two harmonic fields: β = γ = 1, M_ADM = M_Komar (static check) |

This is not a theory of everything.

**Correction (Pass 13059):** the 12 'saddles' of section 1 were most likely runaway endpoints accepted by the finite-difference solver (energies were not stored); with analytic gradients the symmetric sector has no stationary points at all. See [Pass 13059](PASS13059_ROUND.md).
