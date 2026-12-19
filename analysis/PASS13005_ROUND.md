# Pass 13005 — A 1968 relation beats the CP² flavour model; freeing two neutrino phases repairs it and ties δ to the neutrino mass sum

Claude track. Scripts: `analysis/toe_pass13005_{common,quark,quarkonly,pair,race,phase,nuphase,pull}.py`. Data: `data/toe_pass13005_*.json`. Test: `tests/test_toe_pass13005.py`. Inputs: published running masses, PDG 2026, LHCb γ, NuFIT 7.0 including δ (read from its Figure 1, about ±0.3).

## 1. The race

Each rule fixes a number that is otherwise free. Score: Bayes factor against leaving it free, same data for all. Priors: CKM phase uniform on the circle, |V| log-uniform over three decades, sin² uniform.

| quark rule | Δχ² | Bayes factor |
|---|---|---|
| **\|V_us\| = √(m_d/m_s)** (Gatto, Sartori, Tonin 1968) | 0.3 | **254** |
| α = 90° | 1.7 | 23 |
| \|V_ub/V_cb\| = √(m_u/m_c) | 520 | 0 |
| \|V_td/V_ts\| = √(m_d/m_s) | 28 | 0 |
| CP² points, 90° rule, average of six sign versions | 0.1–14 | 20 |
| CP² points, **flux rule**, average of six | 0.6–28 | **12** |
| CP² points, equal sizes and 90°, average of six (estimate) | 5.2 in version 12 | about 100 |

| neutrino rule | Bayes factor |
|---|---|
| CP² real sizes: two relations (3 of 84 control) with δ = ±10° | 10 |
| θ₂₃ = 45° | 9 |
| μ–τ reflection | 3 |
| trimaximal TM1 | 3 |
| TM2, sin²θ₁₂ = 1/3, sin θ₁₃ = sin θ_C/√2 | 0 |

**Verdict.** The two simple quark relations together score about 5800, the CP² quark sector at best about 100. **On present data the CP² model is not the best flavour description.** Its quark success is mostly the known fact α ≈ 90°: with masses and mixing magnitudes as the only input, all six versions and all three rules give γ between 56° and 69°. The neutrino score of 10 does not yet include the choice among five neutrino origins and two phase centers.

## 2. Quarks alone: the original patterns are not dead

Passes 13000 to 13004 rejected equal down sizes and the exact right angle in joint fits that contained the real-size neutrino assumption. For quarks alone (8 settings, 10 independent numbers):

| version 12, equal sizes | χ²/7 | p |
|---|---|---|
| exact 90°, loops on | 12.5 | 8% |
| exact 90°, loops off | 8.6 | 28% |
| flux rule, loops on | 18.2 | 1% |

All other versions fail except version 4 with a free angle. **The exclusion of these patterns was conditional on the neutrino assumption.** For quarks alone, 90° is preferred over the flux rule.

## 3. Freeing the neutrino phases

Real Majorana sizes were an assumption. With phases on them (flux rule, full joint fit, δ included):

| version 3 | χ² / dof | p | δ | Σm_ν |
|---|---|---|---|---|
| real | 16.9 / 9 | 5% | 10° | 59.4 meV |
| one phase (size 2) | 13.6 / 8 | 9% | 10° | 59.3 meV |
| **two phases** | **9.5 / 7** | **22%** | **237°** | **64.7 meV** |

Version 12: 18.0/9, 17.0/8, 14.4/7 (δ = 258°, Σ = 63.2 meV). The cost is two settings: 17 for 19 numbers, so little is tested.

**What remains is a link between δ and Σm_ν.** Two ratios and two phases are fitted to four numbers for each δ (quark points fixed; nearly the same for versions 3, 12 and the equal-size shape):

| δ | 0° | 30° | 60°–150° | 180° | 210° | 240° | 270° | 300° | 330° |
|---|---|---|---|---|---|---|---|---|---|
| χ² | 0.4–2.3 | 1–3 | **18–75: excluded** | 0.1–1.6 | 2–3 | 0–3 | 0–3 | 3–9 | 4–11 |
| Σm_ν (meV) | 59.4 | 60 | – | **104–107** | **102–105** | 65 | 62.5 | 61 | 60 |
| m_ββ (meV) | 2.9 | 3 | – | 8.6 | 8.3 | 3.1 | 3.0 | 2.9 | 2.9 |

- **δ between 60° and 150° cannot occur**, whatever the phases. NuFIT excludes 48°–117° at 3σ.
- **δ near 180°–210°, the present best fit, requires Σm_ν ≈ 102–107 meV.** Cosmology in ΛCDM gives Σ < 53–64 meV at 95% (DESI DR2 with CMB, [arXiv:2503.14744](https://arxiv.org/abs/2503.14744)); with evolving dark energy the limit is about 163 meV. So **within ΛCDM the model wants δ near 240°–300° or near 0°.** If δ = 180°–210° is confirmed and Σ stays below 90 meV, the three-point neutrino sector is excluded even with free phases.

The table lists the best solution at each δ; other solutions with larger χ² may have other sums.

## 4. What is independent of all this

No new top mass measurement was found. The Higgs Parity prediction M_t = 172.45 or 172.86 ± 0.40 GeV against 172.60 ± 0.27 uses no flavour fit. With a uniform prior for M_t between 150 and 190 GeV its Bayes factor is about 30; the stricter estimate of Pass 12975 was a 6% chance. The argument for small θ̄ and the axion bound m_a ≳ 0.87 neV do not use the angle rules or the sizes either.

## 5. Consequences

- Flavour should be rebuilt around what scores: |V_us| = √(m_d/m_s) and α ≈ 90°. Version 12 with equal sizes and a right angle contains both.
- The flux rule, the neutrino phase convention and "real sizes" are demoted to options.
- Model B in `CP2_PREDICTIONS.md` keeps its frozen numbers; it needs δ within about 1° of 10° or 350°.

## 6. Correction during the pass

A first scan on a 15° grid of phases seemed to show that δ stays near 0° even with free phases. A search with continuous phases showed the opposite. The grid data were discarded.
