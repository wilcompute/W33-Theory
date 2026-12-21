# Pass 13041: the selection amplitudes are real, in ratio √3, and set to about 7%, so the factor 3 is an input in this realisation; Green–Schwarz positivity holds

Claude track, 21 December 2026. Follows [Pass 13040](PASS13040_ROUND.md). Script: `toe_pass13041.py`, data `data/toe_pass13041.json`.
No new parallel commits.

## 1. What the "imaginary" coefficient is

The odd profile of Passes 13038–40 is f_odd = 2i·s(x) with s a real sine sum. So c = −1.481i is just a real sine amplitude κ:

| partner | required κ (coupling Y₀ + κY_s) |
|---|---|
| Δ (pure +3) | −2.96150 |
| D (pure A) | −1.70982 |
| ratio | **1.732051 = √3** (exact to 6 digits) |

No CP or Z4 symmetry is involved. The √3 is geometric, from the sine coordinates (0.3535, 0.2686) and plain ones (0.6044, 0.7954). An SO(10)
Clebsch would have to supply it if one vacuum fed both partners. The candidates (B−L on D: 2/3; T3R on Δ: 1/2) are rational, so a single
Σ cannot.

**Tuning.** With Δ pure, the fitted factor 3.007 ± 0.023 holds for κ_D in [−1.767, −1.647], a window of **7%**. Mild, but it makes the
factor 3 an **input** of this realisation, not a prediction. That downgrades the claim of Passes 13026–37, where 3 = |E[2]| − 1 looked
forced. The forcing argument (only E[2] gives 3 : −1) still stands. What fails is that the natural couplings do not reach the pure
eigenspaces.

## 2. Roles in the passing 6D content (3, 7, 3)

One natural reading, not derived:
- **45s:** X̃ (up partners), Σ along B−L (D-side sine), and a third Σ′ along T3R. The third 45 is exactly what a separate Δ-side
  sine needs, since B−L vanishes on Δ and T3R on D.
- **16s:** ψ, φ, φ̄ and two vector-like 16 + 16̄ pairs.
- **10s:** the partner X and two more, e.g. a Higgs 10 pair.

With Σ and Σ′ separate, κ_D and κ_Δ are independent VEV ratios. Their √3 relation then has to come from the potential. Not studied.

## 3. Point-localised couplings do not select

A brane field at a point couples to all four triplets:

| point | +3 | A | B | C |
|---|---|---|---|---|
| origin, fixed (⅔,⅓), fixed (⅓,⅔) | 0.243 | 0.324 | 0.062 | 0.370 |
| third-torus fixed points | 0.253 | 0.231 | 0.340 | 0.176 |
| half period | 0.243 | 0.309 | 0.280 | 0.168 |

A single localised top partner therefore mixes with every sector. It has to be a bulk field with its own clock charge (Pass 13033), or
come in an orbit of points.

## 4. Green–Schwarz positivity

For every passing content of Pass 13040 a vector j with j·j > 0, j·a < 0, j·b > 0 exists: (1,1) in the even lattice, (−6,−5) in the
odd one. The flux U(1) is still not included.

## Status

- **Clarified:** the selection is two real amplitudes in ratio √3, each set to about 7%. In this realisation the factor 3 is an input.
  E[2] uniqueness still holds.
- **Checked:** Green–Schwarz positivity holds.
- **Excluded:** point-localised selection.
- **Open:** a dynamical reason for the amplitudes, the flux U(1) in the anomaly, and the S hierarchy.

This is not a theory of everything.
Superseded in part by [Pass 13042](PASS13042_ROUND.md): with the families on the half-period quotient the selection is exact and needs no amplitude.
