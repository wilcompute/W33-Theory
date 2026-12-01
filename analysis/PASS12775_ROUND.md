# Pass 12775 round (Claude track)

## 1. No balanced SM code among parity-of-signs checks
Checks c·b_S, where b_S(i) is the parity of any nonempty subset S of site i's five spinor signs (31 functions; sign bits are |S| = 1). Weights are c = −w5 or c = 1. Over every valid 4-subset the census is the same for both weights: (dA, dB) = (1, 3) in 8400 cases and (3, 7) in 13440 cases. Balanced: **0**. The unbalanced logical weights are therefore not a quirk of the sign-bit choice. Any check built from spinor parities leaves the SM vertex code Higgs-side. (`explore_pass12775_round.py`)

## 2. Potts finite-size table (twisted Z3 clock model, Pass 12774 reduction)
| torus | V | g*/J | steepness abs(dr/dg) at g* |
|---|---|---|---|
| 2x2 | 4 | 2.362 | – |
| 2x3 | 6 | 2.366 | – |
| 2x4 | 8 | 2.390 | 0.359 |
| 2x5 | 10 | 2.404 | 0.356 |
| 2x6 | 12 | 2.410 | 0.352 |
| 3x3 | 9 | 2.559 | – |
| 3x4 | 12 | 2.614 | – |
| 3x5 | 15 | still running when committed | |

In the 2xL strips, g*/J converges (increments 0.024, 0.014, 0.007) and the steepness stays flat or falls slightly. That is the behaviour of a quasi-1D crossover; a first-order jump would make the steepness grow ∝ V. The jump in g*/J happens between strip width 2 and width 3, so the 2D limit sits above about 2.6 J. This table cannot test whether the transition is first-order: that needs widths of 3 or more, which is beyond exact diagonalisation here.

## 3. Multiplet population transfer (Golay, h/K = 0.3)
Start from the product state |f_a⟩ and Trotter-evolve.
| dt | fitted δ | amplitude | two-qutrit gates to the first maximum |
|---|---|---|---|
| 1.6 | – | 0.000 | – |
| 0.8 | – | 0.001 | – |
| 0.4 | 1.25e-3 (−21 %) | 0.55 | 2.0e5 |
| 0.2 | 1.58e-3 | 0.43 | **3.2e5** |

- Coarse steps (dt ≥ 0.8) suppress the transfer completely: the Trotter error detunes the fourth-order resonance.
- At dt = 0.2 the fitted δ is within 5 % of the perturbative 1.5e-3, and the cost is 3.2e5 gates, about half the Ramsey cost (6.7e5). No entangled state preparation is needed.
- Transfer peaks at about 0.5, not 1, because f_a is coupled to more than one partner at fourth order.

## 4. Colour-twist rule including baryon number
For each colour twist w1–w3 (one colour sign dropped from the checks), the gauge-neutral weight-3 logicals are:
- **Top class 169/32:** the holomorphic L Q d^c N (×2) and d^c d^c u^c N (×2), i.e. O_uddN, the ΔB = 1 operator; s-pattern (1,3,4) in the twisted code, corrected in Pass 12776. Their antiholomorphic conjugates are also top class.
- **Lowest class 27/8:** every mixed-chirality invariant (Q Q ~d^c ~N, e^c u^c ~d^c ~N, …).

For the electroweak twists w4 and w5, the top class holds the holomorphic L L e^c N and L Q d^c N. The selection rule "holomorphic ⇒ top class" therefore holds under all five twists, and it puts the baryon-violating operator in the top class too.

## 5. Figure
The portal-band figure on the map page now carries the Pass 12769 single-window estimate (λx = 0, |λ78| ≤ 0.02) as an overlay. It was checked at desktop and phone width.

## 6. Cross-check of the other track's balanced SM code (2026-12-01 note, §7)
The other track appends a fifth check r = c − a, with a = (1,2,1) on sites 0, 13, 14. This gives r weight 14, so the check is not a function of the spinor signs, consistent with §1. Running it through the Pass 12774 statistics (`explore_pass12775_balanced_check.py`) reproduces their numbers exactly:
- dA = dB = 3
- C_m = 4, C_J ∈ {11/90, 11/80, 3/16, 1/4, 1/3, 1/2}
- g_m/J between 8 and 32.7

The original SM code, by contrast, gives (3, 7) and C_m = 66.57. The minimum of 8 is about 3× above every finite-size crossover value in §2, up to 2.61 at 3x4, so the code is **deconfined in the perturbative regime** whatever the 2D extrapolation turns out to be. The remaining cost is locality: a weight-14 check is a 14-body vertex term.

## Corrections
None to earlier passes.

> Corrected in Pass 12777: with class-sum C_J the other track's balanced 15-qutrit code has g_m/J = 0.98 -- not deconfined (section 6 withdrawn).
