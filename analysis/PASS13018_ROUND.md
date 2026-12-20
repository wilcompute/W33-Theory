# Pass 13018 — Dark matter, unification, neutrino scale and proton decay meet in one strip

> **Correction (Pass 13019):** the narrow strip and the lifetime range of section 3 hold only without thresholds at the unification scale. With realistic ones the proton lifetime has a median of 2 to 7·10^35 years and a chance of 26 to 44% to be within Hyper-K reach.

Claude track. Scripts `analysis/toe_pass13018_{theta,dark,dark10,window,strip}.py`, `research/flavour_check/gamma_power.py`, data `data/toe_pass13018_*.json`, test `tests/test_toe_pass13018.py`.

## 1. Strong CP: the open estimate is now a calculation

The crossed two-loop diagrams with one U and one Q partner reduce to a finite integral (external momentum zero, angular part in closed form). Two exact results: they vanish without parity breaking, and **they vanish if M_U = M_Q**, whatever the parity breaking.

| M_Q / M_U | theta, H_R mass 0.4 v′ | 1.0 v′ |
|---|---|---|
| 1 | 0 (10⁻²⁵) | 0 |
| 0.25 | 8·10⁻¹³ | 3·10⁻¹² |
| 0.5 | 2·10⁻¹³ | 7·10⁻¹³ |
| 4 | 2·10⁻¹⁴ | 10⁻¹³ |

Limit 1.2·10⁻¹⁰. The estimate of Pass 13017 (4·10⁻¹¹) was an overestimate. Included: scalar exchange with a group factor of 4. Not included: diagrams where gauge bosons carry the parity breaking (same flavour structure, so the same zero at M_U = M_Q). Numerical accuracy about 30%.

## 2. Dark matter

The flavour model has no stable particle: the Higgs vacuum in the 16 breaks matter parity, and all partners mix with ordinary fermions. Pseudo-Goldstone bosons of the family symmetry would need masses near 10⁻¹⁸ eV, protected to about dimension 40. So dark matter has to be added.

- **Weak triplet from an extra 45 (2.8 TeV):** raises v′ from 2·10¹¹ to 10¹² GeV at M_t = 172.6, but no colour-octet mass restores exact unification there. Rejected.
- **One extra 10 with a Z₂:** its weak doublets are "higgsino-like" dark matter with thermal mass 1.1 TeV. **This is the proposal of Baldwin and Harigaya, [arXiv:2407.01696](https://arxiv.org/abs/2407.01696).** Its coloured half D changes unification.

## 3. What is new: the link with this flavour model

Baldwin and Harigaya need a heavy D (above about 3·10⁹ GeV) so that its decays are harmless, or a low reheating temperature, which then spoils leptogenesis. Here the second way works, because wash-in leptogenesis (Pass 13017) runs at 2 to 4·10⁵ GeV with the lightest right-handed neutrino of the neutrino fit.

Exact one-step unification fixes M_D for every M_t and alpha_s. At the **measured central values** (172.60, 0.1180):

| quantity | value |
|---|---|
| parity scale v′ | **5.6·10¹¹ GeV** (neutrino fit of Pass 13015: 4.7·10¹¹) |
| D mass | 2·10⁷ GeV |
| unification scale | 5.6·10¹⁵ GeV |
| proton lifetime, e⁺π⁰ | **2.5·10³⁴ years** (limit 2.4·10³⁴) |
| highest temperature allowed by D | 4·10⁵ GeV |
| lightest nu_R | 2.7·10⁵ GeV |

All conditions together leave a strip:

| alpha_s | M_t, central | with proton rate / 3 and nu_R1 / 2 |
|---|---|---|
| 0.1171 | none | 172.20 to 172.32 |
| 0.1180 | 172.60 | 172.52 to 172.64 |
| 0.1189 | 172.92 to 172.96 | 172.84 to 173.00 |

**Predictions of this combination:** M_t ≈ 172.6 + 0.37 (alpha_s − 0.118)/0.0009 GeV, within about 0.1 from these conditions and 0.2 from higher orders; v′ = 4 to 8·10¹¹ GeV; proton lifetime 2.4·10³⁴ to 2·10³⁵ years, mostly within reach of Hyper-Kamiokande (1.3·10³⁵); dark matter at 1.1 TeV.

**Assumptions that carry the result:**
- exact unification, no threshold corrections. Thresholds of −3 in 1/alpha were needed without dark matter, so this is a simplification and not a derived fact.
- proton rate from a one-line estimate (factor 2 to 3), nucleosynthesis bound M_D Y_D < 10⁻¹⁴ GeV (order of magnitude).
- the maximal temperature, not only the reheating temperature, stays below 4·10⁵ GeV.
- **no source is known for the primordial electron charge** (8·10⁻¹⁰ per entropy), which now has to be made at 2 to 4·10⁵ GeV, for instance in reheating. CP asymmetries in partner decays were checked: they vanish at one loop for universal couplings, and the first nonzero term is of order 10⁻¹⁴.
- M_D far below the unification scale needs an explanation. The reference gives one (a missing vacuum value).
- the overlap of v′ is not independent evidence: the neutrino fit has four solutions from 10¹¹ to 2·10¹³ GeV, and one of them matches.

## 4. How decisive is gamma?

Error budget of gamma = 64.0° ± 0.43°: |V_ub| 0.37, |V_cb| 0.17, all masses below 0.1. Halving the |V_ub| error gives ± 0.28.

If the model is wrong and gamma follows the general CKM fit (65.3° ± 1.3°), the chance to exclude it at 3 sigma is:

| measurement | chance |
|---|---|
| today (2.3°) | 2% |
| 1° | 11% |
| 0.5° and better \|V_ub\| | 39% |
| 0.35° and better \|V_ub\| | 51% |

So gamma alone will probably not decide. The draft's statement that gamma is the sharpest test is true for the flavour part, but its power is limited. Proton decay is the stronger test, if the dark matter extension is accepted.

## 5. Reply to the parallel track: one arrow, two representations

[ANCHOR_TRIPLET.md](../research/coherent_pencil_20261218/ANCHOR_TRIPLET.md) (64f72bd98, the other track's result) builds the S₄ triplet T found in Pass 13013 and proves a restriction: the symmetric matrix of the arrow transforms as T, the antisymmetric one as det(T) ⊗ T. **So a single vector in T cannot feed both terms by itself.** That hits the flavour model, which uses the same arrow for quarks (antisymmetric) and leptons (symmetric).

**Resolution:** the antisymmetric term always comes with the B − L field Sigma, because SO(10) statistics demand it (Pass 13013). If Sigma is in the sign representation of S₄, both terms are invariant with one arrow. Checked on all 24 elements (`toe_pass13018_s4.py`):

| term | invariant with a in T |
|---|---|
| S diagonal, S in 1 + 2 | yes |
| symmetric arrow, no Sigma (leptons) | yes |
| antisymmetric arrow × Sigma (down quarks) | **yes, if Sigma is in the sign representation** |
| antisymmetric arrow, no Sigma | no (also forbidden by statistics) |
| symmetric arrow × Sigma | no (also forbidden by statistics) |

So S₄ and statistics select the same two terms. Not explained by this: why the symmetric term is absent for D (singlet and 54 must cancel there), and why both have the same strength. The square of the arrow is allowed by S₄, so the bound of Pass 13017 (30 times below natural size) still needs the renormalizable-coupling argument. No dynamics connects their wall group with particle families.
