# Pass 12983 — Parity allows only one kind of family symmetry, and that kind gives the quark pattern and protects the neutron EDM

> **Corrected by Pass 12985.** The neutron EDM of §3 is withdrawn: the leading terms computed in arXiv:2610.39697 give a median of 4·10⁻²⁶ e·cm for charges (3,2,0), with 38% allowed.

> **Corrected by Pass 12984.** (i) §4 is wrong: intact SO(10) multiplets are allowed with charges (1,0,−1), because parity may exchange families 1 and 3; the "0" in §1 counted only non-negative charges. (ii) The lepton factor 800 was an artefact of tying the electron to one charge; it is ~8. (iii) The neutron EDM of §3 is one of two contributions of the same order; the published structure gives a value ~50–200 times smaller.

Claude track. Scripts: `analysis/toe_pass12983_{selection,edm_rival,leptons}.py`. Data: `data/toe_pass12983_*`. Test: `tests/test_toe_pass12983.py`.

Method borrowed from the parallel track's Monster work: ask what is **obstructed**, not what is attractive.

## 1. The selection (items 1 and 4; exact)

A family symmetry U(1)_F can combine with an exact left-right parity in two ways:

| | charge of Q_i, Q^c_i | anomaly-free charge choices (of 28,812) | of those, with three distinct usable quark charges |
|---|---|---|---|
| **inverting** (the usual Froggatt–Nielsen assignment) | q_i, +q_i | 82 | **0** |
| **commuting** | q_i, −q_i | 1054 | **756** |

- **Inverting is blocked.** The SU(3)² anomaly is 4Σq_i, which cannot vanish for three different non-negative charges. The escape is a Green–Schwarz axion or extra coloured matter, not considered here.
- **Commuting is almost automatically consistent.** SU(3)²F, (B−L)²F, (B−L)F², F³ and gravity vanish identically, because left and right cancel. One condition is left: 3Σq_i + Σl_i = 0.

## 2. What the commuting symmetry does

Couplings between family i and partner a are suppressed by ε^|q_i − q_a|. Diagonal entries are neutral. So **the symmetry suppresses mixing, not masses.** Masses come from the partner masses M_a, as before. Its flavon phase can be rotated away, so its vev does not break parity and θ = 0 is kept at tree level.

Nine quark observables, probabilities averaged over priors, mass-ratio priors matched to the null's:

| model | P | relative to no parity |
|---|---|---|
| no parity (Q, U, D factors free) | 6.3·10⁻⁵ | 1 |
| parity, inverting | 1.6·10⁻⁸ (3 effective samples) | 3·10⁻⁴ |
| **parity, commuting, continuous charges** (prior matched to the null) | 1.2·10⁻⁵ | **0.19** |
| **parity, commuting, charges (3,2,0)** | 2.4·10⁻⁵ | **0.37** |
| same, partner masses also mixed as the symmetry allows | 2.4·10⁻⁵ | 0.37 |
| averaged over all 15 ordered charge choices up to 4 | – | 0.06 |

**The flavour penalty on Higgs Parity falls from ~4000 to ~5** (3 to 18 depending on how charge choice is paid for). It improves the fit by a factor of several hundred to a thousand over the inverting case. Best-fit ε is 0.07–0.14 for (3,2,0).

**This corrects the verdict of Pass 12982**, which tested only the inverting form: "parity is disfavoured by 200–1000" holds for that form alone.

**Not explained:** the mass hierarchies. They are free partner masses here, as in the null's factors. The gain is in mixing.

## 3. Neutron EDM (item 2)

The mass dependence is now computed from a two-loop integral with the propagators of the W_R–gluon graph. Numerators and colour factors are missing, so the overall O(1) factor is not fixed.

| family structure | median \|d_n\| (e·cm) | allowed today | above 10⁻²⁷ | above 10⁻²⁸ |
|---|---|---|---|---|
| inverting, best-fitting region (Pass 12982) | 1·10⁻²⁴ | 1% | – | – |
| **commuting (3,2,0)** | **2·10⁻²⁸** | **~100%** | 15% | 68% |
| commuting, continuous charges | 3·10⁻²⁸ | 99% | 23% | 73% |

