# Pass 13035: the SU(2)_L Wilson line is incompatible with the hexagonal torus; the shape is decided by neutral fields only

Claude track, 21 December 2026. Follows [Pass 13034](PASS13034_ROUND.md). No new parallel commits. Script: `toe_pass13035.py`.

## 1. Which fields decide the torus shape

Fields charged under the flux have Landau-level spectra fixed by the flux density, independent of τ at fixed area, so they do not
enter the shape potential. Only flux-neutral fields matter: gravity, the gauge fields and any neutral partners, each with its Wilson-line
twist.

**Which Wilson lines respect the 120° rotation?** A flat Z_N holonomy with character χ(m,n) = exp 2πi(am+bn)/N is invariant when
(m,n) → (−n, m−n):

| N | rotation-invariant (a,b) |
|---|---|
| 2 | only (0,0) |
| 3 | (0,0), (1,1), (2,2) |
| 4 | only (0,0) |
| 6 | (0,0), (2,2), (4,4) |

**No nontrivial Z2 holonomy is rotation invariant.** The Z3 B−L line along (1,1) is.

**Casimir behaviour at τ = ω** (ring of radius 0.005, six dimensions):

| twist | at ω | size |
|---|---|---|
| periodic | minimum | +2.1e-4 |
| Z3 (1,1), (2,2) | maximum | −9.2e-5 |
| Z2 (1,0) | **not stationary**: a linear term | ±4.3e-2 |

(Bosons contribute −E, fermions +E. Pass 13034's grid test for the doubly antiperiodic case is superseded by this local one.)

## 2. A conflict: the factor-3 Wilson line breaks the hexagonal symmetry

The D/Δ split of Passes 13026–28 (the parallel factor-3 operator K) uses the centre of SU(2)_L, a Z2 holonomy. By section 1:
- it is not rotation invariant, so it breaks the 120° rotation that forbids the lepton diagonal term (Passes 13023–24);
- fields twisted by it, e.g. the 24 (6,2,2) gauge components, add a linear term to the shape potential. That term is about 8.7 per unit
  τ, against a curvature of about 8 per unit² from each periodic field, so it would shift τ by order one, while the data need the shape
  hexagonal to 0.3% (Pass 13032).

**The Z2 line and the hexagonal G162 cannot both hold as stated.** Escapes:
- twisted fields that come in all three Z2 characters equally, a rotation-invariant combination that the parallel's projector does
  not select;
- a factor 3 from the rotation-compatible Z3 line instead (the fixed-point count of Pass 13024, which needs the coloured partner on the
  SO(10) fixed point).

Open.

## 3. S hierarchy from vortex-core overlaps

Partners spread over Gaussian vortex cores give a circulant with s₁/s₀ = exp(−d²/2ℓ²). The charm step needs s₁/s₀ = 0.498 to 0.2%, i.e.
d/ℓ = 1.18 tuned. Same verdict as Pass 13034: no natural hierarchy.

## 4. Strong CP in the corrected basis

The alignment test is basis-covariant: θ̄ vanishes whenever the couplings are diagonal in the basis where the partner masses are. With
the vortex (√−3) basis as that basis, the numbers of Pass 13029 apply unchanged. No new computation was needed.

## 5. Draft and calibration

- The realisation paragraph now uses the Abrikosov vortices on the √−3 orbit, the 1 : 1 : 0 couplings and the separate top partner,
  and states the Z2 conflict. Recompiled.
- Calibration snapshot `data/toe_pass13035_control_snapshot.json`: 289 sets, 19 better than the data (6.6%), 35 below χ² 2.3.

## Status

New tension, found this pass: the Z2 Wilson line behind the factor-3 operator cannot coexist with the hexagonal rotation. The factor 3
needs a rotation-compatible origin. This is not a theory of everything.
See [Pass 13036](PASS13036_ROUND.md): the conflict has a rotation-compatible way out through the half-period twirl (all three characters at once).
