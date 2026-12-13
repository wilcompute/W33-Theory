# Magnetic flavour: one-page verdict (Passes 12953–12958 with parallel 35192561d … b70f7d2fe)

Claude track, 2026-12-13. Scope: the parallel track's magnetised-T⁴ construction. Charge-1 matter has 3 lowest-Landau-level (LLL) modes, the charge-2 Higgs has 12, and the multiplication Sym² H₁ → H₂ is an isometry (35192561d). Every entry below is measured with the same fair-null statistic:

> **P = fraction of random draws putting all seven quark observables** (m_c/m_t, m_u/m_c, m_s/m_b, m_d/m_s, |V_us|, |V_cb|, |V_ub|) **within 0.5 dex.**

**Calibration:** textbook Froggatt–Nielsen (FN) gives P ≈ 0.20 (Pass 12944), robust to priors and tolerance (12946).

## What the construction does derive

| result | status |
|---|---|
| Any symmetric Yukawa is reachable; the Higgs vev direction selects it | exact (parallel, 35192561d) |
| C₃-invariant vacuum ⇒ rank 2 (massless first family) | exact (parallel) |
| Negative local quartic or top loop ⇒ concentrated / perfect-square vacuum ⇒ rank 1, CKM = 1 | exact selection (12954–12955). The leading order is known: Alonso–Gavela–Isidori–Maiani 1306.5927 |
| Stabilisers that keep concentration: quartic-only radial potential (12955), integrated-norm sextic (3c494e553) | exact for the shape objective |
| A sum of r coherent states ⇒ rank ≤ r | exact (parallel 3c494e553) |
| Transpose parity D(−δ) = D(δ)ᵀ ⇒ rank-1 + relative Wilson lines gives a degenerate light pair; rank-2 gives a δ² third | exact (60662d1e0 + 12955) |
| CP violation is generic once relative Wilson lines are on (median J ~ 10⁻⁴) | numerical (12955) |
| Top-only selection switches on 0.35–1.5 decades below μ₀ (two-loop) | numerical; threshold-normalisation dominated (12958) |

## What it does not derive: every tested completion

| completion | best P | reference |
|---|---|---|
| rank-2 C₃ block + ε first family | 0 (0.0034 with supplied hierarchy) | 12953 |
| general H27 texture (600 starts) | misses by 0.92 dex | 12953 |
| +λ local quartic, one or two sectors | 0 (democratic) | parallel 6f5a3d390 |
| −λ concentrated + attractive two-sector coupling | 0 (exact zeros) | 12954 |
| top loop + relative Wilson lines (full chain) | 0 / 360 | 12955 |
| C₃ vacuum + relative Wilson lines | 0 broad-hierarchy hits | parallel 60662d1e0 |
| three-centre chain, as published (shared ε) | 0 / 2000 | 12956 |
| three-centre, Q shared, mass-preferred ε, best ordering | **0.012** | 12956 |
| three-centre with displaced H_d wells | ≤ 0.015 → 0 | 12957 |
| three-centre clustered (Taylor / FN-like attempt) | ≤ 0.00125 | 12958 |
| three-centre leptons (Pass 12946 criteria) | 0.015 best of 6 orderings (FN 0.027, anarchy 0.009) | 12957 |

## Diagnosis

The masses can be produced, though only with a supplied ε. **The mixing cannot.**

The doublet Q is one field, so the up and down left rotations share Q's evaluation geometry. Every vacuum structure tested gives CKM in one of three forms, never the observed V_us ≈ √(m_d/m_s) ≫ V_cb ≫ V_ub:
- ~ε (aligned);
- O(1) (reordered);
- anarchic (displaced or clustered).

The missing ingredient is a **family-ordered texture**: either additive charges (FN) or a symmetric texture zero (Fritzsch/GST). No tested mechanism in the magnetic geometry supplies one.

## Decision

**Pause the magnetic-flavour branch on the Claude track.** Resume only if a construction names a family-ordering selection rule before being tested.

**Pre-registered look-elsewhere rule (item 2, Pass 12958).** The construction already has at least 9 free choices: the quartic sign, the stabiliser, κ, the centres, the chain potential, ε, the Wilson orientations, δ and the orderings. So a future magnetic completion counts as evidence only if its **pre-declared** configuration class reaches **P ≥ 0.20** (FN parity), or reaches P ≥ 0.02 with **zero** additional free choices. Post-hoc best-of-N values are divided by N.

The A : B′ ledger (1.27) is unaffected: flavour never entered it.
