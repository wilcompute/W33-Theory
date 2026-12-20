# Pass 13019 — Twisted light can supply the missing charge; the proton prediction is softer than claimed

Claude track. Scripts `analysis/toe_pass13019_{thresholds,light,more}.py`, data `data/toe_pass13019_*.json`, test `tests/test_toe_pass13019.py`.

## 1. The electron charge from light

**The idea that light is the source is the user's.** The "electron charge" needed in Pass 13017 is not an electric charge of the universe, which stays neutral. It is an excess of right-handed electrons over their antiparticles, 8·10⁻¹⁰ per unit of entropy. The photoelectric effect moves existing electrons and cannot create an excess. The chiral anomaly can: hypercharge fields with a net twist (helicity h) create right-handed electrons, n_eR = −(alpha_Y/2 pi) h.

| at T = 3·10⁵ GeV | value |
|---|---|
| helicity needed, h/s | 4.6·10⁻⁷ |
| share of the energy density, shortest wavelength that survives | **1.7·10⁻¹²** |
| same at the horizon size | 10⁻¹⁹ |
| condition for survival | wavelength above about 2·10⁵/T, otherwise the field diffuses and the charge goes back |
| relic magnetic field today | **10⁻¹⁷ gauss on 0.002 pc** (turbulent scaling assumed) |
| source in a hot plasma | a CP-odd scalar with phidot/f ≈ 900 GeV, f below 8·10⁸ GeV |

- **Prior art.** Wash-in leptogenesis with such fields from axion inflation: [arXiv:2210.06412](https://arxiv.org/abs/2210.06412). New here is only the match with the right-handed neutrinos and the low temperature of this model.
- **The window is wider than in Pass 13018.** [arXiv:2501.07634](https://arxiv.org/abs/2501.07634) lowers the minimal right-handed neutrino mass to 7 TeV. The neutrino fit gives 2·10⁵ GeV.
- **Open:** which field makes the twist. The B − L field is CP-odd but sits at 10¹⁶ GeV, so its scale f does not fit the hot-plasma condition. Production before the plasma forms is not limited this way and was not computed. The sign of the matter excess is not predicted.

So the hole is now a question about one field, with an energy cost that is negligible.

## 2. Correction to Pass 13018: the proton lifetime

Pass 13018 set all thresholds at the unification scale to zero. Now the two heavy gauge bosons may have different masses (ratio r between 1/8 and 2), M_t and alpha_s vary within errors, and further thresholds are random with width s in 1/alpha. Conditional on all other conditions of the cool scenario:

| s | median lifetime (years) | 16% to 84% | within Hyper-K reach |
|---|---|---|---|
| 0 | 7·10³⁴ | 3·10³⁴ to 2·10³⁵ | **69%** |
| 0.5 | 2·10³⁵ | 4·10³⁴ to 2·10³⁶ | 44% |
| 1 | 7·10³⁵ | 7·10³⁴ to 4·10³⁷ | 26% |
| 2 | 2·10³⁷ | 2·10³⁵ to 10⁴⁰ | 13% |

Without dark matter: 7 to 8% within reach.

- **The narrow strip was an artefact of zero thresholds.** With r free, every M_D from 10⁵ to 3·10⁷ GeV works at the central inputs, and M_t is no longer tied to alpha_s within 0.1 GeV.
- What remains: dark matter in a 10 makes proton decay at Hyper-K 2 to 9 times more likely than without it. A null result does not exclude the model.
- The hot scenario of arXiv:2407.01696 needs thresholds of at least 0.5 to 1.

## 3. Strong CP: the remaining diagrams

Diagrams with one gauge and one scalar loop need two segments that depend on the up-type matrix. With one segment the flavour trace is exactly zero (checked, 10⁻²⁰). With two segments, bounds for the fitted matrices, ten diagrams each, worst momenta:

| loops | bound on theta |
|---|---|
| scalar + scalar (Pass 13018, computed) | 3·10⁻¹² |
| gauge + scalar | **2·10⁻¹¹** |
| gauge + gauge | 7·10⁻¹⁴ |

Limit 1.2·10⁻¹⁰. All two-loop classes are now computed or bounded.

## 4. Toward gravity: what E8 offers and what is missing

E8 contains SO(10) × SU(4) with 248 = (45,1) + (1,15) + (10,6) + (16,4) + (16-bar,4-bar) (known; also used in earlier passes such as PASS12089). With 4 = 3 + 1:

- three families and the Higgs 16 sit in **one** multiplet,
- the coupling family × Higgs × 10 is family-universal by SU(3). Universality is exactly what keeps strong CP safe (Pass 13017),
- **missing:** three 45s (there is one), the small coupling x_d = 0.009, chirality, and the 45 and 54 vacua. So E8 in this simple form does not contain the model.

A numerical remark: the coupling family × Higgs × 45 is of gaugino type. If the top's partner were the SO(10) gaugino, x_U would equal the unified gauge coupling, **0.544**. The fits use 0.55, and the allowed range is about 0.51 to 1. It gives M_t = 172.7 ± 0.3 GeV. This is at the edge of the allowed range where the value was chosen by hand, so it is a hint to follow and not evidence.

Gravity itself is not addressed by this model.

## 5. Attack on our own strip

| weakness | result |
|---|---|
| zero thresholds | decisive: strip disappears (section 2) |
| lower bound on nu_R mass | no problem, 7 TeV |
| source of the charge | possible with light, field unknown (section 1) |
| match of the parity scale with the neutrino fit | one of four solutions, weak |

The review by the other track has not been made.
