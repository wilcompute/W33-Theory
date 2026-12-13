# Pass 12944 — Cross-track: the parallel track's Yukawa texture cannot give the up-type hierarchy if saturated; information per year; the F-theory "agreement" is M_t drift; programme summary

Claude track. Script `analysis/toe_pass12944_round.py`. Data `data/toe_pass12944_round.json`. Test `tests/test_toe_pass12944.py`. Summary: `analysis/QUARTIC_ZERO_PROGRAMME_SUMMARY.md`.

## 1. Cross-track flavour test (parallel commit 707dcacb2)

**The input.** The parallel track's tetraquadric model has all minimum-order Yukawa coefficients vanishing, which gives the lower-bound texture n = [[4,4,5],[4,4,5],[5,5,6]] (`analysis/TOE_20261213_EXACT_SPINOR_INTERACTIONS_YUKAWA_PROTECTED_CONTROL.md` §4).

**The test.** If the bound is saturated, Y_ij = c_ij ε^n_ij with O(1) complex c_ij (log-normal 0.5, random phase). The target is the up-type hierarchy, m_c/m_t ≈ 1/290 and m_u/m_c ≈ 1/600, each within 0.5 dex.

| texture | best ε | P(both ratios) | median m₂/m₃ | median m₁/m₂ |
|---|---|---|---|---|
| parallel, saturated | (any) | **0.0000** | 0.35 | 1×10⁻³ |
| Froggatt–Nielsen control [[8,6,4],[6,4,2],[4,2,0]] | 0.20 | 0.55 | 2.3×10⁻³ | 1.9×10⁻³ |

**Reading:**
- **Rows and columns 1 and 2 carry identical powers, so two generations come out comparably heavy.** The saturated texture cannot produce the up-type hierarchy.
- The control shows the test can succeed.
- So the model needs the 1–2 degeneracy broken at higher order, or a different charge assignment.
- This is a conditional statement about a lower bound, offered to the parallel track as a target. Their texture is stated as a lower bound, not as the actual exponents.

## 2. Information per experiment per year

| experiment | bits | by | bits/yr |
|---|---|---|---|
| broadband axion search to 1.5 meV | 0.79 | ~2045 | 0.041 |
| Belle II 50 ab⁻¹ | 0.57 | ~2042 | 0.036 |
| haloscopes, A's band | 0.17 | ~2033 | 0.024 |
| FCC-hh top partner | 0.78 | ~2075 | 0.016 |
| FCC-ee M_t | 0.24 | ~2060 | 0.007 |

The bits are three-model values from the ledger.

## 3. Neutrino likelihood refit

The Bayes factor BF(m_ν1 = 0 : free) is **1.64** for the Gaussian matched to the Bayesian limit and **1.74** for the one matched to 0.053. The mild preference is robust to the reconstruction.

## 4. Trials for the derived-structure "agreements"

- **The F-theory M_SS.** At 2012 inputs (M_t = 173.2, α_s = 0.1184), μ₀ = 1.1×10¹⁰ GeV, a factor 4.4 below the paper's M_SS = 5×10¹⁰ (fixed by its unification requirement). Today's 0.5σ agreement (Pass 12932) comes from the top-mass drift since 2012, not from a prediction. It is one of the 12 scales already counted in Pass 12943's look-elsewhere (P = 0.52).
- **√(μ₀ M_P):** forced by LVS (Pass 12937).
- **α_A⁻¹ ≈ 150–220 against 27:** a margin, not a coincidence.

**None of the derived structures adds evidence.**

## 5. Programme summary

`analysis/QUARTIC_ZERO_PROGRAMME_SUMMARY.md` covers:
- what is established, with numbers;
- what is ruled out, and what was corrected along the way;
- what is open;
- which experiments decide it, ranked by information per year.
