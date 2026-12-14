# Pass 12972 — The alternative-hypercharge flag solutions carry massless fractionally charged exotics: every three-family solution up to box 3 (336) has Y = 0 doublets with electric charge ±½, and a block-sum theorem forbids any SM-singlet mass term at any order. The flag route is perturbatively closed

Claude track. Script: `analysis/toe_pass12972_box3.py` → `data/toe_pass12972_box3.json`. Test: `tests/test_toe_pass12972.py`.

## 0. Parallel e6dc9cf17, 4aa606d06 (read)

Dynamical metric selection, loop response, H27 braiding QCA, temporal W33 interferometry, gauged fractal matter and magic-state factories. e6dc9cf17 records Pass 12971 as "not independently reproduced in this pass". There is no flavour or ledger content to cross-test.

## 1. Item 1: the Y = 0 doublets cannot be lifted perturbatively (block-sum theorem)

**Neutrality:** every 4D operator is an integer vector x in the six U(1)s. It must be neutral under the T² weights (two conditions), the two massless U(1)′s, Y and the trace. These six conditions span ℝ⁶, so **x ∝ (1, …, 1)**.

**The theorem:**
- A mass term D_S D_S × (SM singlets)ⁿ has x = 2·𝟙_S + Σ(e_a − e_b), with each singlet joining equal-Y indices.
- Equal-Y singlets preserve the totals inside each hypercharge block: B₁ = {0,1,2} (Y = −⅓), B₂ = {3,4} (⅙), B₃ = {5} (⅔).
- The target (1, …, 1) has block totals (3, 2, 1), which would need S to have block counts (1.5, 1, 0.5). That is impossible.

**So no SM-singlet vev, at any order, gives these doublets a mass.**

**Physics:** Y = 0 doublets have electric charge Q = T₃ = ±½. These are the **massless fractionally charged exotics** that non-GUT hypercharge embeddings generically bring (Schellekens' charge-quantisation theorem). Stable fractional charges are excluded experimentally.

## 2. Is there a clean solution at larger flux? Box |p|, |q| ≤ 3

- 2,152,089 massless-Y weight sets (vectorised).
- **No** three-family solution with net-zero exotics, and **no** fully clean spectrum.
- **Known-positive control:** the relaxed criterion (allowing Y = 0 doublets) reproduces **exactly the 24** box-2 solutions of Pass 12970, and finds **336** in box 3, all with Y = 0 doublets.

## 3. Items 2–4: D-flat U(1)′ breaking, flavour and unification

These are **moot**: the light fractional charges exclude the solutions before flavour or unification matter. Recorded, not computed.

## 4. Status of the flag route (updates FLAG_ROUTE_VERDICT.md)

| embedding | status |
|---|---|
| standard hypercharge | SU(5) unbroken in every channel (Passes 12962–12968) |
| alternative Y = (−2,−2,−2,1,1,4)/6 | three chiral families, one Higgs pair, tree top, anomaly-free massless U(1)′s, effective five-branes (Passes 12970–12971), **but** massless Q = ±½ doublets with no perturbative lifting (12972) |

**Perturbatively closed.** The only escape is a non-perturbative mass for the Y = 0 doublets: the two Stückelberg-massive U(1)s leave global symmetries that worldsheet or brane instantons can break, allowing e^{−A}·DD terms. **Not built.**

## Status

A : B′ = 1.53, unchanged.