**The same symmetry that fixes the mixing removes the EDM problem**, because partners stay aligned with their families. With random O(1) loop functions instead, the median is 5–9·10⁻²⁷ and 63–78% are allowed.

**Consequence:** Pass 12982's statement that n2EDM decides most of the remaining cases applied to the inverting form. For the viable form n2EDM (10⁻²⁷) has a 15–23% chance of a signal. A 10⁻²⁸ experiment would have about 70%.

## 4. Leptons, and a tension with unification

The anomaly condition can always be met by shifting all quark charges together, so it does not fix lepton charges. Data do:

| lepton charges | P (mixing and m₂/m₃) |
|---|---|
| **(1,0,0)** | 2.0·10⁻³ |
| (2,1,0) | 1.0·10⁻³ |
| (0,0,0) | 3·10⁻⁴ |
| (3,2,0), same as quarks | 2.5·10⁻⁶ |

**Leptons need different charges from quarks**, by a factor of ~800. And in a 16 of SO(10), Q_i and Q^c_i have the *same* charge, which is the blocked inverting form.

**So the symmetry that rescues flavour is incompatible with ordinary SO(10)**, exactly like the proton-protecting κ of Pass 12975. The top-mass prediction needs the couplings to meet. Keeping both requires quarks and leptons from different multiplets, as in Pass 12976, or unification of couplings without unification of matter. This is now the main open problem.

## 5. The supersymmetric rival under the same rules (item 3)

Conventions of Passes 12976 and 12915:

| | SUSY at μ₀ + heavy higgsino (2609.28740) | Higgs Parity + commuting family symmetry |
|---|---|---|
| top mass | 5.9 | 7.6–12.5 |
| dark matter | mass window 0.035 × abundance 4·10⁻⁴ | 0.012 |
| trials | 1/8 | 1/8 |
| flavour | 1 (no constraint) | 0.19 |
| **evidence** | **~1·10⁻⁵**; 0.74 if dark matter is dropped | **0.002–0.004**; ~0.2–0.3 if dark matter is dropped |
| not charged | α₁ misses unification by 13–15% | strong CP solved; N₁ stability and leptogenesis tuned |

- The higgsino abundance is exponentially sensitive to the reheating temperature, which costs a factor ~2000. The scale lies above the LZ bound in 36% of cases.
- **Without dark matter the rival is ahead by a factor ~3. With it, Higgs Parity is far ahead.** Neither beats the axion model A (0.029–0.042). None of this is merged into the ledger.

## 6. Data to watch (item 5)

- **LZ** ([arXiv:2609.02823](https://arxiv.org/abs/2609.02823), abstract read): one event at 248 ± 23 ± 23 keV, 2.6σ global, 3.4σ maximum local. Not evidence yet. Confirmed as a higgsino, it would exclude the Higgs Parity top mass (Pass 12982).
- **n2EDM:** no new limit found; 1.8·10⁻²⁶ (2020) stands.

## 7. The parallel track

- Their Monster files were committed on request (167d789a7) and they have since completed the analysis (f8efbda6e, 9ddb4772f).
- **They explain our flat-direction result.** For generic couplings, Bertini's theorem plus Euler's identity force every member of the same family of cubics, including the Yukawa, to vanish on any flat direction. This turns the numerical finding of Pass 12982 §4 into a theorem for generic coefficients. They also give a conditional way around it using exchange symmetries between repeated fields.
- They correctly note that Pass 12982's parity estimate had a very small effective sample. The estimates above for the commuting case have 48–245; the inverting one still has only 3.
- Every order-3 symmetry in their Golay groups has cycle type 3⁸, not the 1⁶3⁶ behind K₁₂, so the link suggested in Pass 12982 §6 is absent there.

## 8. Status

| | |
|---|---|
| new and exact | parity blocks ordinary family charges and allows only parity-commuting ones |
| new and quantitative | that form cures both the mixing and the EDM problem |
| open | tension with unification; mass hierarchies; light Higgs; dark matter tuning; gravity; cosmological constant |

One search found related work on parity and flavour (for example [arXiv:2306.03039](https://arxiv.org/abs/2306.03039), [arXiv:2609.00620](https://arxiv.org/abs/2609.00620)) but not this classification, so novelty is provisional. Not a theory of everything.
