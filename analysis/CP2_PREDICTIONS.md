# Frozen predictions of the CP² three-point model (Pass 13003, 2026-12-19)

Do not edit the numbers. Later passes may add rows under "Log" only. If the model changes, freeze a new table and keep this one.

**Model A (frozen rules):** version 3 of the sign choices; flux rule (right angle at point 2 with phases along side 1–3); real Majorana sizes with phases taken from point 1; ratios of the sizes at points 1 and 3 equal to 3⁷ (up), 3² (down), 3⁴ (charged lepton), 3⁻² (neutrino). 11 settings for 18 independent numbers.
**Model B (weaker):** the same without the powers of 3 (15 settings).

| quantity | A | B, version 3 | B, version 12 | today | the model fails if |
|---|---|---|---|---|---|
| γ | **63.6° ± 0.3°** | 63.8° ± 0.6° | 62.4° ± 0.5° | 63.2° ± 2.3° (LHCb) | measured to ±1° or better and more than 3σ away |
| α | **93.5° ± 0.2°** | 93.2° ± 0.4° | 94.8° ± 0.3° | 84.1° (+3.7/−3.0); ρρ 92° | measured to ±1.5° or better and below 89° |
| sin 2β | 0.719 ± 0.006 | 0.721 ± 0.008 | 0.714 ± 0.008 | 0.710 ± 0.011 | below 0.69 or above 0.75 at ±0.005 |
| sin²θ₂₃ | **0.472 ± 0.005** | 0.470 ± 0.006 | 0.475 ± 0.005 | 0.48 ± 0.03 | upper octant established at 3σ |
| sin²θ₁₂ | 0.308 ± 0.003 | 0.310 ± 0.004 | 0.308 ± 0.004 | 0.304 ± 0.006 | JUNO finds it outside 0.298–0.318 |
| \|δ\| (leptons) | **10° ± 1°** (that is, 10° or 350°) | 9.8° | 10.0° | near 207°, 3σ range contains 350° | 350° and 10° both excluded at 3σ |
| ordering | normal | normal | normal | normal preferred | inverted ordering established |
| Σm_ν | 59.4 ± 0.3 meV | 59.4 | 59.3 | below about 60–120 meV, by analysis | cosmology and oscillations agree on a value above 70 meV |
| m_ββ | 2.7 meV | 2.7 | 2.8 | below 30–120 meV | any signal above 8 meV from light neutrinos |

The errors are from the fit. Two-loop running and finite matching are not included; allow about the same again.

**Most exposed prediction:** δ. Present global fits lean towards 207°, away from both 10° and 350°.

## Log

- **Pass 13004 (2026-12-19). Model A is withdrawn.** It failed an internal check, not a new measurement: with published running masses (arXiv:2510.01312) the powers of 3 are excluded (χ² = 40.7 for 12). Its column stays for the record and must not be counted as a success if it comes true.
- **Pass 13004. Model B stands.** With the same published inputs its values move by less than its errors (γ 63.9°/62.5°, α 92.9°/94.7°, \|δ\| 9.6°/9.9°). δ had not been part of its χ²; including NuFIT 7.0 at 350° adds 4 to 7.
- **Pass 13005 (2026-12-19).** Model B is in tension (p 4–5% with δ). A separate, weaker statement is added, not a change of Model B: **with free neutrino phases the three-point model still forbids δ = 60°–150° and requires Σm_ν ≈ 102–107 meV if δ = 180°–210°, 62–65 meV if δ = 240°–270°, about 59–60 meV if δ is near 0°.**
