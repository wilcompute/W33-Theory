# Pass 13032: the hexagonal shape must hold to ~0.3% (natural at the modular fixed point); vortex sites give exactly equal first two couplings

Claude track, 21 December 2026. Follows [Pass 13031](PASS13031_ROUND.md). No new parallel commits. Script: `toe_pass13032_deform.py`.

## 1. Ring clocks and the hierarchy

The other track's uncommitted exchange-ring cycles have lengths n(n−1) on even rings. The clock-basis steps of S (1.9e-3 and 2.25e-3)
would need n ≈ 22–24, and nothing selects such n. No match is claimed (fair-null).

## 2. Draft

The significance paragraph now uses the larger calibration: **15 of 219 random data sets** beat the data's best fit (6.8%) and 28
are below χ² 2.3 (13%), so the chance for the complete search is about 7%. The earlier "1 of 20, of order 10% or more" is gone.
Recompiled. Still open from the review: a fit with M_Q ≠ M_U.

## 3. Away from the hexagonal torus

τ = ω(1+ε), three flux modes with (½,½):

| ε | 0 | 1e-4 | 1e-3 | 1e-2 | 3e-2 | 1e-1 |
|---|---|---|---|---|---|---|
| 60° rotation residual | 8e-16 | 7.4e-5 | 7.4e-4 | 7.4e-3 | 2.2e-2 | 7.0e-2 |
| 180° rotation residual | 6e-16 | 6e-16 | 5e-16 | 5e-16 | 5e-16 | 5e-16 |

The breaking of the quadratic-phase symmetry is linear, 0.74ε; the 180° rotation stays exact (control). The lepton diagonal term must
stay below 2e-3 of the arrow term (Pass 13022), so with an O(1) coefficient the shape modulus must sit at the hexagonal point within
**about 0.3%**.

That is natural if the modulus is stabilised at τ = ω. ω is a fixed point of the modular group, so any modular-invariant potential is
stationary there. The flux background reduces the full modular group to a congruence subgroup, and whether ω remains a fixed point of
the residual group is not checked here.

## 4. Where the clock charge of the up partners comes from

The three up-partner sites must form an orbit of the 1/3 translation (Pass 13029). A natural source is the **three vortices of a
condensate carrying the three flux units**. The zeros of each mode ψ_b form exactly a clock orbit: x offsets 0, ⅓, ⅔ at a common y.
The coupling profiles of partners trapped there are:

| condensate | profile (\|ψ₀\|, \|ψ₁\|, \|ψ₂\|) at its zeros |
|---|---|
| ψ₀ | (0, 0.8006, 0.8006) |
| ψ₁ | (0.8006, 0, 0.8006) |
| ψ₂ | (0.8006, 0.8006, 0) |

For a ψ₂ condensate the first two up couplings are **exactly equal**, which is the fit's requirement (Pass 13022) with no tuning of the
position. But the third coupling vanishes, so the top would lose its up-partner coupling; the fit tolerates a third profile between 0.25
and 4, not 0. So vortex trapping works for the first two families only, and the top partner needs another coupling. Recorded as a
partial mechanism.

## 5. Calibration

Snapshot `data/toe_pass13032_control_snapshot.json`: 219 sets, 15 better (6.8%), 28 below χ² 2.3. Still running.

## Status

The construction now has a quantified geometric cost: the torus is hexagonal to ~0.3%, natural only at the modular fixed point. Vortices
of a flux-3 condensate give the clock-orbit sites and the equal first two couplings for free, but leave the top uncoupled. This is not a
theory of everything.
