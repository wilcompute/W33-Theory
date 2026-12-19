# Pass 13004 — The powers of 3 are broken; the flux rule survives published inputs; the neutrino CP angle is now the decisive test

Claude track. Scripts: `analysis/toe_pass13004_{break,published,delta}.py`. Data: `data/toe_pass13004_*.json`. Test: `tests/test_toe_pass13004.py`.

## 1. The powers of 3 fail

Pass 13003 found size ratios 3⁷, 3², 3⁴, 3⁻² between points 1 and 3 and built the frozen Model A on them. This pass tried to break that. Two inputs were wrong or missing:

- **Lepton masses.** m_μ/m_e = 207 and m_τ/m_μ = 16.8 are pole values. Running values at 9·10¹⁰ GeV are **210.7 and 17.0** (published table, [arXiv:2510.01312](https://arxiv.org/abs/2510.01312)).
- **B−L gauge loops.** The operators left behind by heavy partners run differently from the partner masses, by 6 q_H² g² (derived here in Landau gauge, checked against the standard Yukawa formula). The effect is up to 2% on size ratios.

| inputs | free sizes, χ²/8 | powers of 3 imposed, χ²/12 | test of the four integers, χ²/4 |
|---|---|---|---|
| Pass 13003 | 11.3 | 16.2 | 5.3 (p 26%) |
| lepton masses corrected | 11.2 | 25.9 | 15.4 (p 0.4%) |
| plus B−L loops | 9.8 | 33.4 | 24.9 |
| **all inputs from the published table** | **11.4** | **40.7 (p 5·10⁻⁵)** | **29.8 (p 5·10⁻⁶)** |

The exponents still look like integers one by one: 7.05 ± 0.06, 1.95 ± 0.04, 4.03 ± 0.04, −1.99 ± 0.02. But the errors of the down and lepton exponents are 92% correlated, so their difference, 2.09 ± 0.02, is known much better than either, and it is not 2.

**The chance estimate of Pass 13003 was wrong.** It treated the four errors as independent. With the covariance, and 2% theory error, random ratios do as well in 1.8% of cases with twelve bases and three pairs in one version, before counting the other patterns tried. **So there was never strong evidence.** A pattern true to 2–3% cannot be excluded, but it is not a finding.

**Model A is withdrawn**, and with it the count of 11 settings. The model has 15 settings for 18 numbers, as before.

The charges 7, 2, 4, −2 would also have had trouble of their own. With parity and a charged field S, the partner charges of up, down and lepton fix the neutrino one as n_ν = n_e + (n_u − n_d) = 9 for the Majorana mass, not −2.

## 2. The flux rule survives

With every mass input from the published table (Model B, phases from point 1):

| | version 3 | version 12 |
|---|---|---|
| χ²/8 | 11.4 (p 18%) | 12.5 (p 13%) |
| γ | 63.9° ± 0.6° | 62.5° ± 0.5° |
| α | 92.9° ± 0.4° | 94.7° ± 0.2° |
| sin²θ₁₂, sin²θ₂₃ | 0.310, 0.468 | 0.308, 0.475 |
| \|δ\| | 9.6° ± 0.6° | 9.9° ± 0.6° |
| Σm_ν, m_ββ | 59.4, 2.7 meV | 59.3, 2.8 meV |

All shifts from the frozen Model B are within 0.8 of its errors.

## 3. The neutrino CP angle was left out of every χ²

The fits never included δ. Read from Figure 1 of NuFIT 7.0 (normal ordering):

| δ | without Super-K tables | with them |
|---|---|---|
| 350° | Δχ² ≈ 4.2 | ≈ 6.7 |
| 10° | ≈ 5.5 | ≈ 9.3 |

**Including it (350°, 9 degrees of freedom):** version 3 has p = 8% (3% with the tables), version 12 p = 5% (2%). So the honest present standing of the model is **a tension of about two standard deviations, mostly from δ and α.**

**Is there a branch near 180°, which the data prefer?** All 16 quark sign choices, 4 lepton and 4 neutrino sign choices, 3 phase centers and both lepton orientations were scanned at tree level. All 96 combinations were completed; 72 have real quark points. There are 95 minima with χ² below 400. **None has δ between 110° and 300°.** The 20 minima with χ² below 30 all lie within 17° of 0°. (Correction: the first commit of this pass, f41c52ee5, made this claim from 2 of 7 scan files, because five workers had crashed. The full scan confirms it.)

**So δ ≈ 0° is a firm prediction of the whole model class with real sizes, and a measurement near 180° ends it.** Hyper-Kamiokande and DUNE will decide.

## 4. Right-angle mechanism and the neutrino fit at point 2

The fermion mechanism of Pass 13003 needs N and N′ to vanish at point 2. The neutrino fit gives N a finite size there, about 10¹⁵ GeV, far below the cutoff. Both cannot hold for the same field. The mechanism needs a separate pair of neutral triplets, which the model does not have. The flux rule remains an empirical rule with possible mechanisms, not a derived one.

## 5. Lessons

- Use the full covariance when testing several numbers for a pattern.
- List every measured quantity the model predicts, including the ones it predicts badly, before quoting a probability.
