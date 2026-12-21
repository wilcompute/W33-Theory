# Pass 13031: the top "cancellation" was a basis artefact; S is not exactly geometric; strong CP written up for a referee

Claude track, 21 December 2026. Follows [Pass 13030](PASS13030_ROUND.md).

**Parallel work read.**
- Committed: 87f1bce70 and 3cf1812fa (exchange controllability, MICROSCOPIC_EXCHANGE.md); quantum control, no conflict.
- Uncommitted, in the main checkout and shown to me by the user: `carrier_audit.py`, `ring_search.py`, `qring.py`,
  `event_vacuum.py` under research/coherent_pencil_20261218. These test exchange rules as autonomous ring clocks. The single-minority
  sector has cycles of n(n−1) on even rings (6 → 30, 8 → 56, 10 → 90, 12 → 132, 14 → 182) and longer cycles on odd rings (7 → 84,
  9 → 144, 11 → 220, 13 → 312). I did not modify or commit them.

## 1. The "1-in-250 cancellation" of Pass 13030 is a basis artefact

In the clock (discrete-Fourier) basis of the three sites, S = diag(S₀, S₁, S₂). The site-basis parameters δ (on-site excess) and φ (hopping
phase) are just a re-expression: S₁ ∝ δ − √3φ and S₂ ∝ δ + √3φ. A small S₂ looks like a cancellation in site coordinates, but it is
simply the statement S₂ ≪ S₁. There is no tuning beyond the hierarchy itself, which needs two small numbers in any basis. "Near
democracy" equally just means S₀ ≫ S₁, S₂: the uniform site combination carries the large mass.

## 2. Is the clock-basis hierarchy geometric? (`research/flavour_check/geometric.py`)

The ratios are 1.90e-3 and 2.25e-3. A Froggatt–Nielsen pattern in a U(1) clock charge (S_n ∝ εⁿ) would make them equal; a Z3 charge
does not, because charge 2 ≡ −1. Imposing exact geometry with full running (4 starts, all agree):

| | χ² | ε | γ |
|---|---|---|---|
| free | 2.65 | | 64.2° |
| S₂/S₁ = S₁/S₀ | 19.45 | 2.05e-3 | 63.9° |

Δχ² = 16.8 for one constraint, so exact geometry is **disfavoured (about 4σ)**. With O(1) coefficients (a relative factor of 1.2) a
Froggatt–Nielsen origin is allowed but predicts nothing.

## 3. Origin of the near-democracy

By section 1 this is the same question as why S₀ ≫ S₁ ≫ S₂ in the clock basis. No geometric derivation was found this pass.

## 4. Prediction sheet

Addition 5 (dated, table unchanged) in [FLAVOUR_PREDICTION_SHEET.md](FLAVOUR_PREDICTION_SHEET.md): the strong-CP status (d_n ≈ 1.5e-28
e cm), the heavy-partner spectrum, the statistics, and what would kill the construction.

## 5. Referee-ready strong-CP section

The draft's §"Strong CP" is rewritten as Criterion (alignment, with the trace argument and the numbers), Realisation (hexagonal flux
torus with G162 for the 10-partners, clock-orbit neutral 45s for the up partners) and Corrections (three-flavon terms, direct Yukawas, the
up-sector arrow correction), with the two remaining assumptions stated. The older fixed-point wording is removed. Recompiled.

## 6. Calibration

Snapshot `data/toe_pass13031_control_snapshot.json`: **208 random data sets, 13 better than the data (6.3%), 25 below χ² 2.3 (12%).**

## Status

The S hierarchy is two small numbers in the clock basis, not exactly geometric and not tuned beyond that. The strong-CP argument is now
written as one criterion plus one realisation. This is not a theory of everything.
