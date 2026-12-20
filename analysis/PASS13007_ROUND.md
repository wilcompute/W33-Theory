# Pass 13007 — The vector is invisible to up quarks: 8 numbers for 10 quark observables, gamma = 63.6 ± 0.4 degrees, and a factor 3 for charged leptons

Claude track. Scripts `analysis/toe_pass13007_*.py`, data `data/toe_pass13007_*.json`, test `tests/test_toe_pass13007.py`. Inputs at v′ ≈ 9·10¹⁰ GeV as in Pass 13006.

**Status in one line:** the quark model of Pass 13006 loses one number and gains a sharp, testable prediction; the charged leptons join with one more number; neutrinos are still open. It is a flavour model, not a theory of everything.

## 1. Correction to Pass 13006

That pass said none of its 9 numbers can be dropped. It had not tested k_u = 0. The vector **can** be removed from the up quarks (χ² 0.01 → 1.50). What remains, in the basis where up quarks are diagonal (heavy partner matrices, light masses = inverse):

    M_u = S  (real diagonal)          M_d = S + mu + i[A]x

Four numbers (mu, A) for six observables (m_d/m_s, m_s/m_b, CKM). Best point, order (u, c, t), S_u = 1: mu = 0.00108, A = (0.00097, −0.0101, 0.2436).

| test | result |
|---|---|
| χ² | **1.50** for 2 degrees of freedom |
| the other 7 placements (which type is real; heavy or direct) | all above 3300 |
| 200 random CKM matrices | none below 5; one at 9.1, next 98 |
| any of mu, A_u, A_c, A_t = 0 | χ² above 5000 |
| S_c left out of M_d (no shared tensor) | χ² 9.3; fitted strength 0.76 ± 0.26, shared value 1 |

**Predictions** from the quark masses, |V_ub| and |V_cb| alone:

| | model | data |
|---|---|---|
| \|V_us\| | 0.2248 ± 0.0019 | 0.2252 |
| gamma | **63.6° ± 0.4°** | 63.2° +2.3 −2.2 ([LHCb, Nov 2026](https://arxiv.org/abs/2611.26449)) |
| alpha | 93.5° ± 0.3° | |
| beta | 22.9° ± 0.5° | |

Equal-quality solutions of the four inputs also exist at |V_us| = 0.2121, 0.2167, 0.2203 and with all angles reversed; the table is the branch chosen by the measured |V_us| and the sign of CP violation. So |V_us| is one value out of four. The two rules that won the race of Pass 13005, |V_us| ≈ √(m_d/m_s) and alpha ≈ 90°, both come out of this one structure (with alpha 3.5° off 90°).

## 2. Charged leptons: a factor 3

Give charged leptons the same S and the same direction of A. In the four heavy-partner solutions the strength of A relative to S is 0.329, 0.330, 0.343 and 0.344 of the down-quark value. This suggests

    M_e = 3 S + mu_e + i[A]x ,   same overall constant as for down quarks.

Nine numbers for 13 observables (10 quark, 3 lepton mass ratios including m_tau/m_b):

| factor | 1 | 3/2 | 2 | **3** | 4 |
|---|---|---|---|---|---|
| χ² (1% theory error on leptons) | 43 000 | 17 000 | 5800 | **10.1** | 3600 |
| χ² (3%) | 6700 | 2800 | 1000 | **3.6** | 860 |

- This is the known Georgi–Jarlskog pattern (m_mu ≈ 3 m_s, m_e ≈ m_d/3). What is new is that it follows from one factor on S, with its corrections: free factor 2.91 or 3.04.
- **Control:** 1 of 64 random lepton mass sets does as well when all eight simple factors are allowed. So the chance is of order 2 to 5%: suggestive, not proven.
- A factor 3 between leptons and quarks is what baryon minus lepton number gives. The scale matters: m_tau/m_b runs. The relation with equal A works **at v′**. If the unification scale were much higher, the factor 3 would survive but the overall constant would not match without extra effects.

## 3. Neutrinos: still open

- Dirac neutrinos of the same form (2 numbers for 5 observables): best χ² 1550. Excluded.
- With any real neutrino matrix and the charged leptons of section 2, delta_CP can only be one of eight values. Preferred by data (Δχ² ≤ 0.3): **190°–198° and 206°–215°**. Also 162°–170° at 0.9 to 1.4. This uses only the charged-lepton fit and the reality of the neutrino matrix.

## 4. Where the vector can come from

In E6 one family is 27 = 16 + 10 + 1. The 10 holds extra partners for **down quarks and charged leptons only**, the two sectors where the vector is needed.

- The parallel track built E8 ⊃ E6 × SU(3) explicitly (`graded_248.py`, uncommitted when read): the matter coupling is d_ABC ε_ijk, antisymmetric in family. If the SO(10)-singlet part of a 27 has a family vector a_k as vacuum value, the mass term is d_1AB × [a]x. Checked here with the committed tensor (`toe_pass13007_e8.py`): d_1AB is **zero on the 16**, and has strength exactly **1 on both** the colour triplets and the lepton doublets. That would give equal A for down quarks and leptons and none for up quarks.
- **Catch:** for a single copy of each fermion this term cancels (symmetric times antisymmetric). It needs two distinct copies, as in a left-right mirrored model. Exchange parity then makes the coefficient imaginary, which is the i in i[A]x. This is an argument, not a built model.
- **Prior art:** Stech and Tavartkiladze ([hep-ph/0311161](https://arxiv.org/abs/hep-ph/0311161), [0802.0894](https://arxiv.org/abs/0802.0894), [1003.0581](https://arxiv.org/abs/1003.0581)) had E6 × SO(3) families with a real matrix for up quarks and one imaginary antisymmetric matrix, acting only in the down and charged-lepton sectors, as source of all mixing and CP violation. They avoid the cancellation with a Higgs in the antisymmetric 351. **The main physical idea is theirs.** Found here independently from the data; the inverse form, the 4-number version, the angle prediction and the factor 3 were not found in these papers.

**Race of the two formulas**, 4 numbers each, same data:

| | χ² | gamma |
|---|---|---|
| inverse form, section 1 | 1.5 | 63.7° |
| E6 seesaw form, G + fA ± A G⁻¹ A | 4.0 | 64.9° |

Both work. Nature may use either; a gamma clearly outside 63°–66° would exclude both. No random control was run for the second form. A direct E6 version with equal couplings and strong partner mixing fails (χ² 1619; 113 with a fifth number).

## 5. Other results

- **No renormalizable potential of one S and one a can work:** the only terms that fix their relative direction are aᵀSa and aᵀS²a. Extremizing gives a_i a_j (s_i − s_j)(λ1 + λ2(s_i + s_j)) = 0, so at most two components of a in the basis of S are nonzero. The data need all three. At least one more field is required.
- **Strong CP:** all partner matrices are Hermitian, so theta is zero at tree level, and zero at two loops by [Hisano et al.](https://arxiv.org/abs/2301.13405). Their three-loop term needs products of two different up-partner (or down-partner) coupling matrices; with family-universal couplings these are orthogonal projectors and the term vanishes. A theta-type neutron EDM above about 10⁻²⁸ e cm would speak against the model. This is an order-of-magnitude argument; the first surviving term was not computed.
- **Information geometry:** S + i[a]x has the form of a quantum geometric tensor (metric + i curvature). That needs a positive matrix. Here the curvature exceeds the bound about five times in the (u, c) block, so with equal normalization this reading fails.
- **Basis-free test:** the parallel track (`FLAVOR_WINDOW.md`) showed that the shared form is equivalent to det B = 0 for one combination of the two matrices.
