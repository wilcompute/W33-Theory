# Pass 13016 — The draft survives a from-scratch check

Claude track. Independent programs in `research/flavour_check/`, script `analysis/toe_pass13016_cp.py`, data `data/toe_pass13016_cp.json`, test `tests/test_toe_pass13016.py`. Draft updated: [flavour_note.pdf](../manuscripts/flavour_note/flavour_note.pdf).

## 1. Independent check

`independent.py` imports nothing from the repository: component fields written by hand, scipy integrator, inputs typed from arXiv:2510.01312 Table 2 at 10¹² GeV with the errors given there, random starting points. It adds effects left out before (both up partners U and Q with their factor 2, mixing of the third-family quark and lepton doublets with the 45).

| | draft program | independent |
|---|---|---|
| χ² (10 numbers for 13) | 2.5 to 3.1 | **2.6** (each of the 24 best starts) |
| arrow | 0.0010, −0.0103, 0.245 | 0.0008, −0.0088, 0.244 |
| k | 0.85 | 0.84 |
| factor 3, freed | 3.002 ± 0.025 | **3.007 ± 0.023** |
| gamma without gamma as input | 63.8° ± 0.3° | **64.0° ± 0.4°** |
| \|V_us\| without it as input | 0.2240 ± 0.0012 | 0.2237 ± 0.0011 (measured 0.2252 ± 0.0008) |
| random mixing matrices with χ² < 5 | 1 of 800 | 2 of 400 |
| x_D | 0.009 | 0.012 |

The difference in x_D comes from the added doublet mixing. The quoted chance is now about 1 in 400, or about 2% with eight variants.

**Loop coefficients, three ways.** The hand version first disagreed twice. (a) The Standard Model control failed because the mixed vertex was computed without both couplings present. (b) The lepton coefficient came out as +9/8 instead of −3/8, because the heavy doublet was contracted without conjugating one index. `invariants.py` settles it: the Yukawa tensors are found numerically as the unique Spin(10) invariants. Results −1/2, −3/8, −1/6 as in Pass 13013. With the whole 16 of scalars light, quark and lepton coefficients agree exactly, which no bookkeeping error would reproduce.

## 2. One lepton CP source

The coupling psi Sigma X₄₅ phi gives X = 1 − i eta [a]× for lepton doublets, and the light matrix becomes X M₀ Xᵀ exactly. The triplet numbers are refitted for every eta.

| solution | delta at eta = 0.03 | largest asymmetry / observed |
|---|---|---|
| v′ = 10¹¹ | 202° | 3·10⁻⁸ |
| v′ = 4.7·10¹¹ | 164° | 2·10⁻⁴ (numerically uncertain) |
| v′ = 7·10¹² | 195° | 0.02 |
| v′ = 1.8·10¹³ (delta near 0) | 354° | 0.18 at eta = 0.1 |

- **The asymmetry is not explained** by this source at an acceptable scale. The estimate is unflavoured and simplified.
- **delta = 180° is fragile.** eta = 0.03 already shifts it by 15 to 22°. The natural size, vacuum over cutoff, is 0.02 to 0.06. So the prediction is 180° within about ± 20 to 30°, unless the coupling is forbidden. The draft now says this.

## 3. The factor 3

Three routes tried on paper, none gives it:

- **Vacuum of one symmetric 10 × 10 field** (singlet and 54 together): the two eigenvalues solve a quadratic equation with free coefficients. Any ratio is possible, none is preferred.
- **Loops on the heavy partners:** they rescale the 10 as a whole, and this cancels in x² /M.
- **B − L linear, 1 + (B − L) = 1/3 on D and 1 on the doublet:** the right number, but D and its conjugate would get 1/3 and 5/3. Parity forbids that for a family-symmetric term.

So it stays an input.

## 4. Neutron EDM

With the dimension-7 operator of arXiv:2506.20708 (eq. 2.27) and v′ = 5·10¹¹ GeV, theta ≈ 6·10⁻¹⁴ C and d_n ≈ 10⁻²⁹ e cm for C = 1: out of reach. Loop contributions with a tau and bottom quark that are mostly their partners were **not** computed. arXiv:1905.12722 warns that they can be larger. This is the main theoretical risk for the strong CP claim and is point 9 of the review request.

## 5. Review request

[REVIEW_REQUEST.md](../manuscripts/flavour_note/REVIEW_REQUEST.md) asks the other assistant to attack the draft in ten points, starting with a derivation of the loop coefficients without reading our code.
