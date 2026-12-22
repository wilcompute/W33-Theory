# Pass 13061: a short-torus shape stabiliser does not rescue the symmetric de Sitter sector; the K3 instanton split closes with a line bundle; S recorded as an input

Claude track, 21 December 2026. Follows [Pass 13060](PASS13060_ROUND.md). Script: `analysis/toe_pass13061_ds.py` (uses the authors'
`check_minimum.py`, scratch copy, not committed); data `data/toe_pass13061_ds.json`. No new parallel commits.

## 1. Shape stabiliser at the symmetric window

To the authors' potential plus the mirror wall I added a flux with one leg on u or v and equal quanta,
T_s = c_s Q²(1/(UWZ)² + 1/(VWZ)²)/4. This is the short-torus analogue of the base flux triple. Symmetric solves at g_eff = 5560, 5580 and 5600,
c_s from 1e−2 to 1e4 (7 values), 4 starts each: 84 solves, **no bounded stationary point**. Together with Passes 13056–60, the symmetric
(hexagonal-compatible) sector of this construction is a runaway for every modification tried:
- isotropic base;
- mirror wall;
- symmetric flux scans;
- the radial window;
- the short-torus stabiliser.

A hexagonal de Sitter vacuum needs a different construction, not a modification of this one.

## 2. The K3 instanton split for the E6 content (9,0)

Nine 56 hypers of E7 need an SU(2) bundle with n₅₆ = k/2 − 2 = 9, i.e. k = 22, in the first E8. The remaining 2 units can sit in the second E8
as a U(1) line bundle L with −c₁(L)²/2 = 2. That breaks E8 to E7 × U(1), with 56 hypers of charge 1 numbering −c₁²/2 − 2 = 0 and charged
singlets numbering −(2c₁)²/2 − 2 = 6 (index theorem on K3). **The total instanton number is 24 with no five-branes.** The Green–Schwarz
check of the extra E7 × U(1) sector (sign conventions for E7 coefficients) is not done here.

## 3. The S hierarchy recorded as an input

Mechanisms excluded across Passes 13031–60:
- equal steps;
- Gaussian (Landau) and exponential (bulk-mass) localisation;
- the hexagonal-point expansion (non-Hermitian refit, χ² ≥ 624);
- the radiative α_s match (family-coupling running, the supersymmetry conflict).

The draft states S as an input, with the profiled steps 6.269 ± 0.025 and 6.096 ± 0.027 and the step ratio 0.973 ± 0.007 as the target for
any future mechanism.

## Not done this pass

The nonlinear closure of the lattice gravity (with the lapse field) and a full draft read-through. Context limits; next pass.

This is not a theory of everything.
