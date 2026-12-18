# Pass 12977 — The W(3,3) twist is the twist that splits a family; one E₈ carries at most one such family; the local anomaly audit has a unique solution; the flavour verdict of Pass 12976 is corrected

Claude track. Scripts: `analysis/toe_pass12977_{flavour,e8_families,audit}.py`. Data: `data/toe_pass12977_*.json`. Test: `tests/test_toe_pass12977.py`.

## 1. Correction: flavour under parity

Pass 12976 reported P ≈ 4·10⁻⁴ and "fails". That scan used Y = x M⁻¹ x†, which holds only when every heavy mass exceeds x v′. Carrasco-Martinez, Hall, Harigaya and Langhoff ([arXiv:2506.20708](https://arxiv.org/abs/2506.20708)) use the opposite limit for the third family: M₃ < x₃v′, so y_b is *linear* in x₃.

Redone with exact light states, the same seven observables, and no more charge choices (3150) than the null:

| model | P |
|---|---|
| textbook Froggatt–Nielsen (null) | 0.19 |
| parity, seesaw limit (reproduces 12976) | 0.0006 |
| parity, exact, any M | 0.017 |
| parity, exact, light third-family down partner | **0.021** |

**Corrected verdict:** parity flavour is viable but not favoured. It is about nine times less generic than the null, not 400 times. The main tension left is V_ub, 4–5 times too large at the median. The hierarchies are still put in as charges, not explained.

**Localisation does not supply them.** Bulk zero modes here are flat. A Fayet–Iliopoulos profile for the gauged 3B would localise Q and Q^c, but equally for all families, because they carry the same charges. A family-dependent source is still missing.

## 2. The W(3,3) twist and the family-splitting twist are the same class (exact)

Pass 12976 found 480 order-3 elements X of E₈ that split one 27 into Q, Q^c and L on three different family weights. **Every one of them has centraliser SU(9).** They are the A₈ twist e₈ = 80 + 84 + 84 from which W(3,3) is built. So are the local twists at fixed points 1 and 2 (g₀X and g₀X⁻¹). The third point has E₆×SU(3).

This answers the open question of Passes 12975–12976: there is an explicit map, and the substrate's ℤ₃ acts as *colour centre × family phase*. It still acts trivially on zero modes, so it is not itself the κ = 1/3 symmetry.

All 6561 twists are tabulated in the data file. A₈ twists also occur with other gauge groups (18 or 24 modes), so the statement is one-directional: splitting ⇒ A₈, not A₈ ⇒ splitting.

## 3. Why three: two separate statements that meet at 3

- **At most one split family per E₈.** For one 6D adjoint on T²/ℤ₃ with any line-bundle flux, the net number in each weight is 2·(flux) + Σ s(phase), with s = 0, ⅓, −⅓. Summed over the 64 states of (16, 4) the flux is a trace and vanishes. A colour-twisted fixed point contributes zero, because the three colour classes run over all three phases. Only the remaining point contributes, at most 1. **So N_family ≤ 1 per E₈.**
- **The twist needs three copies.** The A₈ twist has anomaly class 1 mod 3 in (E₈)₁ (Holotrade 68df33f). Used alone, it is consistent only for a multiple of three copies.

**With k copies twisted identically: 3 | k, and N ≤ k. The smallest consistent case allows three families and no more.**

What this does not show:
- k = 3 is the minimum, not derived. k = 6 is also allowed.
- The anomaly can be cancelled differently, for example by a D₇ twist in a second E₈ (§4).
- Three E₈ factors are not a perturbative 6D heterotic string, whose gauge rank is too small. They would need a field-theory or F-theory setting, not constructed here.
- The Standard Model must sit in a diagonal subgroup, and that breaking is not built.

## 4. A consistent string example, and what it says about κ

E₈×E₈ on T⁶/ℤ₃ with one Wilson line (A₈ twist, D₇ twist). Full massless spectrum computed; the standard embedding is reproduced as a control.

- SU(3)³ cubic anomalies cancel, and the mixed 3B anomalies are universal (zero).
- Net **12 trinification families**: 3 split ones from the untwisted sector, one per complex plane, plus 9 unsplit ones. A realistic model needs more Wilson lines.
- 3B is exactly gauged and anomaly-free. But the states that cancel its anomaly are 9 vectorlike pairs per SU(3), each with total charge ±1. **Giving them mass needs a charge ±1 vev, which breaks B completely.** This explains, for this model, why level-1 strings keep giving κ = 0 (Pass 10965).

## 5. Anomaly audit of the colour-centre SO(10) orbifold

Using von Gersdorff's fixed-point formulas ([hep-th/0612212](https://arxiv.org/abs/hep-th/0612212)), including the internal-Lorentz anomaly Pass 12976 did not consider:

| phase of the three 10s at the SO(10) point | extra zero modes | 3221 / SO(10) | Lorentz–gauge | Lorentz–gravity |
|---|---|---|---|---|
| no 10s | 0 | 0 | **nonzero** | 16/3 |
| 0 | 10 | 0 | nonzero | 26/3 |
| **1** | **0** | **0** | **0** | −4/3 |
| 2 | 10 | 0 | nonzero | 26/3 |

**Three 16s plus three 10s per family, with the 10s at phase 1, is the unique choice** that cancels the bulk box anomaly and all local gauge and Lorentz–gauge anomalies and adds no light states.

Remaining:
- **Gravity:** the bulk needs 234 neutral fermions of opposite chirality (or a mixed-chirality arrangement). These are unmotivated. The local −4/3 also needs neutral brane fields.
- **κ:** its local anomalies are fractional but sum to an integer. If κ is purely discrete there is no local gauge parameter, so I argue that only the sum matters. If it descends from U(1)_B, local Green–Schwarz axions are needed.
- **Global:** π₆(SO(10)) = 0, so no 6D global gauge anomaly. Mixed discrete anomalies in 6D were not checked.

## 6. Strong CP and λ(v′) = 0 in the orbifold (argued)

- D-parity × π-rotation swaps fixed points 1 and 2. It forbids unequal H_L and H_R couplings after summing over them, so the tree-level λ(v′) = 0 survives. Corrections are ~(v′/Λ)² ~ 10⁻¹¹.
- θ is removed only by this symmetry times CP. CP must be broken for the CKM phase by a field S that is odd under both factors. Then (|H_R|² − |H_L|²)GG̃ appears with θ ~ 8π²(v′/Λ)²(S/Λ).
- **The cutoff is now Λ ~ 4–6·10¹⁶ GeV, not M_Pl, so this matters:** θ ~ (2–4)·10⁻¹⁰ (S/Λ). It requires S/Λ ≲ 0.3 and puts the neutron EDM at ~5·10⁻²⁷ e·cm for S/Λ = 0.1 and an O(1) coefficient. That is an estimate, not a prediction.

## 7. The top mass as a test

| inputs | σ(M_t), GeV | 54 vs 45 (172.45 vs 172.86) |
|---|---|---|
| today | 0.48 | 0.8σ |
| HL-LHC + lattice α_s (±0.0005) | 0.34 | 1.2σ |
| FCC-ee threshold + lattice (±0.0003) | 0.18 | 2.3σ |
| FCC-ee, Tera-Z α_s (±0.0001) | 0.13 | 3.1σ |

After that, unknown GUT-scale thresholds are the limit. The future errors are assumptions guided by [arXiv:2506.15390](https://arxiv.org/abs/2506.15390) and [arXiv:2612.04481](https://arxiv.org/abs/2612.04481).

**Independent check:** eq. 2 of 2506.20708 gives M_t = 172.78 at α_s = 0.1180, inside our 172.45–172.86, with slope 362 GeV per unit α_s against our 387.

## 8. Parallel commits read

db5485160 and 6fd6fae21 (18 Dec), in full. They prove a classification of 27 rank-five frames and derive its transport (S₅, SO(5)). 6fd6fae21 §"Order three" warns that its order-3 permutations must not be identified with colour triality without a representation map. That warning is respected: Section 2 is about E₈ conjugacy classes, and no link to their 27 is claimed.

## 9. Status

Stronger: the W(3,3) link, the anomaly structure, flavour viability. Unchanged: no gravity, no derived hierarchies, no explanation of the Higgs tuning or the cosmological constant. Ledger unchanged (A : B′ = 1.53). **Not a theory of everything.**
