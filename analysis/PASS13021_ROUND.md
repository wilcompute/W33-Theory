# Pass 13021 — A flat Higgs on a torus gives equal family couplings; strong CP needs them equal to 3 parts in 10 000

Claude track. Script `analysis/toe_pass13021_flux.py`, data `data/toe_pass13021_flux.json`, test `tests/test_toe_pass13021.py`.

## 1. Families as planes conflict with the model

Pass 13020 took one family per hidden complex dimension. Then every cubic coupling is antisymmetric, so the family × Higgs × partner matrix has rank 2 and cannot be universal. One family of each type would stay massless and not mix. That contradicts the fits. So the cubic coupling can supply the arrow **or** the families, not both.

## 2. Families as flux modes

Alternative: a torus with three flux units has exactly three lowest waves psi^a. A coupling is the overlap of psi^a, its partner and the Higgs.

| Higgs profile | coupling matrix |
|---|---|
| flat (no flux) | **identity, to 10⁻¹⁵** |
| 5% ripple | deviates by 3% |

So universality is automatic if partner and family see the same flux and the Higgs sees none. In E8 → SO(10) × SU(4) this is possible: flux along a direction of the family SU(3) leaves the Higgs 16 neutral.

**Not new here:** three flux units as one qutrit, and profiles as Weyl operators with Gaussian weights exp(−pi n²/6), are in Pass 11927 (and 11904) and in the literature ([1211.4317](https://arxiv.org/abs/1211.4317), hep-th/0404229). Reproduced as a check. New is the use: it produces the universality that strong CP safety requires.

## 3. How equal must the couplings be?

A general (complex) deviation epsilon in x revives the two-loop gauge term of arXiv:2109.01630:

| epsilon | theta (loop function set to 1) |
|---|---|
| 10⁻³ | 4·10⁻¹⁰ |
| 10⁻² | 4·10⁻⁹ |
| 10⁻¹ | 4·10⁻⁸ |

Limit 1.2·10⁻¹⁰, so **epsilon < about 3·10⁻⁴**. Deviations that depend only on S, as from running, are harmless (Pass 13017). This is a strong requirement: the Higgs must be flat to about 5·10⁻⁴, or a family symmetry must protect it. Higher-dimensional operators of relative size 10⁻² (vacuum over cutoff) would already be too large unless they are family-universal. **This is a new weak point of the model.**

## 4. The symmetric matrix S

Masses localized at points of the torus give M = sum of m_p v_p v_p⁺, with v_p on a cubic curve of the Hesse pencil (checked). That is the form S = V Vᵀ of Pass 13009. Four points reproduce each fitted matrix exactly, three do not (0.01% for M_U, 0.5% for M_D). But four points have 12 numbers for 9 entries. **So geometry can hold the matrices and predicts nothing about them.**

## 5. The size of the arrow

The arrow is about 3·10¹² GeV. A B − L vacuum of 10¹⁶ GeV with wave number n on the torus is reduced by exp(−pi n²/6): n = 4 gives 2·10¹². So a modest wave number suffices. Since n and the shape of the torus are free, this is a possibility and no explanation.

## 6. Known string models

SO(10) with adjoint fields needs a higher level of the gauge algebra. The known three-family models of that type ([Kakushadze and Tye, hep-th/9605221](https://arxiv.org/abs/hep-th/9605221)) have one adjoint. This model needs three 45s for matter plus a 45 and a 54 for breaking, as massive states. Massive excitations of the gauge multiplet could play that role, but their masses would have to lie far below the string scale. No construction with this content was found. The search was short.

## 7. Review

The external review of the draft is still open. Section 3 is the kind of point it should find, and it has been added to the request.
