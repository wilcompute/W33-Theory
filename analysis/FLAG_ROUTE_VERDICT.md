# Flag-manifold three-family route: one-page verdict (Passes 12961–12968 with parallel 5ee4dc8e4, fd8bcede5, 85c9e5b7f)

Claude track, 2026-12-14. **Route:** perturbative heterotic E₈ × E₈ on the nearly-Kähler flag manifold SU(3)/T², with homogeneous gauge bundles.

## What works

| result | status | pass |
|---|---|---|
| Three net families of 27 from the cyclic-root bundle (χ/2 = 3) | exact; known construction (1107.3573, 1210.5933) | parallel 5ee4dc8e4; checked 12961 |
| Three families of *every* component under a flux iff the flux is ⊥ a root (f(y) = −3 + y³·cubic) | exact | 12963 |
| 18 one-bundle three-family line-bundle sums with c₂ ≠ 0: no E₈ unwinding, no zero-diagonal sum rule | exact search \|p\|,\|q\| ≤ 4 | 12965 |
| Anomaly: c₂(TX) − c₂(V) = curve class 6C₁ + 3C₂, effective (five-branes) | exact pairing | 12966 |
| Homogeneous line bundles are nearly-Kähler instantons | argued from the canonical-connection structure | 12966 |
| Higgs doublets in the family 27s; Yukawa at 27³S₂₁S₃₁ | exact selection rules | 12966 |

## What fails

| obstruction | status | pass |
|---|---|---|
| **Wilson lines:** π₁ = 0; free quotients give 1.5 / 1 / 0.5 families | exact | 12962 |
| **Abelian flux with massless Y always leaves an SU(5)** (trace lemma, general centraliser proof) | exact (tree-level Stückelberg) | 12964–12965 |
| **Any structure group:** centraliser of the SM in E₈ is u(1)_Y ⊕ su(5)′ (branching (24,1)+(1,24)+(10,5)+…), so with no Y-flux the structure group ⊂ SU(5)′ and SU(5)_GUT is unbroken | exact branching (tree-level Stückelberg) | 12968 |
| **No 78 / 351′ chiral zero modes at level 1** (b₁ = 0), so no 4D adjoint Higgs breaking | standard | 12967 |
| Canonical bundle: Yukawa sum rule s₁ = s₂ + s₃; E₈ unwinding | exact (parallel) | fd8bcede5, 85c9e5b7f |
| One-bundle sums: random flavon vevs give P = 0; y_t ~ ε² ≪ 0.75 | numerical / estimate | 12967 |

## Verdict

The flag manifold gives a genuine, protected three-family **E₆** theory. Within perturbative, level-1, smooth heterotic compactification with tree-level Stückelberg masses, **it cannot reach the Standard Model gauge group with a massless hypercharge.** Every breaking channel is closed:
- Wilson lines;
- abelian flux;
- any structure group inside the SM centraliser;
- 4D adjoint Higgs.

**Escapes (not built):**
- (i) A Stückelberg-evasion criterion of the kind discussed for Calabi–Yau manifolds in [arXiv:1411.0034](https://arxiv.org/abs/1411.0034). Not verified here, and that paper finds an index no-go for all but one embedding.
- (ii) Higher-level or non-perturbative (F-theory-like, five-brane) constructions.
- (iii) Accepting a 4D E₆ field theory below the compactification scale with 351′/78 Higgs from elsewhere. That is the parallel track's 4D model, whose light-adjoint unification fix holds at two loops (Pass 12967) and requires λ_T ≲ 0.06 to keep λ(μ₀) = 0 (Pass 12968).

**Decision:** the flag route is **closed on the Claude track** unless one of escapes (i)–(ii) is constructed explicitly. The 4D E₆ model (iii) remains a phenomenological comparator, not a derived TOE.
