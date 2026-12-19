# Pass 12992 — SO(10) breaking supplies the opposite sign of the local coupling; neutrinos need their own points

> **Superseded by Pass 12993.** The parity-odd B−L source violates the θ̄ limit by 6–1600 in a logarithmic estimate. The opposite sign is not required by the data. A (B−L)² source fits and keeps parity.

Claude track. Scripts: `analysis/toe_pass12992_{bl,odd}.py`. Data: `data/toe_pass12992_*.json`. Test: `tests/test_toe_pass12992.py`.

## 1. Origin of the sign

A vev of the SO(10) adjoint along B−L couples to each partner's charge: U +4/3, D −2/3, E −2. **The couplings of up and down partners are then opposite, in the ratio 1 : −1/2, with no choice left.** B−L is odd under left-right exchange, so the right-handed coupling is x_R = 1 − s where x_L = 1 + s.

| version | s_u | χ² |
|---|---|---|
| **B−L, odd under parity, 1 : −1/2** | **2.6%** | **0.16** |
| B−L charges, even (control) | 2.5% | 0.20 |
| 1 : −1, odd | 1.9% | 0.16 |

Angles 34.6°, 92.6°, 21.8°. |V_us| 0.225, |V_cb| 0.0437, |V_ub| 0.0039, |V_td| 0.0091, sin δ 0.92.

- **The sign is now explained, the size is not.** The data do not distinguish the ratios 1 : −1/2 and 1 : −1.
- Four parameters describe four independent quantities, so this is still a fit of the mixing.
- **θ̄ = 0 at tree level survives** x_L ≠ x_R: Y = X_L M⁻¹ X_R is a product of Hermitian matrices, so its determinant is real. **Loop corrections to θ̄ with x_L ≠ x_R were not computed.** This is the main risk: the B−L vev breaks parity in these couplings by 2–5%.
- Earlier fits with a distant starting point stopped at χ² = 42 in the control. The χ² values 17 and 29 for "up only" and "down only" in Pass 12991 may therefore be too high.

## 2. Leptons on the same triangle

Charged leptons have no freedom left except signs. Neutrino masses from the same points:

| points used | χ² |
|---|---|
| two (any pair) | > 13,000 |
| three, complex weights | 134–140 (sin²θ₁₂ 0.41 against 0.31, sin²θ₂₃ 0.62–0.63) |

**The quark triangle does not give neutrino mixing.** Neutrinos need points of their own, in line with Pass 12986.

## 3. Range of the neutron EDM

24 refits of the 1 : −1 even version, with inputs and partner masses varied: median 3·10⁻²⁷, 5–95% range 3·10⁻²⁸ to 4·10⁻²⁷ e·cm. Not recomputed for the parity-odd version.

**Next:** loops with x_L ≠ x_R; the size of s; the angles; relations among the six point masses. Not a theory of everything.
