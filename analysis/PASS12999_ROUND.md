# Pass 12999 — Two quark CP angles never used before split the two versions of the model: α decides; pair forces can never prefer 90°

Claude track. Scripts: `analysis/toe_pass12999_{triangle,noalpha,forces}.py`. Data: `data/toe_pass12999_*.json`. Test: `tests/test_toe_pass12999.py`.

## 1. Out-of-sample test with sin 2β and α

The fits of Passes 12994–12998 used |V_us|, |V_cb|, |V_ub| and γ. They never used sin 2β or α. Direct values, [PDG 2026 review](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf): sin 2β = 0.710 ± 0.011, α = 84.1° (+3.7/−3.0). New LHCb combination ([arXiv:2611.26449](https://arxiv.org/abs/2611.26449)): **γ = 63.2° (+2.3/−2.2)**; the older world average is 66.4° ± 2.8°.

**Prediction from everything except the three angles, both patterns imposed:**

| | sin 2β | α | γ |
|---|---|---|---|
| measured | 0.710 ± 0.011 | 84.1° (+3.7/−3.0) | 63.2° ± 2.3° |
| version 12 | 0.787 ± 0.021 (**3.2σ off**) | 92.0° ± 0.4° | 62.0° ± 1.1° |
| version 4 | 0.768 ± 0.022 (**2.4σ off**) | 95.5° ± 0.4° | 59.4° ± 0.9° |

**The test is not passed cleanly.** γ agrees; sin 2β comes out too high.

**Refit with all six CKM numbers** (loops on, x = 0.6; 20 numbers in total). The inputs disagree slightly among themselves: the Standard Model with a free CKM matrix has χ² = 6.8 for 2, mostly from α, since the measured angles sum to 173° with the PDG value of γ.

| | χ² | probability | excess over Standard Model | without α |
|---|---|---|---|---|
| version 12, both patterns | 19.0 / 6 | 0.4% | 12.1 / 4 (1.6%) | 14.6 / 5 (1.2%) |
| **version 12, right angle only** | **11.6 / 5** | **4.1%** | **4.8 / 3 (19%)** | 7.2 / 4 (12%) |
| version 4, both patterns | 16.7 / 6 | 1.0% | 9.9 / 4 (4.2%) | **7.0 / 5 (22%)** |
| version 4, right angle only | 15.8 / 5 | 0.8% | 8.9 / 3 (3.0%) | 6.0 / 4 (20%) |

**Reading.**
- Version 12 survives only without equal down sizes: d₁/d₂ ≈ 0.91.
- Version 4 keeps both patterns, but only if the measured α is wrong by about 3σ.
- The right angle alone costs nothing significant in version 12.

**Sharp predictions after the refit:**

| | version 12 | version 4 |
|---|---|---|
| α | 91.8° ± 0.4° | 95.6° ± 0.4° |
| γ (γ itself left out) | 65.1° ± 0.6° | 61.3° ± 0.6° |

These replace the γ values 62° and 60° of Pass 12998, which did not know sin 2β. The current γ lies exactly between. **A measurement of γ or α to 1° separates the versions, and α below 89° would exclude both.** Neutrino predictions do not move: |δ| = 13–15°, Σm_ν = 59.4–59.5 meV, m_ββ = 2.8 meV.

## 2. Forces on the triangle

- CP² looks the same from every pair of points at a given distance. So **every pair force, classical or quantum, knows the turning angle only through the 1–3 distance**, which changes steadily from 0.60 ρ to 0.33 ρ as the angle goes from 0° to 180°. Pair forces can reach 90° only by accident.
- Partner loops are negligible: their angle-dependent energy is 9·10⁵⁹ GeV⁴, below 10⁻⁸ of (1/ρ)⁴. The CP-even energy that Pass 12998 worried about is therefore not the loops, but any classical pair force between points 1 and 3.
- **Besides the CP-odd energy of Pass 12998, the right angle needs one thing: (almost) no force between points 1 and 3.** Branes whose tension equals their charge have that property when their charges have the same sign. Total charge on CP² must vanish, so three charged branes must be of the type (q, −2q, q) up to relative sizes: **one point must be the odd one out.** If it is point 2, points 1 and 3 can be force-free, and point 2 is singled out as the corner with the special angle.

This is a consistent sketch, not a derivation. The balance holds in flat space; at a distance of 0.48 ρ, curvature corrections of order (0.48)² ≈ 0.2 are expected, above the 10% allowed. The three-body CP-odd energy has not been computed.

## 3. Why flux 5?

The flat flux satisfies n² = 36 ĝ²/λ, with ĝ the hidden coupling and λ the 8D vacuum energy in 8D Planck units. **With both of order one, n ≈ 6.** If ĝ and λ are drawn within a factor of two of 1, the nearest odd flux is 3 in 21% of cases, **5 in 29%**, 7 in 21%, 9 in 15%. A small number of families follows from numbers of order one, and three is the single most likely outcome. This prior is a choice: within a factor of three, flux 3 leads (25% against 18%). The fine tuning of λ remains.

## 4. Strength of the hidden force

If the hidden U(1) is part of one unified 8D gauge force, its charge is ±1 on all 16 states of a family and the normalised coupling is **g_X = g_U/√8 = 0.19**. Then:

| 1/ρ | g_F | vacuum decay action | M₈ρ |
|---|---|---|---|
| 2.2·10¹⁷ GeV | 0.37 | 3.7·10³ (safe) | 1.7 |

The apparent mismatch between the hidden force and the known ones is then a factor √8 from normalisation. No unified group containing this U(1) has been constructed, and 1/ρ comes out above the 6·10¹⁶ GeV where the couplings meet.

## 5. The equal pair

ln(size 1/size 2) is 4.7 (up), 0 (down), 3.4 (charged lepton), −0.9 (neutrino). No combination of B−L and right-handed isospin gives these (misses of 2.2 each). No swap symmetry exists either: point 3 is 0.48 ρ from point 1 and 0.21 ρ from point 2. With section 1, the simplest reading is that **the equality is accidental or only approximate.**

Open: the sizes, the CP-odd three-body energy, λ, the light Higgs.
