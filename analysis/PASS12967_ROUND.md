# Pass 12967 — The light octet + triplet unification fix survives two loops (−5.14 → −0.71 at M_GUT = 1.3·10¹⁶), but it lives only in a 4D model: level-1 heterotic E₈ has no 78 or 351′ chiral zero modes, so the flag route cannot break E₆ to the SM by any tested means; one-bundle Yukawas are generic-anarchic (P = 0) and suppress the top

Claude track. Script: `analysis/toe_pass12967_round.py` → `data/toe_pass12967_round.json`. Test: `tests/test_toe_pass12967.py`. No new parallel commits.

## 1. Item 1: two-loop unification with the light adjoints

Two-loop SUSY gauge running, with B_ij = −6C(Gᵢ)²δ + 2C(Gᵢ)Sᵢδ + 4SᵢCⱼ (reproduces the MSSM B₃₃ = 14). Light chiral (8,1)₀ adds Δb₃ = 3, ΔB₃₃ = 54; (1,3)₀ adds Δb₂ = 2, ΔB₂₂ = 24. Top Yukawa held at a supplied 0.6 (SM) / 0.75 (MSSM); SM below μ₀ = 4.86·10¹⁰.

| | M₂₃ | α₁⁻¹ − α₂⁻¹ |
|---|---|---|
| one-loop baseline (check) | 5.2·10¹⁶ | −6.19 |
| **two-loop baseline** | 1.9·10¹⁶ | **−5.14** (matches Pass 12949's "α₁ off by ~5 at 1.9·10¹⁶") |
| **two loops + triplet at μ₀ + octet at 5.8·10¹²** | **1.26·10¹⁶** | **−0.71** |

**The 86% reduction holds at two loops.** The residual 0.7 is GUT-threshold sized.

## 2. Item 3: the parallel 4D E₆ breaking cannot come from flag zero modes (level-1 obstruction)

In heterotic E₈, 248 → (78, 1) + (1, 8) + (27, 3) + (27̄, 3̄). So:
- **no 351′ ever appears** as a zero mode;
- **chiral (78, 1) adjoints need H¹(trivial bundle) = 0**, because b₁(SU(3)/T²) = 0.

This is the standard level-one Kac–Moody statement: no adjoint or larger Higgs representations. The parallel 27 + 351′ + adjoint breaking (b70f7d2fe), and the light octet/triplet that fixes unification (§1), **cannot come from the heterotic flag compactification.** They belong to the 4D field-theory model only. 27-vevs alone (S, N) break E₆ only to SO(10) or SU(5).

**Flag route, E₆ → SM options tested:**

| option | status | pass |
|---|---|---|
| Wilson lines | excluded (π₁ = 0; free quotients ruin 3 families) | 12962 |
| abelian flux | always leaves an SU(5) | 12964–12965 |
| 4D adjoint / 351′ Higgs | absent at level 1 | 12967 |

The **only remaining route** is a non-abelian bundle with a larger structure group breaking E₈ directly toward the SM (the analogue of 1411.0034's single surviving embedding), or a higher-level / non-perturbative construction.

## 3. Item 2: flavon-texture fair null for the one-bundle families

The families are an SU(3)-isometry triplet. With Yukawa 27³S₂₁S₃₁ and S₂₁ ∈ 10̄, S₃₁ ∈ 8, the texture is Y^{ij} = Sym(T^{ijl}A^k_l) h_k. With random complex flavon vevs and Higgs directions: **P(7 quark observables) = 0** over 4000 draws (median worst miss 2.4 dex), against textbook FN 0.20. **Generic vevs give no hierarchy.** The construction needs an aligned flavon vacuum (SU(3)-family breaking pattern), which is unbuilt.

## 4. Item 4: top Yukawa versus the closure

The whole 27³ coupling, top included, carries ⟨S₂₁⟩⟨S₃₁⟩/M². With FI-induced ε = ⟨S⟩/M ∈ [0.1, 0.3] (anomalous T² U(1)s), y_t ~ cε² ≈ 0.01–0.27 for c = 1–3. That is below the ≈ 0.75 the tan β = 1 closure needs at μ₀, unless ⟨S⟩ ~ M (strong-coupling edge). **The one-bundle evasion of the sum rule costs the O(1) top.**

## Status

A : B′ = 1.41, unchanged.

**The flag-manifold route now has a sharp open problem:** E₆ → SM breaking. Wilson lines, abelian flux and 4D adjoint Higgs are all excluded or unavailable; only a non-abelian direct-breaking bundle remains.

**The light-adjoint unification fix holds at two loops for the 4D model.**
