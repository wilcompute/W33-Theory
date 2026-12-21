# Pass 13045: a hexagonal twisted-torus realisation (families on twist 1, partners on its fourfold twist-4 cover, exact rotation lift); the odd link is unsuppressed on a hexagonal base; the parallel track's items taken over

Claude track, 21 December 2026. Follows [Pass 13044](PASS13044_ROUND.md). Script: `toe_pass13045.py`, data `data/toe_pass13045.json`.
The parallel track has paused. Its five open items are taken over here where possible. Its uncommitted files (family_anomaly,
exchange_cover, induced_band, joint_surface, kernel_geometry, charged_cubics) were read for their docstrings only and not touched.

## 1. A rotation-compatible twisted torus

Lattice Heisenberg group Γ_N with (a,b,c)(a′,b′,c′) = (a+a′, b+b′, c+c′+Nab′):

- **Half-period translations.** In Γ₄ the half translations u = (½,0,0) and v = (0,½,0) have commutator c = 1. Rescaled to the half
  lattice, they generate Γ₁. So **the twist-4 nilmanifold over Λ is a fourfold cover of the twist-1 nilmanifold over Λ/2**, with deck
  group E[2].
- **Rotation.** R(a,b) = (−b, a−b) lifts to an automorphism of Γ₁: (a,b,c) → (R(a,b), c + (−2ab + b² − 2a − 3b)/2), integer-valued. On
  sample elements the lift has **order exactly 3**.

**The realisation:**
- **families:** fibre charge 3 on the twist-1 nilmanifold sees 3 flux units, so 3 families;
- **partners:** fibre charge 3 on the twist-4 cover sees 12;
- **split:** the families are the E[2]-invariant K = +3 triplet (Pass 13042), and the 120° rotation is an exact symmetry;
- **base shape:** the equal flux triple of Pass 13044 holds the base hexagonal.

This is the geometric form of the covering picture of Pass 13026, and it puts the paper's ingredients (arXiv:2612.30255: twist 4,
fibre modes, Scherk–Schwarz Casimir) in our symmetry. Not built: the OM5 planes and the E8 wall in a rotation-compatible quotient.

## 2. The odd link on a hexagonal base (the parallel's item 3; my item 4)

Harmonic ceiling exp[−π(p²Y/X + q²X/Y)/24] (from the parallel's `frontier_scale.py`):

| base | first odd harmonic |
|---|---|
| paper's rectangle, X/Y = 203.27 | 2.8e−12 |
| square or hexagonal, X/Y = 1 | **0.88** (0.31 at q = 3) |
| our hexagonal odd link (Pass 13038) | singular value **0.889** |

So **the suppression is a property of the paper's stretched base, not of the mechanism.** On a hexagonal base the link is of order one.

## 3. Robustness of the 3 + 9 split (the parallel's item 1, partly)

- **Index.** The counts 12 (cover) and 3 (quotient) are index-theorem numbers (twist × fibre charge). Shears and weak warping do not
  change them.
- **Split.** The split into 3 + 9 is the E[2] character. It survives any perturbation that commutes with the half translations.
- **OM5 planes.** The planes sit at x, y ∈ {¼, ¾}, and both half translations permute these positions (checked). Their warp profile
  therefore commutes with E[2]: **the 3 + 9 split survives the sourced warping.**
- **Not done:** charged-field couplings to the wall bundle and the paper's u, v quotient signs on charged fields. The parallel found
  the right sectors exist with one unit of u or v momentum.

## 4. E6 content: positivity

For (n₂₇, n₇₈) = (3, 3), (6, 2), (8, 1), the odd T = 1 lattice with a = (3, 1) and b = (−4, −1), (−4, −2), (−3, −1) has positivity vector
j = (−8, −7). **All pass.** The flux sits in U(1)_ψ ⊂ E6 (27 = 16₁ + 10₋₂ + 1₄), so it adds no extra vector and no extra 6D anomaly.

## 5. The K4 link (the parallel's item 4, partly)

The factor-3 operator K is the adjacency of K4 (Pass 13027): eigenvalues 3, −1, −1, −1. The parallel's K4 crystal (srs net) has Bloch
Laplacian 3 − A(K4) at zero momentum: 0, 4, 4, 4. So **the acoustic branch of their crystal (the Newtonian 1/r Green function) is our
K = +3 sector (Δ), and the optical branches are the K = −1 sector (D).** Their exchange crystal and our partner masses are the same
K4 algebra at zero momentum. Deriving the routing rule from eligibility is in their uncommitted `exchange_cover.py`; I did not
continue it.

## 6. Lepton texture below v_R

τ includes Higgs Parity, which v_R breaks. Δ has B−L = 0, so the odd background Σ_b does not touch the lepton partners at tree level.
A δ term needs a loop connecting Δ to Σ_b through the D sector, roughly x_D²/16π² ≈ 1e−6 times O(1) factors, against the bound 2e−3.
**Safe by about three orders of magnitude** (an estimate, not a computation).

## Not done

- S hierarchy (my item 5): no mechanism found. e^{−2π} remains numerology (Pass 13025).
- The parallel's items 2 (nonlinear gravity from exchange constraints) and 5 (absolute Newton constant) are not attempted. They need
  their exchange framework, and their latest result (β = 3/4 for the single-field model) already rules out the simplest version.

## Status

- **Built:** a hexagonal twisted-torus realisation of the covering picture with an exact order-3 rotation lift.
- **Shown:** the odd link is order one on a hexagonal base, the 3 + 9 split survives the OM5 warping, E6 positivity holds, the K4
  crystal and the K operator coincide at zero momentum, and the δ term is estimated safe.
- **Open:** a rotation-compatible OM5/wall quotient, the S hierarchy, and gravity.

This is not a theory of everything.
