# Pass 13047: orientifold charge balance carries over to the hexagonal base; Landau-level couplings cannot give the equal-step S hierarchy; the wall Wilson lines supply the second momentum; the shape modulus is heavy

Claude track, 21 December 2026. Follows [Pass 13046](PASS13046_ROUND.md). Script: `toe_pass13047.py`, data `data/toe_pass13047.json`.
No new parallel commits.

## 1. Charge balance on the hexagonal base

The 180° rotation of a hexagonal base has 4 fixed points, and so does that of a second hexagonal torus (u, v). With the interval point that
makes 16 covering sheets of charge −q/2, the same count as arXiv:2612.30255. Gauss's law gives N c₀ = −32: c₀ = −8 at twist 4 (integer),
−4 at 8, −2 at 16, −1 at 32, but **−8/3 at twist 12**, not allowed. So the twist-4 cover (partners, Pass 13045) is consistent with the
orientifold charge, and the twelve flux units must come from fibre charge 3, not from twist 12.

## 2. Can Landau-level couplings make the S hierarchy?

Couplings of lowest-Landau-level modes to a field at a point, |ψ_j(0)|, on the hexagonal torus:

| flux | distinct values | first log steps | ratio of steps |
|---|---|---|---|
| 3 | 2 (one at a vortex zero) | 38 | — |
| 9 | 5 | 0.60, 1.21, 1.81 | 2.0 |
| 12 | 7 | 0.23, 0.68, 1.13 | 3.0 |
| 27 | 14 | 0.20, 0.40, 0.61 | 2.0 |
| **fitted S** | 3 | **6.27, 6.09** | **0.97** |

Gaussian overlaps give log steps growing linearly (ratios 2 or 3), because the exponent is quadratic in position. The fitted S has
**equal** steps, so this mechanism is excluded, independently of the overall scale. Equal steps need an exponent linear in an integer, for
example e^{−nT} from wrapped objects or e^{−μL} with L in arithmetic progression. Pass 13025's e^{−2π} remains a numerical coincidence
until such a mechanism is found.

## 3. The second momentum comes from the wall

Pass 13046 required a second momentum for three families under the orientifold. On a bifundamental of the E6 wall, the Wilson lines
(D⊗D̄, S⊗S̄) give all nine Z3² characters (Pass 13043). The 180° rotation acts on the wall's u, v as J in each factor, (a,b) → (−a,−b). Only
the trivial character is fixed. The other **8 form 4 pairs**, each carrying fractional momenta (a/3, b/3) that the rotation pairs. So the
wall bundle of the paper **automatically provides the second momentum** for 8 of 9 components. Only the character-(0,0) component needs
an integer momentum.

## 4. Mass of the shape modulus

With V″ ~ κ N_eff M_c⁴ from the Casimir sums (Passes 13035–38) and the standard kinetic term, m_τ ~ 2 Im τ √(κN_eff) M_c²/M_Pl:

| M_c (GeV) | m_τ (GeV), κN_eff from 0.01 to 1 |
|---|---|
| 10¹⁶ | 7e12 – 7e13 |
| 10¹⁷ | 7e14 – 7e15 |
| 10¹⁸ | 7e16 – 7e17 |

The modulus is far too heavy to mediate a fifth force, so the matter–shape coupling of Pass 13040 has no low-energy gravitational
signature. This is an order-of-magnitude estimate.

## Not done

- Integer flux search for the de Sitter window (needs the paper's full coefficient formulas).
- Explicit construction of the wall in the hexagonal geometry.

## Status

- **Consistent:** charge balance at twist 4 (twist 12 excluded).
- **Excluded:** Landau overlaps as the source of S (step ratios 2–3 vs 0.97).
- **Supplied by the wall:** the second momentum, for 8 of 9 characters.
- **Heavy:** the modulus.

This is not a theory of everything.
