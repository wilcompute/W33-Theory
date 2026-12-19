# Pass 13001 — With the neutrino running included, the flux rule fits as well as the Standard Model's quark fit; three points may be the zeros of one field

Claude track. Scripts: `analysis/toe_pass13001_{zeros,neutrino,threshold,check,octet}.py`. Data: `data/toe_pass13001_*.json`. Test: `tests/test_toe_pass13001.py`.
Uses the parallel track's `research/coherent_pencil_20261218/FLUX_MEDIATOR.md` (commit 161149187).

## 1. A neglected effect: running of the neutrino masses

Earlier passes ran the quark and charged-lepton masses but took the neutrino mass matrix at tree level, with one common threshold for the three heavy neutrino partners. The partners lie at 1.4·10¹⁴, 7.8·10¹⁴ and about 10¹⁶ GeV. They are now decoupled one at a time, with the standard one-loop equations. **No setting is added.**

The running shifts sin²θ₁₂ by −0.9σ, sin²θ₁₃ by −1.4σ and the splitting ratio by −0.9σ of the present errors. An independent integrator (adaptive steps, exact thresholds) agrees with the fit code to 0.03σ.

| version, rule | before | **now** | p | excess over free CKM (7.3/5, p 20%) |
|---|---|---|---|---|
| **3, flux rule** | 14.8 / 8 | **11.1 / 8** | **20%** | **3.7 / 3 (29%)** |
| **12, flux rule** | 14.6 / 8 | **12.5 / 8** | **13%** | 5.2 / 3 (16%) |
| 3, angle free | 14.2 / 7 | 10.9 / 7 | 14% | 3.6 / 2 |
| 12, angle free | 14.1 / 7 | 11.2 / 7 | 13% | 3.9 / 2 |
| 12, exactly 90° | 19.9 / 8 | 15.0 / 8 | 6% | 7.7 / 3 |
| 3, exactly 90° | 27.6 / 8 | 21.2 / 8 | 0.7% | 13.9 / 3 |
| 0, angle free / flux rule | 19.7 / 7 | 15.4 / 7, 40.6 / 8 | 3% / 0 | 8.1 / 2 |
| 4, angle free | 26.6 / 7 | 21.5 / 7 | 0.3% | 14.2 / 2 |
| 11, angle free | 27.6 / 7 | 21.9 / 7 | 0.3% | 14.6 / 2 |

(Center 2, coupling x = 0.6. Center 1 and x = 0.5 or 0.7 change χ² by 0.3 at most.)

**The flux rule now passes all three tests with normal probability, and version 3 fits as well as the Standard Model's own quark fit.** Exactly 90° is 1.9σ off in version 12, 3.2σ in version 3. The only pull above 2 is α, 2.5–2.9σ, of which free CKM has 2.1.

How much this means: the model has 15 settings for 18 independent numbers, and the flux rule was one of two rules under discussion. In Pass 12995 about one in nine random neutrino data sets near the real ones did as well; that control has not been repeated here. This is a passed consistency test, not a discovery.

| prediction | version 3 | version 12 | measured |
|---|---|---|---|
| γ | 63.8° | 62.4° | 63.2° ± 2.3° |
| α | 93.2° | 94.8° | 84.1° (+3.7/−3.0); Belle II ρρ 92.6° ± 4.6° |
| sin 2β | 0.72 | 0.71 | 0.710 ± 0.011 |
| \|δ\| (center 2 / 1) | 14.7° / 9.8° | 13.9° / 10.0° | 3σ range contains −15°, upper edge disputed |
| Σm_ν, m_ββ | 59.5, 2.7 meV | 59.4, 2.8 meV | |

## 2. Where the flux rule can come from

Pass 13000 gave the rule without a derivation. The parallel track has now found an exact model: one CP-odd oscillator with stiffness |⟨1|3⟩|² coupled to Im⟨1|2⟩⟨2|3⟩⟨3|1⟩ has ground energy −|⟨1|2⟩|²|⟨2|3⟩|² sin²Φ. At fixed sides its minimum is the flux rule. A constant stiffness gives 90° instead, which the data disfavour. So **the data prefer a mediator whose own mass comes from the overlap of points 1 and 3.** Their warning stands: an extra pair force of 1% moves the angle by about nine degrees.

## 3. Only one origin of neutrino masses works

Five origins on the same points, two free ratios against four neutrino numbers, all sign versions, both orderings, quark points fixed:

| origin | best χ² | ordering |
|---|---|---|
| **heavy Majorana partners localised at the points (used here)** | **11** | normal |
| Dirac, heavy partners | 158 | normal |
| inverse seesaw with universal small mass | 217 | normal |
| Dirac, local coupling | 1349 | inverted |
| local Weinberg operator (better of two orientations) | 876 | inverted |

With the seesaw used here, inverted ordering fails completely (χ² above 10⁶). The seesaw choice is not one of several equal options.

## 4. Why three points? A new idea, half successful

CP² has Euler number 3: **a generic smooth vector field on it has exactly three zeros, counted with sign.** If the points are the zeros of one field, their number is not an input. For a holomorphic field the zeros are the three eigenvectors of one complex octet Φ. They are then not independent objects, so the no-rest-position result of Pass 13000 does not apply to them. The number of families (3, from the flux) and the number of points (3, from the topology) would have separate origins.

Tests of the idea:
- **Sizes: failed.** Hypothesis fixed in advance: size = K·J^p·λ^q with integer powers of the local Jacobian J and eigenvalue λ, one real number for eight ratios. Up to powers of 4 the fit is no better than for random numbers (p = 0.3–0.95 over both versions and all powers).
- **Shape: failed for the simplest energies.** Tr Φ†Φ and Tr[Φ,Φ†]² at fixed eigenvalues prefer orthogonal points and never give an angle near 93°. Some other term must tilt the points.

The idea explains the number of points and nothing else so far.

## 5. Corrections

- The probabilities of Pass 13000 (6–7%) and its exclusion of exactly 90° in version 12 (2.4σ, now 1.9σ) used the tree-level neutrino matrix.
- The JSON files of the threshold fits list `mbb` near 4.2 meV. That number lacks the Majorana phases and is wrong; the correct values (2.7–2.8 meV) are in `toe_pass13001_check.json`.

Open: the 11 sizes, the tilt of the points, the pair force, λ, the light Higgs.
