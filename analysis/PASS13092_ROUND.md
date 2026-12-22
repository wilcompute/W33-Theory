# Pass 13092: reading our own papers. Equal steps in S are allowed after all; the theta-function law and the partner matrix S were never joined; a better threefold than F1 was already in the core paper

Script `research/flavour_check/shape_scan.py`, data `research/flavour_check/shape_scan.json`, test `tests/test_toe_pass13092.py`. The draft is corrected.

## What was read

- **In full:** Forty Points pp. 1-140 (all chapters), `toe_core.pdf`, the transvection note, and the flavour draft except its last page and a half.
- **In part:** Forty Points' ledger appendix (pp. 141-210, first page only); w33_paper (abstract, contents, pp. 115-120 of 840); photonic_holonet (abstract, contents, 9 of 808 pages); index.html (opening and section headings).
- **Not read:** couplings_from_geometry, W33_FOR_EVERYONE, the blueprint, and the rest.

## 1. "Equal steps excluded" was an artefact of one assumed number

The draft fixes the up coupling at x_U = 0.55 because it has "little influence". That is true of chi2 but not of S. The top is near its largest possible Yukawa coupling, so the lightest partner S3 moves strongly with x_U:

| x_U | chi2 | step 1 | step 2 | step 2 / step 1 | S1 S3/S2^2 |
|---|---|---|---|---|---|
| 0.475 | 2.83 | 6.267 | 6.365 | 1.016 | 0.91 +- 0.10 |
| **0.485** | **2.75** | **6.267** | **6.274** | **1.001** | **0.99 +- 0.06** |
| 0.50 | 2.70 | 6.267 | 6.206 | 0.990 | 1.06 +- 0.05 |
| 0.55 | 2.65 | 6.268 | 6.095 | 0.972 | 1.19 +- 0.05 |
| 0.68 | 2.77 | 6.272 | 5.992 | 0.955 | 1.32 +- 0.05 |
| 1.00 | 3.82 | 6.283 | 5.936 | 0.945 | 1.42 +- 0.06 |

- **S = M(1, eps, eps^2) with eps = 1.9e-3 fits, at x_U = 0.485.** It replaces two free numbers (S2, S3) by one, and fixes x_U.
- Withdrawn as general statements: "equal steps excluded" (13031, 13049, 13054), the localisation exclusion based on step ratio >= 1.009 (13056; that ratio occurs near x_U = 0.48), and the cascade target 1/alpha = 42.0 +- 1.0, b = 6.9 (13057-58). All were at x_U = 0.55.
- Not redone at other x_U: the hexagonal-point refit (13052) and the scan over v'.

## 2. A link nobody had made: the theta-function law and S

Forty Points section 9.8 (Passes 11872, 11938-39): a level-3 theta null on a genus-two torus near a product torus has singular values (1, A eps, B eps^2), and for a symmetric matrix S1 S3/S2^2 = |f(tau)|^16/4, with f the Weber function. That chain was blocked because one modulus cannot give up quarks, down quarks and leptons at once. In the seesaw draft **one symmetric matrix S serves all sectors**, and the differences come from the antisymmetric vacuum, so that obstruction does not apply.

- Allowed range for x_U = 0.48-1: 0.96-1.42.
- Special tori: tau = 1 + i gives 1 (**allowed**); hexagonal gives 1.59 (about 3 sigma high even at x_U = 1); tau = i gives 4 (excluded).
- **This is compatibility, not evidence.** Any mechanism with charges (0, 1, 2) also gives equal steps. The law does not explain why eps is small, which Forty Points lists as its sharpest open question, and the family torus of the draft is hexagonal, the disfavoured case.

## 3. A better threefold than F1

`papers/toe_core/toe_core.pdf` has, on the Tian-Yau manifold with its free Z3: exactly three families, E6 broken by a Wilson line, and anomaly cancellation without five-branes. F1 (13080-13090) lacked the last two. Its own open problems are: no completed model with vector-like pairs and a stable hidden bundle, a hidden E7 whose supersymmetry-breaking scale conflicts with its couplings, and excluded tree-level lepton textures. **I built the F1 model without reading it.**

## 4. Correction to 13091 section D

The estimate there used a condensate prefactor of order M_P^3. With the cutoff cubed (3e16 GeV) the required 1/alpha_hid falls from 27 to 7 (F4) and from 53 to 13 (E7). With 7e15 GeV no hidden group works. The lead "torus size about 4" is withdrawn.

## 5. Other passages worth returning to

- **The arrow of time in ordinary dynamics** (Forty Points pp. 48-50): the least number of subsystems that must leak per step is n minus the number of protected modes, for real symplectic (Gaussian) dynamics too. It switches on at a Krein collision, which is measurable in coupled oscillators or optics.
- **Copies cannot make a hierarchy** (p. 48): if families are identical copies coupled by an antisymmetric tensor, the top Yukawa is (h, h, 0). The Tian-Yau epsilon tensor has the same shape.
- **What the books themselves say:** w33_paper p. 116 calls "the theory of everything" an explicit hypothesis with pass/fail obligations, while the Holonet abstract still claims no fitted parameters and r = 1/300. The two should agree.

## Status

Not a theory of everything. One published exclusion removed, one parameter saved if equal steps hold.
