# Pass 13038: a parity-odd background is the unique symmetric link from the Δ triplet to the D triplet; supersymmetry with a Z3 R twist gives a shape rule

Claude track, 21 December 2026. Follows [Pass 13037](PASS13037_ROUND.md). Script: `toe_pass13038.py`, data `data/toe_pass13038.json`.
Parallel commit 5c6823edb (`GUARD_DERIVATION.md`, exchange-schedule classification) was read; it does not address the partner mass
term.

## 1. The symmetric connector between the two triplets

On the twelve-flux torus I took a neutral background profile f(x, y) built from plane waves with momenta 3q. That makes it periodic under
the one-third translations, so it commutes with X⁴ and Z⁴. I made it invariant under the 120° rotation and computed its lowest-Landau-level
matrix M_ab = ∫ ψ_a f ψ̄_b directly (Gram matrix exact to 2e−15).

| profile | commutes with U, X⁴, Z⁴ | K = +3 → K = +3 | +3 → triplet A | +3 → B, C |
|---|---|---|---|---|
| even, momenta 3q, any orbit (8 tested) | yes | 0 or small (trivial class) | **0** | 0 |
| **odd under z → −z, momenta 3·(first level)** | yes (2e−15) | 0 | **1.54** | 0 |
| odd, higher orbits | yes | 0 | 0.10, 4e−4, 3e−5 | 0 |

**Why even profiles fail:** the 180° rotation has eigenvalues (+, +, −) on the +3 triplet and (+, −, −) on triplet A. The two triplets
match under the 120° rotation and the qutrit translations, but have opposite overall parity. So only a parity-odd background can link
them.

**Uniqueness:** the +3 → A block has three equal singular values (0.8888). It is a pure intertwiner, i.e. the "identity" coupling in
the G162 sense, as Schur requires. It maps nothing into B or C.

**What this gives and what it does not:**
- If D's light–heavy coupling carries this profile (Y_D ∝ M_odd) and Δ's does not (Y_Δ ∝ 1 into the +3 triplet), D lands in triplet A
  with unit coupling and K gives 3 : −1.
- Used as a mass mixing instead, it gives D an effective 3m + λ²s²/m, never −m. The profile must enter the coupling, not the mass.
- Open: an SO(10) operator that applies the odd profile to D and not to Δ, while forbidding the plain ψφX coupling for D. The 60°
  rotation survives only if the background is also odd internally, e.g. under B−L → −(B−L).

## 2. Shape with 6D supersymmetry and a rotation-invariant R twist

Gauge Wilson lines preserve supersymmetry, so the shape potential comes only from a Scherk–Schwarz R twist. With the rotation-invariant
Z3 (1,1) twist, the curvature of V at ω per multiplet, in units of k_p − k_3 = 11.96, is:

| multiplet | curvature |
|---|---|
| gravity (g, B⁺; gravitino) | −12 |
| tensor | −4 |
| gauge-neutral vector | −4 |
| gauge-neutral hyper | **+4** |
| 45 vector multiplet with the Z3 B−L line | **0** (the R twist only permutes its characters) |

**Rule:** ω is a minimum iff **H₀ > T + V₀ + 3** (neutral hypers, tensors, gauge-neutral vectors). For one tensor and the 6D anomaly
condition H − V = 244, moduli hypers easily satisfy it. This replaces the non-supersymmetric count of Passes 13036–37 with a criterion.
It is conditional on a 6D (1,0) bulk and that twist.

## 3. Flux along SO(10) cannot separate D from Δ

The 16 weights sum to zero, so any Cartan flux gives both chiralities on the 16 (2000 random directions). Three chiral families need a
flux outside SO(10), e.g. E6's U(1)_ψ. That flux is equal on D and Δ in one 10, so flux alone cannot separate them (idea 3 of Pass
13037 closed).

## 4. Family SU(3) Klein lines in E8 ⊃ E6 × SU(3)

With diag(−1,−1,1) and diag(1,−1,−1) in the family SU(3):
- the 3 carries (1,0), (1,1), (0,1), one each;
- the 8 has 2 periodic Cartan states and 6 twisted ones, two in each nontrivial class.

The set is rotation symmetric, so its Casimir term is stationary at ω (Pass 13036 sum rule) and adds no tadpole. Each (27, 3) family
sits in a different character. For flux-charged families a Z2 line is a half-period translation, so the families would be the three
half-period images. Not developed.

## Status

- **Found:** the unique symmetric link from the Δ triplet to the D triplet is a parity-odd neutral background. It is a pure intertwiner.
- **Rule:** with a Z3 R twist, the shape is a minimum iff H₀ > T + V₀ + 3.
- **Closed:** separating D and Δ by flux.
- **Open:** the SO(10) operator for D's coupling, and the S hierarchy.

This is not a theory of everything.
