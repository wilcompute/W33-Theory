# Pass 13008 — Charged leptons favour the inverse formula; the vacuum needs three vectors; S and A cannot make the neutrinos

Claude track. Scripts `analysis/toe_pass13008_*.py`, data `data/toe_pass13008_*.json`, test `tests/test_toe_pass13008.py`. Notation of Pass 13007: M_u = S, M_d = S + mu_d + i[A]x, M_e = 3S + mu_e + i[A]x, light masses = inverse.

## 1. The two quark formulas separated

Pass 13007 left two 4-number formulas for the down quarks: ours (inverse) and the E6 seesaw form of Stech and Tavartkiladze, G + f iA − s (iA) G⁻¹ (iA).

| | inverse | E6 seesaw |
|---|---|---|
| quark χ² (4 numbers for 6) | 1.5 | 4.0 |
| random CKM matrices as good | 0 of 200 | **0 of 100** (best 36; new) |
| gamma | 63.7° | 64.9° |
| 13 numbers with 9, lepton factor exactly 3, 1% lepton theory error | **10** | **75** |
| same, 3% | **3.6** | **24** |

- Both pass their quark control, so the shared ingredients (real up matrix, imaginary vector only in the down sector) are well supported.
- The E6 form also shows a lepton factor near 3 on its A G⁻¹ A term (−2.97 or 3.40 when fitted), but then f must also change by 8 to 10%. With exact factors (24 combinations tried) it does not fit. **Charged leptons favour the inverse form.** This is a comparison of two simple versions, not an exclusion of the E6 model, whose lepton couplings are free.
- gamma could separate them: 1.2° apart, with about 0.3° expected from LHCb Upgrade II ([arXiv:2503.23087](https://arxiv.org/abs/2503.23087)).

## 2. Does S couple to electric charge?

S enters down quarks and charged leptons as 1 : 3, the ratio of their charges. If up quarks follow (2), one constant serves all charged fermions.

| q_u : q_d : q_e | χ² (1% / 3%), 8 numbers for 13 |
|---|---|
| 2 : 1 : 3 (charge) | 28.6 / 23.9 |
| 1 : 1 : 3 (B − L) | 1330 / 830 |
| 5/2 : 1 : 3 | 23.6 / 7.8 |
| q_u free | 5.6 / 3.3 at q_u = **2.25 / 2.32** |

**Not confirmed.** The charge rule makes the up quark 15% too heavy (4.2σ). It would need up and down couplings x that differ by about 7%. B − L with equal couplings is far worse. Partner masses proportional to hypercharge are a known mechanism ([Antusch, King, Spinrath, arXiv:1311.0877](https://arxiv.org/abs/1311.0877)).

## 3. Neutrinos

All symmetric matrices built from S, S⁻¹ and A up to second order in each (16 blocks, including the commutator i[S, A] not tried before), real coefficients, matrix or inverse, both orderings, three charged-lepton solutions:

- 1 free number: best χ² 349. 2 free numbers: best 19.3 for 3 degrees of freedom, with a fine cancellation.
- Control, 8 random mixing matrices: best values 2.8 to 49, median 14. So 19 means nothing.

**Null result: S and A do not make the neutrino masses.** That would be natural if S couples to charge, since neutral partners would not see it; but section 2 does not confirm the charge rule. Neutrinos need their own source. If it is a real matrix, the list of allowed delta_CP from Pass 13007 stands (190°–198° or 206°–215° preferred).

The published E6 neutrino prediction (1003.0581: inverted ordering, θ13 ≈ 3°) is excluded as it stands by the measured θ13 ≈ 8.6°.

## 4. What fixes the directions

Renormalizable SO(3) potential for S and n vectors, all invariants to fourth order. For given field values we ask whether couplings exist that make them a stable minimum (semidefinite program; three zero modes are the rotations).

| fields | three unequal eigenvalues and a with three nonzero components |
|---|---|
| S + 1 vector | **impossible** (theorem of Pass 13007, confirmed) |
| S + 2 vectors | none found for 150 random second vectors |
| S + 3 vectors | **stable**, also at the values required by the data |

So the smallest content found has three vectors. This shows existence only: the couplings are chosen to give the data point, so no number is removed.

## 5. Top mass

The prediction M_t = 172.49 or 172.90 ± 0.33 GeV uses a heavy partner for the top and left-right Higgs Parity. The inverse form has such a partner. In the E6 form up quarks have none and the top mass is direct, so that prediction does not carry over. This is a reason from structure; no new number was computed.

## 6. Corrections during the work

- A first version of the potential code divided terms with zero second derivative by 10⁻³⁰⁰ and seemed to contradict the theorem. Fixed; a simple cutting-plane optimizer was then replaced by a semidefinite solver.
- The 13 parallel-track programs left uncommitted were committed unchanged (a057c5e13) after all 13 reproduced their saved results.
