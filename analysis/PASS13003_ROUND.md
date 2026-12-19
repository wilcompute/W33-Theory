# Pass 13003 — Four size ratios are powers of 3; eleven settings now describe eighteen numbers; predictions frozen

> **Withdrawn in part by Pass 13004.** The powers of 3 fail with running lepton masses, and the chance estimate below ignored correlated errors. Sections 2 to 5 stand.

Claude track. Scripts: `analysis/toe_pass13003_{predict,modes,democratic,tilt,sizes,three,point1,freeze}.py`. Data: `data/toe_pass13003_*.json`. Test: `tests/test_toe_pass13003.py`.
**Frozen predictions: [CP2_PREDICTIONS.md](CP2_PREDICTIONS.md).**

## 1. Sizes: powers of 3 between points 1 and 3

In version 3, with the flux rule and phases taken from point 1, the ratio (size at point 1)/(size at point 3) is

| | up | down | charged lepton | neutrino |
|---|---|---|---|---|
| exponent of 3 | 7.005 ± 0.063 | 1.969 ± 0.042 | 4.007 ± 0.044 | −1.993 ± 0.023 |
| integer | **7** | **2** | **4** | **−2** |

**How it was found.** A scan for one common unit in all eight size ratios gave a unit of 1.098 = ln 3 with integers (7,3; 2,2; 4,1; −2,−1). Imposing all eight **fails** (χ² = 608 for 16; with a free unit 291 for 15). The four ratios that involve point 2 are not integers: 2.85, 2.16, 1.07, −0.83. Only the four of points 1 and 3 remain.

**Checks.**
- Stable for coupling x = 0.5 to 0.7 (changes below 0.03) and heavy scale 2·10¹⁶ to 1.3·10¹⁷ GeV (below 0.01).
- Needs the phase convention of point 1: with point 2 the neutrino exponent is −1.92. That convention had been chosen before, because the flux rule needs ⟨1|3⟩ real (Pass 13002).
- Version 12 does not show it (7.37, 2.02, 4.27).
- **Imposed in the joint fit: χ² = 16.2 for 12 (p = 18%)**, against 11.3 for 8 without it. Excess over free CKM: 8.9 for 7 (p = 26%).

**Chance.** Random ratios of similar size come this close to integers in 3 of 10⁵ cases for base 3, any pair of points, two versions; and in **4 of 10⁴ cases when twelve bases are also allowed**. In addition, several dozen patterns have been tried in this series of passes, most of which failed. With a factor of 40 for that, the chance is **about 1–2%**. This is the strongest size pattern found so far. It is not proven.

**Left-out tests** (one input removed, then predicted; 11 settings):

| | predicted | measured |
|---|---|---|
| γ | 63.6° ± 0.3° | 63.2° ± 2.3° |
| sin²θ₁₂ | 0.309 ± 0.003 | 0.304 ± 0.006 |
| sin²θ₁₃ | 0.0210 ± 0.0022 | 0.0224 ± 0.0006 |
| sin²θ₂₃ | 0.471 ± 0.005 | 0.480 ± 0.030 |
| Δm²₂₁/Δm²₃₁ | 0.0302 ± 0.0011 | 0.0296 ± 0.0004 |
| m_c/m_u | 508 ± 18 | 502 ± 25 |
| m_s/m_d | 20.8 ± 0.4 | 20.1 ± 0.4 |
| α | 93.5° ± 0.2° | 84.1° (+3.7/−3.0); ρρ alone 92° |

These are not independent of the pattern's discovery, which used the same data.

**Meaning: open.** Powers of one number at two points are what a charged field gives if its value at point 1 is three times its value at point 3 and the sectors carry charges 7, 2, 4, −2 (a Froggatt–Nielsen mechanism in the extra dimensions). One such field cannot also give the ratios at point 2, since those are not in the proportion 7 : 2 : 4 : −2.

**Relation to earlier work.** Pass 12996 noted lepton/down = (9, −1/3, 1) and Pass 12997 excluded it. The factor 9 = 3⁴⁻² at point 1 is part of the present pattern; the factor at point 2 is not.

## 2. One phase convention

Phases from point 1 now serve the neutrino masses, the flux rule and the powers of 3. Then **|δ| = 10° ± 1°**.
A convention without a special point (each side of the triangle carries a third of the flux phase) was tested with its consequence fixed in advance, an angle of 90° + ⅔ψ ≈ 92.3°. It fits worse: 17.8/8 (version 3) and 15.0/8 (version 12), against 11.3 and 12.7. Not adopted.

## 3. Fermions for the right angle

A four-dimensional mode that feels the real tangent space at point 2 needs two triplets, 3 and 3̄. **The model has them: the neutral partners N and N′ of L and L^c.** With two neutral singlets at points 1 and 3:

- If N and N′ vanish at point 2 (a boundary condition), the one-loop energy has its minimum on the flux rule (93.25°, grid 0.25°). To beat the neutrino-partner loop tenfold the coupling mass must exceed 3.6·10¹⁶ GeV, below 1/ρ ≈ 10¹⁷ GeV.
- With a finite mass at point 2 below the cutoff, the pair force returns and the minimum runs away from 93°. The "natural units" robustness of Pass 13002 does not carry over, because the couplings contain the small distances.
- If the phases of the couplings can relax freely, the angle is no longer fixed.

So the mechanism is possible but needs a boundary condition and fixed phases. The boundary condition has not been reconciled with the finite neutrino size at point 2 used in the fit.

## 4. Tilting the points

One octet plus one triplet, random CP-conserving potentials: of 172 bounded cases one has all three points tilted and breaks CP, and its overlaps are far from the data. A generic potential does not do it.

## 5. α

With α from ρρ alone (92.6° ± 4.6°), the fits without powers of 3 give 5.2/8 (version 3) and 4.6/8 (version 12).
