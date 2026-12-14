# Flag-manifold three-family route: one-page verdict (Passes 12961–12968 with parallel 5ee4dc8e4, fd8bcede5, 85c9e5b7f)

> **CORRECTION (Pass 12969): the "closed" verdict below is an over-read.** The lemmas of Passes 12964, 12965 and 12968 assume the **standard** embedding of hypercharge, Y ∈ SU(5)_GUT ⊂ E₈ (Y ∝ (1,1,1,1,1,−5) in the SU(6) commuting with SU(3) × SU(2)); that is where C(SM) = u(1)_Y ⊕ su(5)′ comes from.
>
> [arXiv:1411.0034](https://ar5iv.labs.arxiv.org/html/1411.0034) uses E₈ ⊃ SU(3) × SU(2) × SU(6), structure group S(U(n₁) × … × U(n_f)) ⊂ SU(6), and **alternative** hypercharge vectors y with unification normalisation Σn_a y_a² ≈ 10/3. Its massless-hypercharge condition Σ_a y_a c₁(U_a) = 0 (their eq. 3.3) is the same flux-⊥-Y condition used here, yet E₈ breaks **directly** to SM × U(1)s, because y is not the standard direction. Their no-go on Calabi–Yau comes from **index conditions**, which on the flag manifold collapse to a single cubic (Pass 12963).
>
> **Pass 12970 update:** the exact-normalisation alternative embedding Y = (−2,−2,−2,1,1,4)/6 gives 24 configurations (|p|,|q| ≤ 2) with exactly three chiral SM families and massless Y. The only leftover is (1,2,0) doublets, chiral under two extra U(1)′s and vectorlike under the SM. Tree-level Yukawas are allowed.
>
> **Pass 12971 update:** in all 24 the massless U(1)′s are anomaly-free (control: wrong convention 13.8, random vector 342) and the five-brane class is effective. **16 of 24 have exactly one Higgs pair and a renormalizable top operator Q u^c H_u.** The six Y = 0 doublets have no renormalizable singlet mass term, so lifting them needs U(1)′ breaking at higher order.
>
> **Pass 12972 update:** every alternative-embedding three-family solution up to box 3 (336) carries net Y = 0 doublets with **electric charge ±½**. A block-sum theorem forbids any SM-singlet mass term at any order. The perturbative spectrum therefore has massless fractional charges and is excluded.
>
> **Pass 12973 update:** worldsheet instantons (A ≈ 2π(R M_s)²) would give the Y = 0 doublets masses of ~10⁶–10¹⁵ GeV for R M_s = 0.8–2, far above collider bounds. That is quantitatively plausible but not derived. The flag is the unique three-family homogeneous nearly-Kähler manifold (generations 1, 0, 2, 3 for S⁶, S³ × S³, CP³, F₁,₂).
>
> **Status: PERTURBATIVELY CLOSED, NON-PERTURBATIVELY OPEN** (instanton lifting of the fractional-charge doublets, conditional on the D·D operator being generated). Excluded: Wilson lines, standard-embedding flux, and level-1 adjoint Higgs. Open: alternative-embedding line-bundle sums S(U(1)⁶) on SU(3)/T².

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

**Decision (superseded, Pass 12969):** ~~closed unless (i)–(ii) are constructed~~. Escape (i) is the published framework of 1411.0034 (alternative y-embeddings). The flag route is reopened pending the S(U(1)⁶) index search on SU(3)/T². The 4D E₆ model (iii) remains a phenomenological comparator, not a derived TOE.
