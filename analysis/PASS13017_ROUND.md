# Pass 13017 — Strong CP survives; the evidence is weaker than claimed

Claude track. Scripts `analysis/toe_pass13017_{theta,stability,washin}.py`, data `data/toe_pass13017_*.json`, test `tests/test_toe_pass13017.py`. Draft updated (5 pages).

## 1. Loop-induced theta

arXiv:1905.12722 warns that theta may reach 10⁻⁶ when bottom and tau are mostly their partners, as in this fit. Checked against the complete leading two-loop result of de Vries, Draper, Patel ([2109.01630](https://arxiv.org/abs/2109.01630), eq. 12):

| case | largest flavour trace |
|---|---|
| universal couplings, random Hermitian masses | 10⁻¹⁶ (zero) |
| fitted matrices | 10⁻¹⁷ (zero) |
| fitted, couplings made non-universal by running (a function of S) | 10⁻¹² |
| non-universal couplings | 10³ |

**Reason.** With Y = x V and V unitary every trace becomes |W_ij|² times a real function. The three-loop term of [2301.13405](https://arxiv.org/abs/2301.13405) vanishes as well. The warning applies to non-universal couplings.

**Extra diagrams of the complete 45.** Crossed two-loop diagrams with U on one side and Q on the other have four mixing factors. They need parity breaking (momenta near v′) and two different up families, so the heavy charm partner suppresses them by (v′/M_U2)² ≈ 10⁻⁵.

| | theta |
|---|---|
| worst corner of momenta 0.1 to 10 v′, ten diagrams | 4·10⁻¹¹ |
| typical | 4·10⁻¹⁵ |
| without the charm suppression | 2·10⁻⁷ (excluded) |
| limit | 1.2·10⁻¹⁰ |

**Status:** survives. The last part is an estimate with simplified loop functions, and it is point 9 of the review request. Operators from the cutoff (Pass 13016) give about 10⁻¹³.

## 2. Other allowed terms

Coefficient range with Δχ² < 4, in units of the largest S entry:

| term added to M_D | allowed |
|---|---|
| real symmetric arrow | −0.9 to 2.4% of the arrow |
| a aᵀ or [a]² | **−0.0022 to 0.0017** (natural size \|a\|² = 0.06) |
| S² | −0.25 to 2.1 |
| i{S,[a]}, [S,[a]], i[Sa] | unlimited: absorbed in a or in quark phases |

So terms quadratic in the arrow must be 30 times below their natural size. Renormalizable couplings linear in the fields give none. Heavy messengers with unit couplings are excluded.

## 3. Significance, corrected downwards

- Masses and mixing both random: 2 of 400 below χ² 5 (smallest 0.3). Same as before, 1 in 200 to 400.
- **The search history counts.** The form came from the scan of 819 texture pairs in Pass 13006. There, 1 of 20 random data sets had a better best fit and 3 of 20 had χ² < 2.3. So the chance for the whole search is **of order 10%**, not 2%. The draft now says that the support from existing data is weak and that new measurements have to decide.

## 4. Matter excess: wash-in leptogenesis

[Wash-in leptogenesis](https://arxiv.org/abs/2011.09347) turns a primordial right-handed-electron charge into B − L. It needs strongly coupled right-handed neutrinos above about 10⁵ GeV and **no CP violation in the lepton sector**.

- All four neutrino solutions of Pass 13015 qualify: lightest 2·10⁵ to 5·10¹⁰ GeV, K = 7 to 600. Strong coupling also removes the dilution problem of Pass 13010.
- Yield: B − L = −0.300 per unit charge (reproduces the published −3/10). Needed: electron charge over entropy **8·10⁻¹⁰**.
- **Catch:** above T_WR, W_R exchange converts the electron charge into nu_R, where it is lost. The charge must be made between 10⁵ GeV and 4·10⁹ GeV (for v′ = 4.7·10¹¹). There is no source yet. Decays of the partners do not provide one, since universal couplings remove their CP asymmetry at one loop.
- The mechanism of [2210.16207](https://arxiv.org/abs/2210.16207) (first-order SU(2)_R transition) needs lighter right-handed neutrinos than these.

So delta = 180° and the matter excess no longer exclude each other, but the source is missing.
