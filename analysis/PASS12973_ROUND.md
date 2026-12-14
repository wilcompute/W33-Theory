# Pass 12973 — Worldsheet instantons could plausibly give the flag manifold's fractional-charge doublets masses of 10⁶–10¹⁵ GeV, so the flag route is perturbatively closed but non-perturbatively open. The flag is the unique three-family homogeneous nearly-Kähler manifold. Simons Observatory can move A : B′ only from 1.53 to 1.55; Belle II remains the only pre-2030 mover

Claude track. Script: `analysis/toe_pass12973_round.py` → `data/toe_pass12973_round.json`. Test: `tests/test_toe_pass12973.py`.

## 0. Parallel 6f1af1991, 75f9f19d4 (read)

W33 factorised curvature and positivity, Fibonacci magic, staggered constraints, H27 gauging, autonomous clock, tensor gauge ranks, and fault-tolerance audits. 6f1af1991 records Pass 12972 as "read, not independently reproduced". There is no flavour or ledger content to cross-test.

## 1. Item 1: non-perturbative lifting of the Y = 0 (Q = ±½) doublets

**Mechanism:** the two Stückelberg-massive U(1)s leave perturbative global symmetries. Worldsheet instantons wrapping flux-carrying curves break them, and can generate D·D·e^{−A} with m_D ~ M_s e^{−A}, A ≈ 2π(R M_s)² × (curve factor). Estimate with M_s ~ 2·10¹⁷ GeV:

| R M_s | A | m_D (GeV) |
|---|---|---|
| 0.8 | 4.0 | 4·10¹⁵ |
| 1.0 | 6.3 | 4·10¹⁴ |
| 1.3 | 10.6 | 5·10¹² |
| 1.6 | 16.1 | 2·10¹⁰ |
| 2.0 | 25.1 | 2·10⁶ |

Every case is far above collider bounds on fractional charges. Staying above T_rh ~ 10⁸ GeV (no thermal relics, since the doublets are stable by charge conservation) needs R M_s ≲ 1.8.

**Status: the escape is quantitatively plausible but conditional** on the instanton actually generating the D·D operator (zero-mode counting and selection rules, not shown).

**The flag route is perturbatively closed and non-perturbatively open.** This corrects the tone of Pass 12972's "closed": the non-perturbative escape is realistic in scale, not merely formal.

## 2. Item 4: other three-family geometries

The homogeneous nearly-Kähler 6-manifolds are exactly S⁶, S³ × S³, CP³ and F₁,₂ (Butruille's classification), with χ = 2, 0, 4, 6. Their standard-embedding generations |χ|/2 are **1, 0, 2, 3**. The CP³ value matches the parallel index +2 (fd8bcede5 §3).

**The flag is the unique three-family homogeneous nearly-Kähler compactification.** Beyond it one needs non-homogeneous nearly-Kähler or G₂-structure manifolds, or Calabi–Yau manifolds (where 1411.0034 applies).

## 3. Item 2: Simons Observatory lensing on B′

After ACT DR6 (Pass 12971), suppose SO measures A_lens = 1.00 ± 0.01. B′'s ULA branch (0.965–0.985) gets a further factor of 0.002–0.32.

The B′ evidence range runs from the ULA end up to the generic-axion end (0.155, which predicts no lensing suppression). Its midpoint therefore barely moves: **A : B′ goes from 1.53 to 1.55.** SO matters only if the ULA branch is preferred a priori. **Belle II (~2030) remains the only pre-2030 ledger mover.**

## 4. Item 3: cross-track summary

`FLAG_ROUTE_VERDICT.md`, with its Pass 12969–12973 banners, plus the joint-status rows, form the summary for the parallel track: the 24/336 solution sets, the consistency checks, the fractional-charge obstruction, the instanton escape, and the uniqueness of the flag.

## Status

A : B′ = 1.53, unchanged.
