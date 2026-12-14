# Pass 12970 — Alternative hypercharge on the flag manifold: Y = (−2,−2,−2,1,1,4)/6 (exact unification normalisation) gives 24 line-bundle configurations with exactly three chiral SM families and massless Y. The only leftover is six (1,2,0) doublets chiral under two extra U(1)′s; tree-level top Yukawas are allowed

Claude track. Scripts:
- `analysis/toe_pass12970_alt_hypercharge.py`
- `analysis/toe_pass12970_alt_box2.py`

They write `data/toe_pass12970_alt_*.json`. Test: `tests/test_toe_pass12970.py`. Parallel fa2f312a9 (replica RG, teleportation, coin topology) is quantum information, so there is nothing to cross-test.

## 1. Item 2: conventions, verified

**Decomposition:** E₈ ⊃ SU(3) × SU(2) × SU(6), with 248 = (8,1,1) + (1,3,1) + (1,1,35) + (3,2,6) + c.c. + (3̄,1,15) + c.c. + (1,2,20). The dimensions sum to 248.

**Derived from SU(5) × SU(5)′ with standard Y, with 6 = 5′ + 1:**
- Q is in (3,2,6) at Y_a = 1/6;
- u^c and d^c are in (3̄,1,∧²6) at Y_a + Y_b = −2/3 and 1/3;
- L is in (1,2,∧³6) at −1/2;
- e^c is in (1,1,35) at Y_a − Y_b = 1.

Net left-handed count = −ind(weight), with ind(p, q) = pq(p + q)/2. For real representations, take one representative per conjugate pair.

**Check:** standard Y with any massless flux (which forces w₆ = 0) gives an **SU(5)-complete spectrum in 6561/6561 configurations** (n_Q = n_u = n_e, n_d = n_L).

## 2. Item 1: the S(U(1)⁶) search (1411.0034 framework)

- **Candidate vectors:** Y_a = k_a/6 with Σk = 0 and normalisation Σ(2Y)² within 5% of 10/3 gives 10 alternative vectors. **Only Y = (−2, −2, −2, 1, 1, 4)/6 carries all five SM charges.** It has Σk² = 30, so the normalisation is **exactly** 10/3, and block structure S(U(3) × U(2) × U(1)).
- **Search:** line bundles |p|, |q| ≤ 1 give no solution. With |p|, |q| ≤ 2 there are 9.8M weight sets; after the massless-Y filter (Σ Y_a w_a = 0), 54,289 remain.
- **Result: 24 configurations** give **exactly three chiral families of Q, u^c, d^c, L and e^c**, with no chiral exotics in any other SM representation. The one exception is six (1,2,0) doublets. Example: W = (−2,1), (1,0), (2,−1), (−2,−1), (0,1), (1,0).
- **Extra U(1)s:** S(U(1)⁶) has four besides Y. The flux spans H² (rank 2), so exactly **two extra U(1)′s remain massless** (computed). The Y = 0 doublets come in complement pairs with opposite U(1)′ charges, so they are **chiral under U(1)′ but vectorlike under the SM.** They can pair up once U(1)′ is broken by SM-singlet vevs (the (1,1,0) components of the 35, also charged under U(1)′).
- **Comparison:** in 1411.0034 every exact-unification embedding fails the index conditions on Calabi–Yau manifolds. **On the flag manifold, the exact embedding (−2,−2,−2,1,1,4)/6 succeeds at the chiral level.**

## 3. Item 4: tree-level top Yukawa

The E₈ cubic (3,2,6)(3̄,1,∧²6)(1,2,∧³6) is invariant when the indices partition {0, …, 5}. Its T² charge is Σ_all w_a = 0 automatically, so **renormalizable Yukawas are allowed**. Example: Q₃ u^c₀₁ H_{u,245}, with Y = 1/6 − 2/3 + 1/2 = 0. This avoids the ε² top suppression of the one-bundle sums (Pass 12967), **provided H_u exists as a (vectorlike) zero mode**. The index does not decide that; it is open.

## 4. Item 3: pre-2028 lensing test of B′'s ULA branch

From Pass 12912: the ULA component predicts CMB lensing 1.5–3.5% low.
- **ACT DR6 (2.3%):** 0.65–1.5σ.
- **Simons Observatory (1%, ~2027–28):** 1.5–3.5σ.

**Candidate rule-(a) change, not applied:** the measured ACT DR6 lensing amplitude (A_lens ≈ 1.013 ± 0.023, from memory and to be verified) would multiply B′'s ULA branch by roughly 0.13–0.56. The generic-axion branch (0.155) is unaffected, so the row's upper edge would not move. Deferred to a pass that verifies the number and states the rule.

## 5. Flag route status

**REOPENED and advanced.** The alternative-embedding construction gives:
- three chiral SM families;
- massless Y;
- exact unification normalisation;
- tree-level Yukawas allowed.

**Open:**
- the extra U(1)′ breaking and its anomalies (Green–Schwarz);
- vectorlike Higgs zero modes;
- the anomaly class of this bundle (c₂ not yet computed);
- whether the Y = 0 doublets can be lifted.

## Status

A : B′ = 1.41, unchanged.
