# Pass 13030: clock-orbit partners pass the fit; S is near flavour democracy with one tuned cancellation

Claude track, 21 December 2026. Follows [Pass 13029](PASS13029_ROUND.md).

**Parallel commits read** (1e65f72a5, 420827bf7; [TWIST_AND_FLAGS.md](../research/coherent_pencil_20261218/TWIST_AND_FLAGS.md)).
§5 independently confirms two recent results:
- the three-site permutation and the flux rotation have different eigenvalue patterns, so an intertwiner has rank at most 2 (Pass
  13028);
- the cyclic permutation "can serve as a regular clock in its Fourier basis" (Pass 13029).

It also gives a Wilson-projector pulse that, with H27, generates the full order-162 group. No conflict.

## 1. Refit with clock-orbit up partners (`research/flavour_check/clock_refit.py`)

Up couplings x_u·diag(1, 1, p₃), with z₀ on the curve |ψ₀| = |ψ₁|, full running, other parameters refitted:

| p₃ | 0.25 (the point of Pass 13029) | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| χ² | 2.656 | 2.655 | 2.650 | 3.353 | 3.326 |

The fit accepts the clock-orbit partners. The third-family profile is free within a factor of four, and z₀ is pinned only to the curve
|ψ₀(z₀)| = |ψ₁(z₀)|.

## 2. The hierarchy of S from three sites (`toe_pass13030_circulant.py`, `clock_refit.py`, `clock_refit2.py`)

On the clock orbit, S is a Hermitian circulant with eigenvalues S_n = s₀ + 2s cos(φ + 2πn/3). Two eigenvalues are small at once only near
**flavour democracy** (s₀ = s, φ = 0, eigenvalues 3s, 0, 0). The fitted ratios (1 : 1.9e-3 : 4.3e-6) are reproduced exactly (residual
1e-16) by:
- δ = s₀/s − 1 = **2.85e-3** and √3φ = **−2.84e-3**;
- the charm-partner ratio is 2δ/3, natural;
- the top-partner entry is δ + √3φ, a **cancellation to 1 part in 250**.

**Can the cancellation be exact?** That would mean a protected massless top partner. Tested:
- S_top/3 gives χ² 77, and S_top/10 gives 12,863, with x_u fixed;
- S_top/1000 gives about 4e5 for every x_u from 0.525 to 0.545.

So it cannot. S is shared with the down partners, and the bottom sector needs the finite entry. **Result:** the three-site geometry
explains why S is close to democratic (one large and two small eigenvalues) and makes the charm ratio a single small number. The top
ratio stays tuned.

## 3. Down partners

The D and Δ partners are 10s, which carry the family flux. Their identity couplings are already aligned, and their arrow selection rules
(Passes 13022–23) need the flux-mode G162. Nothing to change.

## 4. Earlier bounds under the alignment criterion

The diagonal, S-shaped pieces counted in Passes 13022–23 (the 3% third-order correction, the S²-shaped direct Yukawa) are now exactly
harmless rather than small. The misaligned remainders (θ̄ ≈ 1e-12 from three-flavon terms, ≲ 6e-13 from direct Yukawas) were already
the quantities estimated. With clock-orbit up partners, the leading misaligned correction to ψUφ is ∝ a/Λ ≈ 3e-6 relative to x_u, below
the up-only tolerance of 1.6e-3. The bounds stand.

## 5. Calibration

Snapshot `data/toe_pass13030_control_snapshot.json`: **195 random data sets, 11 better than the data (5.6%), 23 below χ² 2.3 (12%).**

## Status

The up-partner construction of Pass 13029 passes the full fit. The three-site picture turns the S hierarchy into "democracy plus two
small departures of 3e-3". One of the two hierarchy steps remains a 1-in-250 cancellation, and a massless top partner is excluded by
the shared down sector. This is not a theory of everything.

**Revised (Pass 13031):** the "1-in-250 cancellation" in section 2 is a basis artefact. In the clock basis S is diagonal and the small top-partner entry is simply S2 << S1; see [Pass 13031](PASS13031_ROUND.md).
