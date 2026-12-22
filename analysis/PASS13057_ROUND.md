# Pass 13057: the paper's de Sitter minimum dies once a mirror wall flux reaches 7e−8 of symmetric strength; an ALP from the Δ-partner mass field fits the baryogenesis window; a radiative S cascade needs 1/α = 42 ± 1 with b = 6.9 ± 1.5; single-field exchange gravity is not GR (β = c/4 + 1/2); draft limitations updated

Claude track, 21 December 2026. Follows [Pass 13056](PASS13056_ROUND.md). Scripts: `analysis/toe_pass13057.py`, `analysis/toe_pass13057_ds.py`,
`analysis/toe_pass13057_cont.py` (the last two use the authors' `check_minimum.py`, scratch copy, not committed); data
`data/toe_pass13057*.json`. No new parallel commits.

## 1. A rotation-symmetric wall in the de Sitter potential

The paper's wall energy 2Q/(3Z(XU)²) comes from a magnetic flux along dx ∧ du only. I added the mirror flux along dy ∧ dv,
λ · 2Q/(3Z(YV)²), so that λ = 1 makes the x ↔ y (with u ↔ v) exchange a symmetry when n₁ = n₂.

**Continuation from their minimum** (analytic gradients, root solve, Hessian at each step; control: their minimum at λ = 0, energy
1.0069e−3, X/Y = 203.27):

| λ | energy (D_ref) | X/Y | smallest Hessian eigenvalue |
|---|---|---|---|
| 0 | 1.007e−3 | 203.3 | 1.6e−2 |
| 1e−8 | 1.4e−3 | 204 | 1.5e−2 |
| 6.3e−8 | 2.73e−3 | 212.1 | 1.0e−2 |
| **7.9e−8** | — | 217 | **8e−5, solver fails: the minimum disappears** |

At the paper's lengths the mirror term is (XU/YV)² ≈ 9.3e4 times the original wall energy. So λ_c ≈ 7e−8 means the vacuum survives only
until the mirror flux carries about **0.7% of the original wall energy**. Along the way X/Y **grows** instead of approaching 1.

**Free minimisation with the full mirror term** (λ = 1, n₁ = n₂, 7 flux choices, 6 starts each before the scan was stopped as redundant):
all run away. Together with Pass 13056 (X = Y imposed: 20 flux choices, all run away), this settles it: **the paper's stabilisation is
intrinsically anisotropic, and a hexagonal de Sitter vacuum needs a different mechanism, not a symmetrised wall.** The wall-bundle
consistency of the mirror flux was not needed, since the potential already fails.

## 2. An axion-like particle for the baryon asymmetry

The lightest Δ partner sits at 3rk·S₂ ≈ **1.9e8 GeV**. Let its mass come from ⟨Φ⟩, with Φ carrying a U(1) that acts chirally on Δ only.
Δ is a colour singlet and an SU(2)_L doublet with Y = ±½, so the phase has **N_QCD = 0** (an ALP, not a QCD axion), E_Y = ½ and an SU(2) anomaly.

| Yukawa y | f = M_Δ/y (GeV) | f ≤ 8e8? | m allowed by dark matter | Planck-suppressed breaking needs Z_N with N ≥ |
|---|---|---|---|---|
| 0.3 | 6.2e8 | yes | ≤ 1.6 meV | 9 |
| 1 | 1.9e8 | yes | ≤ 18 meV | 8 |
| 3 | 6.2e7 | yes | ≤ 160 meV | 8 |

The model's own lightest lepton-doublet partner thus supplies an ALP with **f in the baryogenesis window for any O(1) Yukawa**. It needs a
Z_N (N ≥ 8) to stay light. The repository's Z3/G162 is not enough on its own; a Z_8 or larger would have to be added or found. The ALP's
rotation dynamics (initial radial value) is not modelled. The draft limitation now states this.

## 3. Target for a radiative S cascade

Inverting step_n = ln(4π/α_h(S_{n+1})) with the profiled steps (Pass 13054):

  **1/α_h(3.3e14 GeV) = 42.0 ± 1.0, 1/α_h(7.5e11 GeV) = 35.4 ± 1.0, b_h = 6.9 ± 1.5.**

QCD as run in the fit gives 40.8, 34.0 and 7 (1.2–1.4σ). A family SU(3) under which only the families are charged has b = 5.67 (0.9σ); its
coupling value is free. So **a family SU(3) acting on the light families only, with the partners neutral, matches the running target**. It
still needs the boson-mass ratio M_X ≈ 0.53 S at each stage (Pass 13054), which moves rather than explains the hierarchy. This is the
precise specification any future cascade model must meet.

## 4. Draft

The limitations list is updated:
- the factor 3 is derived, conditionally;
- the S steps with errors, the excluded mechanisms, and the cascade target;
- the ALP for the baryon asymmetry.

Recompiled.

## 5. Gravity: why single-field exchange fails (extending the parallel track's β = 3/4)

Take V(u) = 1 − 2u + cu² with lapse N = V and u = U/2:
- β = c/4 + 1/2;
- the static self-energy rule (1 − u)V′ + 2V = 0 forces c = 1, giving **β = 3/4**, the parallel's result reproduced symbolically;
- **β = 1 needs c = 2**, which breaks the rule at first order ((1 − u)V′ + 2V = 2u).

So no single scalar exchange-rate field can carry both gravitational self-energy and GR's second-order lapse. **A second, spatial
(conformal) field is required**, as in isotropic Schwarzschild (ψ = 1 + m/2r, Nψ = 1 − m/2r). That is where the parallel track's
conductance and metric constructions must supply the missing degree of freedom.

## Status

| item | verdict |
|---|---|
| hexagonal de Sitter | the paper's mechanism fails under any symmetric wall (λ_c ≈ 7e−8); a new mechanism is needed |
| baryon asymmetry | ALP from the Δ-partner mass field, f = 6e7–6e8 GeV, needs Z_N with N ≥ 8 |
| S cascade | target 1/α = 42 ± 1 at 3.3e14, b = 6.9 ± 1.5; a family SU(3) on light families matches the running |
| draft | limitations updated |
| gravity | single field gives β = c/4 + 1/2; GR needs a spatial field |

This is not a theory of everything.
