# Pass 12965 — Escaping both parallel flag no-gos: 18 line-bundle sums put all three families in one bundle with c₂ ≠ 0 (no sum rule, no E₈ unwinding; Yukawas start at dimension 5); every abelian flux with massless Y leaves an SU(5) unbroken (general proof); E₆SSM-type doublets fix unification only at M_GUT ~ 10¹⁴–5·10¹⁴ GeV, excluded by proton decay

Claude track. Scripts:
- `analysis/toe_pass12965_flag_bundles.py`
- `analysis/toe_pass12965_e6ssm_unif.py`

Each writes the matching `data/toe_pass12965_*.json`. Test: `tests/test_toe_pass12965.py`.

## 0. Parallel fd8bcede5 and 85c9e5b7f (read)

**Flag Yukawa obstruction (fd8bcede5 §1).**
- The three cyclic-root families carry distinct T² charges summing to zero. So only distinct-index cubic couplings are allowed: a symmetric zero-diagonal texture with **s₁ = s₂ + s₃**, hence s₂/s₁ ≥ 1/2 (verified: residual 2·10⁻¹⁵ over 300 random cases).
- Perturbative corrections need ε ≥ 0.485 to reach a ratio of 0.01 (85c9e5b7f §3).

**Flag E₈ instability (fd8bcede5 §4, 85c9e5b7f §1).**
- The canonical bundle has c₂ = 0, so the E₈ bundle is trivial (E₈ bundles on 6-complexes are classified by the degree-4 class).
- An explicit homogeneous unwinding path exists, along which **every** positive quadratic form on Sym²(adj) of the curvature 4-form decreases.

Also in these commits: a W33 flag fusion frame, a squashed CP³ BPS branch, a reduction-dependent energy, and W33 cubical-complex obstructions.

## 1. Item 1: line-bundle sums that escape both no-gos

**Setup:** V = L(μ₁) ⊕ L(μ₂) ⊕ L(μ₃), with Σμ = 0 (Dynkin labels). Net 27s = −ind(V), where ind(p, q) = pq(p + q)/2. c₂(V) = −½Σc₁(Lᵢ)² in H⁴(flag), in the basis {x₁², x₁x₂}.

- **Canonical cyclic roots:** indices (−1, −1, −1) and **c₂ = 0**. This reproduces the parallel results.
- **Search over |p|, |q| ≤ 4:** 45 sums with three net families.
  - The canonical one is the **only** one with c₂ = 0, and the only one with one family per line bundle.
  - **18 sums put all three families in one line bundle, with c₂ ≠ 0 and no anti-families.** Examples: (−1, −2) ⊕ (0, 2) ⊕ (1, 0), with c₂ = (−3, −6); (−3, 0) ⊕ (0, 1) ⊕ (3, −1).
  - The rest carry vectorlike excess, e.g. (6, 0, −3) or (10, 1, −8).
- **Consequences:**
  - (i) c₂ ≠ 0 makes the E₈ bundle topologically non-trivial, so **the parallel unwinding path cannot exist.**
  - (ii) All families have the same T² charge, so **the zero-diagonal sum rule does not apply.**
  - (iii) Tree Yukawas are forbidden (2μ₁ + μ_H = 0 has no solution among the available weights). The first Yukawa is the dimension-5 operator ψψ H_{27(μ₂)} S_{μ₃−μ₁}, or the analogue with μ₂ ↔ μ₃, where S is an End(V) singlet. That is **an FN-type suppression built into the bundle.**
- **Open:**
  - Bianchi: c₂(V_hid) + [W] = c₂(TX) − c₂(V) = (3, 6) in this basis. Effectivity (five-branes) is convention-dependent and not checked.
  - Higgs zero modes from the index-0 bundles (vectorlike pairs).
  - Whether the homogeneous line bundles satisfy the nearly-Kähler instanton condition. *Argued, not computed:* the ω-trace of a homogeneous line-bundle curvature is ∝ (λ, Σ cyclic coroots) = 0, so it is automatically primitive.

## 2. Item 2: every abelian flux with massless Y leaves an SU(5) unbroken (general proof)

Let C be the centraliser of SU(3)_C × SU(2)_L × U(1)_Y in E₆.
- C has rank 3 and contains Y in its centre. C also contains a non-abelian inert SU(2), so Pass 12964's Cartan-only lemma left a gap.
- A flux generator X commutes with the unbroken group, so X ∈ Lie(C). Conjugate X by c ∈ C into the maximal torus span(Y, χ, ψ); c fixes the SM and Y.
- tr(XY) = 0 is preserved, so the conjugate lies in span(χ, ψ) and commutes with SU(5). Therefore **X commutes with c⁻¹SU(5)c ⊃ SM.**

**Abelian flux and massless hypercharge always leave a (possibly flipped/rotated) SU(5) unbroken.** This closes the Pass 12964 gap: SM breaking needs non-abelian flux or a 4D Higgs.

## 3. Item 3: current Belle II inclusive limit

The 2026 limits on B → h X_inv span 10⁻⁴–10⁻⁶ by channel ([arXiv:2610.11335](https://arxiv.org/abs/2610.11335)), and the mass-window exclusion is already charged (Pass 12908). **No B′ row is added**, to avoid double-counting. The recipe (Pass 12964) waits for a dedicated inclusive limit.

## 4. Item 4: E₆SSM-type matter and the closure's unification

One-loop estimate: SM to M_SS = μ₀ = 4.9·10¹⁰, then MSSM plus extras. Mismatch = α₁⁻¹ − α₂⁻¹ at α₂ = α₃.

| extra vectorlike content at μ₀ | M₂₃ (GeV) | mismatch |
|---|---|---|
| none (or complete 27s) | 5.2·10¹⁶ | −6.2 |
| 1 doublet pair | 3.3·10¹⁵ | −3.0 |
| 2 doublet pairs | 5.1·10¹⁴ | −0.9 |
| 3 doublet pairs | 1.4·10¹⁴ | +0.6 |
| + colour triplets | worse | |

The mismatch closes only for M_GUT ≈ 10¹⁴–5·10¹⁴ GeV. Gauge-boson proton decay scales as M⁴; from ~5·10³⁶ yr at 1.9·10¹⁶ (Pass 12950) that gives ~3·10³⁰ yr ≪ 2.4·10³⁴ yr (Super-K). **The E₆SSM-style doublet fix is excluded in our closure.** Unification there needs non-degenerate GUT thresholds.

## Status

A : B′ = 1.41, unchanged. The flag route now has a concrete candidate: one-bundle three-family line-bundle sums. Its open steps are anomaly cancellation (five-brane effectivity), Higgs zero modes, non-abelian SM breaking, and unification thresholds.
