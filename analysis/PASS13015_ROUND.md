# Pass 13015 — Neutrino angles are possible but not predicted; a paper draft

Claude track. Scripts `analysis/toe_pass13015_{nu,checks}.py`, data `data/toe_pass13015_*.json`, test `tests/test_toe_pass13015.py`. Draft: [flavour_note.pdf](../manuscripts/flavour_note/flavour_note.pdf) (source `flavour_note.tex`).

## 1. Neutrino angles

With separate masses for the triplets T and the singlet S₀ of the 45, the exact tree-level light matrix is

    M_nu = v² x² [ ½ M_T⁻¹ + (4/3 M_S0 + 2 M_T)⁻¹ ],   M_S0 = S

(equal masses give back 2/5 y v²/v′). It stays finite when M_S0 becomes small, so the top family no longer dominates. The light doublets are taken from the joint fit of Pass 13014 without change. Form tested: M_T = mu_T + s S + t Q, three numbers for three angles and the ratio of mass splittings.

| Q | best χ² in the four lepton branches |
|---|---|
| symmetric product of the arrow, same or opposite sign | 0.3, 1.9, **0.06**, **0.04** |
| v vᵀ | 67 to 665 |

- **Control:** with random arrows 21 of 80 reach χ² < 3, with random angles as data 17 of 80. So this is **consistency, not evidence**. The failure of Pass 13014 came from the assumption of equal partner masses.
- Solutions with χ² < 2, sign and scale:

| branch | delta | v′ (GeV) | m1 (meV) | sum (meV) | m_ee (meV) |
|---|---|---|---|---|---|
| (+,+), − | 180° | 1.0·10¹¹ | 5.1 | 66 | 1.7 |
| (+,−), − | **180°** | **4.7·10¹¹** | 1.1 | 60 | 0.7 |
| (+,−), + | 180° | 7·10¹² | 5.7 | 67 | 1.7 |
| (+,−), + | 0° | 2·10¹³ | 3.6 | 63 | 1.5 |

  (QCD factor 1.5 and neutrino running 1.25 assumed in v′.) The two with v′ above 5·10¹² need M_t below 171.9 GeV, so the only delta = 0° solution is disfavoured twice. Normal ordering in all. mu_T must be small, about 10⁻⁶ to 10⁻⁵ of the largest S entry: this is a tuning that is not explained.

## 2. The higher scale

| v′ | M_t (alpha_s 0.118) | unification mismatch in 1/alpha | nu_R2, nu_R3 (GeV) |
|---|---|---|---|
| 9·10¹⁰ | 172.87 | −0.05 | 10⁸, 3·10¹⁰ |
| 5·10¹¹ | 172.39 | −2.9 | 6·10⁸, 2·10¹¹ |
| 10¹² | 172.23 | −4.0 | 10⁹, 3·10¹¹ |

(no top partner threshold) The almost exact unification at 9·10¹⁰ is lost. A mismatch of −3 can be supplied by heavy gauge boson masses differing by a factor of about 4, as in arXiv:2506.20708, Fig. 8. So the neutrino masses cost one adjustable threshold. The flavour fit itself is the same at both scales.

**Leptogenesis and delta = 180° exclude each other** in this structure: with all lepton matrices real there is no CP violation for either. A lepton CP source beyond the masses (a dimension-5 coupling) would serve both.

## 3. What has to be derived

Weights of each term on the two parts of the 10:

| term | D | lepton doublet | possible origin |
|---|---|---|---|
| arrow, imaginary | 1 | 0 | B − L vacuum of a 45: automatic |
| blind mass mu | 1 | 0 | square of the same vacuum: automatic if mu comes only from it |
| S | 1 | 3 | singlet and 54 in the ratio 1.8 : −0.8, not explained |
| symmetric product | 0 | 1 | singlet and 54 in the ratio 0.4 : −0.4, not explained |

The second line is new: (B − L)² is nonzero only on D, which explains why the lepton fit of Pass 13014 returned a blind mass of 0.0001 ± 0.0003. Two relations remain.

**Check:** a real admixture of the arrow in M_D is fitted as 0.010 ± 0.008. The arrow is imaginary within about 1%, as expected for one CP-odd vacuum.

## 4. The 15%

k = 0.85 is a common factor on all lepton terms. An overall 54 contribution b with (1 − 3b/2)/(1 + b) = 0.85 needs b = 0.064. That is the size of M_U over a cutoff of 5·10¹⁷ GeV. So it is natural in size and not predicted. Running cannot do it: shifting L changes k by 0.016 per factor 7.

## 5. Draft

Four pages, with assumptions, controls, failures and exclusion limits. Author names are left open. Before it goes out, the main items to check by someone else are the one-loop coefficients of section 3 and the random test of section 4.
