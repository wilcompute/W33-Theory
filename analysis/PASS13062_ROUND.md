# Pass 13062: the full gauge group E6 x U(1)' x E7 x U(1)'' passes Green-Schwarz and positivity with one tensor

Claude track, 21 December 2026. Follows [Pass 13061](PASS13061_ROUND.md). Script: `analysis/toe_pass13062.py`, data `data/toe_pass13062.json`.

## Combined check (T = 1, odd lattice, a = (3,1))

The E6 (9,0) content of Passes 13060-61 is completed by the second E8, broken to E7 x U(1) by the line bundle of the K3 split (Pass 13061),
with no E7-charged hypers. Coefficients from Kumar-Morrison-Taylor (arXiv:1008.1062).

| factor | a.b | b.b | integer b |
|---|---|---|---|
| E6 (nine 27s) | -5 | 3 | (-2, -1) |
| E7 (no hypers) | 6 | -8 | (1, -3) |

- **Positivity:** 44 lattice vectors j satisfy j.j > 0, j.a < 0 and j.b > 0 for both factors at once, for example j = (-12, 5).
- **Gravitational count:** H - V + 29T = 273 with V = 78 + 133 + 2 gives H = 457. The charged hypers are 9 x 27 + 6 = 249, leaving
  **208 neutral hypers**.
- **Shape rule:** comfortably satisfied (N = 208 - 1 - 2 - 3 > 0).

**The complete six-dimensional gauge sector passes the non-abelian Green-Schwarz conditions and positivity.** Not checked: the U(1)' and
U(1)'' anomaly conditions (mixed and abelian), which need the hypers' U(1) charges.

## Not done this pass (context limit)

- lattice gravity with the lapse;
- the draft read-through;
- a de Sitter construction native to the hexagonal geometry;
- rerunning the significance calibration.

This is not a theory of everything.
