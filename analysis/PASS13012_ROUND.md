# Pass 13012 — Why the arrow skips up quarks: one real multiplet cannot carry it

> **Correction (Pass 13013):** a pair of 10s does not carry a singlet arrow to the light masses; they are symmetric for any number of 10s. Section 3 holds for U and N only. The loop factors of section 4 used partial multiplets; with complete ones and no lepton arrow the couplings can be exactly equal.

Claude track. Scripts `analysis/toe_pass13012_*.py`, data `data/toe_pass13012_*.json`, test `tests/test_toe_pass13012.py`.

## 1. Correction: the heavy partners are not in the 16

Passes 13010 (section 5) and 13011 (sections 4 to 6) read the partners (U, N), (D, E) as doublets of an SU(2) next to SU(4), so that X = (B − L)/2 + T3. In Higgs Parity the partners are singlets of both weak groups. The SU(2) in that reading would be a further gauge group SU(2)_C with

    1/alpha_X = (2/3)/alpha_3 + n/alpha_C,   n = 1 or 2.

Running up from v′, the left side minus the first term reaches zero at 4 to 7·10¹⁴ GeV. alpha_C < 1 needs breaking below 1.6 to 4.6·10¹⁴ GeV, but the heaviest partner has 6·10¹⁵ to 3·10¹⁶ GeV: too heavy by a factor **25 to 110**. **This reading is excluded**, and with it the explanation of P and hypercharge by one vacuum of the parallel track *if its doublet index is an extra SU(2)*. If it is SU(2)_R, the partners carry no such index. The charge patterns themselves (0 : 1 : 1 and 2 : 1 : 3 in absolute value) remain as fit results. The second one is simply the electric charge, the rule first tried in Pass 13008.

## 2. What SO(10) allows

| home of down and lepton partner | factor 3 in S | equal arrow | x_e/x_d at L | gauge load (limit 251) |
|---|---|---|---|---|
| 120 (D and singlet E) | automatic, if S is along B − L | automatic | √2, not 1.1 | 429: **excluded** |
| **pair of 10s (D and heavy lepton doublet)** | one tuned number (singlet + 54) | **automatic** | 1; data want 1.10 | **140: allowed** |

(x = 0.55; load in units 2π/alpha at 3·10¹⁶ GeV, with a 45 per family for the up partner)

A singlet E exists only in the 120 among 10, 45, 54, 120, 126, 210. [Hall and Harigaya](https://arxiv.org/abs/1905.12722) already restricted themselves to 10, 45 and 54 for this reason.

## 3. Why up quarks skip the arrow

Mass terms of Weyl fermions are symmetric. The family vector gives an antisymmetric family matrix. For **one real multiplet** per family the SO(10)-invariant form is symmetric, so

    a_k eps_ijk F_i F_j = 0   identically.

- U sits in a real 45, N in a real singlet or 45: **no arrow, to all orders in SO(10)-singlet couplings**. The zero seen in Pass 13011 (better than 1%) is then exact because of statistics, not small by choice. The neutrino partner matrix is symmetric for the same reason; with real couplings it is real, as assumed for delta_CP.
- D and the lepton doublet sit in a **pair** of 10s: the arrow survives, and it is equal for both because they are in the same multiplets.
- The family-blind mass is then also common to D and leptons, while U has its own. This removes the puzzle of mu_e/mu_d = 0.63: the blind mass of U, hidden in S, shifts the two by different amounts. It is (1 − rho)/(3 − rho) of the common one, in units of r.
- Checked on explicit SO(10) matrices: one invariant form each on 10 and 45, both symmetric; the 54 direction symmetric; the 45 direction (B − L) antisymmetric.
- **Prior art and a condition.** Symmetric real masses plus imaginary antisymmetric ones from a 45 field Sigma are in Hall and Harigaya, eq. 42. Their simplest version does the opposite of what the data need: a B − L vacuum gives the arrow to U and D, and none to the lepton doublet. So the arrow must be an SO(10) **singlet**, the 10 must be doubled, and a 45 field must not couple to the family vector in the up sector. Why down partners are doubled is now the open question.

## 4. Fits of the viable version

The lepton leg was recomputed from the general one-loop formula: partner x_e² and neutrino +x_n²/2 without vertex part (for a singlet E: x_e²/2 and −3/2 x_n²).

| x_e/x_d at 3·10¹⁶ GeV | 1.00 | 1.06 | **1.10** | 1.14 | 1.18 |
|---|---|---|---|---|---|
| χ² (1% lepton error) | 47 | 9.6 | **4.3** | 13 | 35 |

- A 10% difference is needed. Running from a higher scale gives −1% per decade, the wrong sign. SO(10)-breaking operators of relative size M_U/M_string ≈ 0.05 to 0.1 could do it. That is an estimate.
- **Mixing of q_L3 with the heavy quark doublet in the 45**, which lowers m_b, was tested as the source: best χ² 38, no help. The fit absorbs it in mu_d and A.
- With a singlet E, equal x_e = x_d and a large neutrino coupling x_n ≈ 1.4 would fit (χ² 10, V_us 0.2254). But this needs the 120, so it is not available.
- **Count:** S (3), mu_d, mu_e, A (3), r, c, x_e/x_d: 11 numbers for 13 observables. Earlier passes did not count c = 3 as a number since it was tied to a charge. In this version it is one.

## 5. Other results

- **Baryon asymmetry.** The CP source needs the electron partner coupling. With x_e = x_d below 0.7 the best case is 0.06 of the observed value (0.5: 0.03). **This mechanism is closed in the viable version.**
- **N with the same blind mass as U** would give degenerate neutrinos of order 50 eV. Excluded. N needs its own mass matrix.
- **delta_CP** for a random real neutrino matrix: no preference among the branches (each bin 8 to 20%).
- **W mass on the parallel track's wall**, with their gauge profile and warping: m_W ≈ 1.1 g₅ (units of v₅, wall width 1) for small g₅. Combined with g₄² = 3g₅²/4 this fixes v₅² times the width to (97 GeV)². A wall heavier than about 1.2 TeV then needs a scalar self-coupling above 16π². So if the doublet index is the weak one, the wall must be at the TeV scale or strongly coupled.
- Their 18 local scripts and the note were committed unchanged at the user's request (86abb6954).

## 6. Where this leaves the frame

Gained: a reason for the exact zero, for the equal arrow and for the mu ratio, in a version with affordable gauge running. Lost: the automatic factor 3 and leptogenesis. The predictions in [FLAVOUR_PREDICTION_SHEET.md](FLAVOUR_PREDICTION_SHEET.md) do not depend on this choice: gamma 63.7° to 63.9° and |V_us| 0.2248 in the fits here, inside the sheet's ranges.
