# Pass 12962 — On the flag manifold, Wilson-line breaking and three families exclude each other (π₁ = 0; free quotients give 1.5 or 1 generation); light 27s cannot repair the closure's α₁ mismatch; C-DM has no decisive test before FCC-ee; both forecast inputs hold up

Claude track. Script: `analysis/toe_pass12962_round.py` → `data/toe_pass12962_round.json`. Test: `tests/test_toe_pass12962.py`. No new parallel commits since 5ee4dc8e4.

## 1. Item 1: the parallel flag-manifold three-family vacuum versus the SM and our closure

- **Wilson lines:** SU(3)/T² is simply connected (π₁(SU(3)) = 0 and T² connected ⇒ π₁(G/T) = 0). So the standard-embedding E₆ **cannot be broken by Wilson lines**, the usual heterotic route to the SM.
- **Free quotients:** a quotient by a freely acting Γ, which would allow Wilson lines, gives χ/(2|Γ|) generations: **1.5 (Z₂), 1 (Z₃), 0.5 (Z₆)**. Three families and Wilson-line breaking are therefore **mutually exclusive** on this manifold.
- **What breaking remains:** E₆ → SM must come from 4D Higgs fields, e.g. the parallel track's 27 + 351′ + adjoint vacuum (b70f7d2fe), which carries its own doublet–triplet tuning, or from additional flux.
- **Our tan β = 1 closure:** each 27 is a complete SU(5) multiplet set (10 + 5̄ + 1 + 5 + 5̄ + 1), so light 27 matter shifts b₁, b₂, b₃ equally (Δb = 3 per 27). **The closure's α₁ mismatch (Pass 12949) is unchanged at one loop.** E₆ would need non-degenerate thresholds, as any GUT does.
- **Verdict:** a genuine three-family *E₆* route, standard in the literature ([arXiv:1107.3573](https://arxiv.org/abs/1107.3573), [arXiv:1210.5933](https://arxiv.org/abs/1210.5933)), but not yet an SM route. The breaking mechanism is the open step.

## 2. Item 2: C-DM in the forecast

| C-DM handle | when | decisive? |
|---|---|---|
| M_t band 172.50–172.85 (P(inside \| C-DM) ≈ 0.95 vs 0.45 for A, B′) | FCC-ee ≳ 2045 | yes, but after 2040; HL-LHC σ ~ 0.2 GeV cannot resolve a 0.35 GeV band |
| Inflation: polynomial α-attractors, n_s = 1 − 2(k+1)/[(k+2)N] = 0.970–0.973 | Simons Observatory / LiteBIRD | **no**: r is set by the free scale μ and can be unobservably small |
| Prescription I vs Higgs-dilaton (II) via evolving dark energy (Pass 12928) | DESI DR3 / Euclid ~2027–30 | partial: moves the prescription factor (0.25–1.0) |
| ARS leptogenesis branch: degenerate GeV HNLs (T_osc ~ 10⁵ GeV) | SHiP ≳ 2031 | only for the optional ARS branch |

**C-DM has no decisive test before FCC-ee.** It enters the 2027–2041 forecast only through DESI's effect on its prescription factor.

## 3. Item 3: haloscope reach q from couplings

A's g = 0.4–1.7 g_KSVZ (log-uniform). DFSZ-level sensitivity (g_DFSZ = 0.39 g_KSVZ) covers all of A's band. KSVZ-level covers the share with g ≥ g_KSVZ, which is 0.37.

q = P(DFSZ reach) + P(KSVZ only) × 0.37 = **0.31–0.68** for P(DFSZ) ∈ [0.2, 0.5] and P(KSVZ only) ∈ [0.3, 0.5]. This is consistent with the q ∈ [0.3, 0.6] assumed in Pass 12961. **The haloscope row (P(signal | A) ≈ 0.43) stands.**

## 4. Item 4: Belle II luminosity robustness

B′ coverage, as min / mean / max:

| luminosity | coverage |
|---|---|
| 1 ab⁻¹ | see JSON |
| 1.5 ab⁻¹ | 0 / 0.32 / 0.61 |
| 2.5 ab⁻¹ | 0.06 / 0.41 / 0.68 |
| 3.5 ab⁻¹ | 0.11 / 0.46 / 0.72 |
| 5 ab⁻¹ | 0.15 / 0.52 / 0.76 |

**Coverage depends only weakly on luminosity.** A one-year slip in the 2030 target moves the mean by about 0.05, so the conclusion "Belle II ~2030 is the first decisive test, aimed at B′" is robust.

## Status

A : B′ = 1.41, unchanged.
