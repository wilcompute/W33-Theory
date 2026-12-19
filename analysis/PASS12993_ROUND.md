# Pass 12993 — The B−L source is dead; its square works: ratio 4 : 1, parity intact, neutron EDM near 8·10⁻²⁷

Claude track. Scripts: `analysis/toe_pass12993_{kill,even}.py`. Data: `data/toe_pass12993_*.json`. Test: `tests/test_toe_pass12993.py`.

## 1. The parity-odd source of Pass 12992 fails

With x_L = 1 + s and x_R = 1 − s the left and right two-loop contributions to θ̄ add. Logarithmic estimate with unit coefficient: θ̄ = 7·10⁻¹⁰ (only the light top partner) to 2·10⁻⁷ (two lightest up partners), **6 to 1600 times the limit**. Unless the uncomputed coefficient is below 10⁻¹–10⁻³, the B−L explanation is excluded.

## 2. Only the difference s_u − s_d matters

Parity-even couplings (x_L = x_R), ratio s_d/s_u varied:

| s_d/s_u | χ² | s_u | s_u − s_d | \|d_n\| (e·cm) |
|---|---|---|---|---|
| −2 | 0.2 | 1.2% | 3.7% | 2.0·10⁻²⁷ |
| −0.5 | 3.1 | 2.5% | 3.7% | 4.0·10⁻²⁷ |
| 0 | 4.0 | 3.8% | 3.8% | 5.9·10⁻²⁷ |
| **+0.25** | **0.16** | **5.1%** | **3.8%** | **7.8·10⁻²⁷** |
| +1 | 430 | – | 0 | – |

χ² values of a few are not fully converged (ratios −1 and −4 stopped at 11; −1 reached 0.2 in Pass 12992). At −0.25 the fitter found a different solution with s_u = 49%, which is discarded.

**Correction to Passes 12991–12992.** "The data pick the opposite sign" was wrong. Equal couplings fail only because their difference is zero.

## 3. A source that fits: (B−L)²

An operator quadratic in the B−L vev couples as the square of the charge: U 16/9, D 4/9. **The ratio is exactly +1/4, it is even under left-right exchange, and it fits with χ² = 0.16.** Being parity even, it keeps x_L = x_R, so the suppression of θ̄ applies.

**Prediction: |d_n| ≈ 8·10⁻²⁷ e·cm**, about 2.3 times below the present limit of 1.8·10⁻²⁶. n2EDM aims at about 10⁻²⁷. One solution, partner masses 0.76 and 79 v′, gauge terms estimated: order of magnitude. A null result at 10⁻²⁷ would put this version under strong pressure.

**Open:** the size 5.1%; why the linear term in B−L is absent (needed, and natural only if the vev enters in pairs); the three angles. Mixing is fitted with four parameters for four quantities. Not a theory of everything.
