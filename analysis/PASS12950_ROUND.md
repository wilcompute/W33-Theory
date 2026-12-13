# Pass 12950 — The finite-unification closure's bottom sector is structurally excluded: y_b/y_τ = 0.77 is fixed below M_SS, and no states at or above it reach 1; completion A's quarks make unification worse

Claude track. Script `analysis/toe_pass12950_round.py`. Data `data/toe_pass12950_round.json`. Test `tests/test_toe_pass12950.py`.

**The closure being tested** (Passes 12948–12949): g_t² = (8/5)g² at M_X, plus tan β = 1 SUSY at M_SS = μ₀(M_t). It predicts M_t = 172.68 (172.53–172.85). Its open failures are α₁, off by −5.0 at M₂₃ = 1.9×10¹⁶, and y_b/y_τ = 0.71.

**Method:** add vectorlike chiral-superfield pairs at M_V with one-loop Δb (GUT-normalised b₁):

| state | (Δb₁, Δb₂, Δb₃) |
|---|---|
| Q (3,2,1/6) | (0.2, 3, 2) |
| U (3,1,2/3) | (1.6, 0, 1) |
| D (3,1,−1/3) | (0.4, 0, 1) |
| L (1,2,1/2) | (0.6, 1, 0) |
| E (1,1,1) | (1.2, 0, 0) |

The core uses two-loop MSSM gauge running, two-loop y_t, and one-loop y_b and y_τ.

## 1. Completion A's PQ-assisted unification quarks (D + 2Q at μ₀)

| | α₁ mismatch | y_b/y_τ | c = y_t/g at M₂₃ | M₂₃ |
|---|---|---|---|---|
| no extra states | −5.0 | 0.71 | 1.267 | 1.9×10¹⁶ |
| with D + 2Q | **+6.1** | 0.71 | **1.05** | 1.3×10¹⁵ |

**Reading:**
- A's quarks overshoot α₁ and do not touch b–τ.
- They drop c to 1.05, so the closure would need M_t ≈ 175 GeV, which is excluded.
- **A and the finite closure do not merge.**

## 2. Minimal vectorlike scan

**The scan:** 0–2 copies each of Q, U and D, 0–3 of L and E, at M_V = μ₀, 10¹² or 10¹⁴ GeV.

**Targets:** |α₁ mismatch| < 1, |y_b/y_τ − 1| < 0.1, and perturbative couplings.

**Result: 0 configurations.**

**Diagnosis:**
- Over 703 perturbative configurations, y_b/y_τ at M₂₃ spans only **0.64–0.74**.
- **It is already 0.77 at M_SS.** The ratio is set by the SM running below the SUSY scale.
- Nothing at or above M_SS can raise it to 1.
- At tan β = 1 the large-tan β sbottom threshold, which fixes b–τ in conventional FUTs at tan β ≈ 54, is absent.
- Minimal finite SU(5) has only 5-plet Higgs fields, so there is no Georgi–Jarlskog freedom for the third generation.

**So the closure's bottom sector is structurally excluded.** Rescuing it would need a ~30% bottom-Yukawa threshold at M_SS or different Higgs content (a 45_H), and both leave the minimal finite model.

## 3. Higgs mixing for the bottom

Moot, given §2. For the record, the bottom mass alone would need a ~1.4% light-H_d overlap (Pass 12949).

## 4. Proton decay

At M_X ≈ 1.9×10¹⁶ GeV with α ≈ 0.027, dimension-6 decay gives τ(p → e⁺π⁰) ~ 5×10³⁶ yr. That is beyond Super-K (2.4×10³⁴) and Hyper-K (~10³⁵).

Dimension-5 decay through colour triplets is suppressed by sfermion masses at 3×10¹⁰ GeV. **Proton decay is not a constraint here.**

## 5. Falsification status

| part | status | decisive test |
|---|---|---|
| top relation, M_t = 172.68 (172.53–172.85) + GUT-threshold error | consistent (0.1σ); coincidence-level (look-elsewhere ~0.05) | FCC-ee M_t to 40 MeV (~2060), plus a GUT-threshold calculation |
| bottom–τ, FUT requires 1 | **fails (0.71; 0.77 already at M_SS)** | already decided |
| gauge unification | α₁ off −5, needs thresholds; A's content overshoots | — |
| proton decay | ~10³⁶·⁷ yr | beyond Hyper-K |

## Net

**The finite-unification closure is a single-number coincidence (M_t) attached to a model whose bottom sector fails.**
- It is recorded as such: a striking top-mass hit, but not a model.
- It does not change the ledger.
- The structural lesson is general. **High-scale SUSY at tan β = 1 cannot realise b–τ unification**, because the ratio is fixed by SM running below M_SS.
