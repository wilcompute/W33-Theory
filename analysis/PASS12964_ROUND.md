# Pass 12964 — Abelian Cartan flux cannot break SU(5) to the SM with massless hypercharge (exact trace lemma on the 27): the flag-manifold route needs a non-abelian bundle; root-orthogonal flux gives an E₆SSM-like 3 × 27; Belle II evidence-row recipe

Claude track. Script: `analysis/toe_pass12964_round.py` → `data/toe_pass12964_round.json`. Recipe appended to `LEDGER_DECISION_SCHEDULE.md`. Test: `tests/test_toe_pass12964.py`. No new parallel commits.

## 1. Item 1: is hypercharge massless with flux? The trace lemma

- **The mass term:** a U(1) generator X carrying internal flux c₁ gets the tree-level Stückelberg term (∂b_k − c_k A_X)² from H = dB − ω_YM, with b_k the B-axions along an H² basis. Massless U(1)s must be trace-orthogonal to every flux generator. (This is the standard heterotic statement; cf. the discussion in [arXiv:1411.0034](https://arxiv.org/abs/1411.0034).)
- **The algebra:** the SM-commuting Cartan generators of E₆ are span(Y, χ, ψ).
- **Verified exactly on the 27 (standard E₆ Z′ charges):**
  - tr(Yχ) = tr(Yψ) = tr(χψ) = 0 and tr(Y²) = 5;
  - χ and ψ are **constant on every SU(5) multiplet**, while Y is not.
- **Lemma:** write X = aY + bχ + cψ. Massless Y requires tr(XY) = 5a = 0, so X ∈ span(χ, ψ), so SU(5) is unbroken. **For abelian Cartan flux, a massless hypercharge and SU(5) → SM breaking exclude each other.**
- **Scope:** Cartan-valued fluxes, the class of Pass 12963's homogeneous line bundles. Non-Cartan abelian directions (e.g. inside a non-abelian centraliser such as SU(3)_R) are not covered.

## 2. Items 2–3: consequence for the flag route; low-energy content

- **The 12963 index result:** three families of every component iff the flux is ⊥ a root. It applies to fluxes in span(χ, ψ), which keep three families but **leave SU(5) intact.**
- **Low-energy content:** three complete 27s (E₆SSM-like: Q, u, d, L, e, N, D, D^c, H_u, H_d, S per family). Higgs doublets are present. Complete SU(5) multiplets leave the closure's α₁ mismatch unchanged (Pass 12962).
- **To reach the SM on SU(3)/T²**, one of:
  - (a) a **non-abelian** homogeneous bundle (e.g. pulled back from the CP² projections), the analogue of the CY constructions of 1411.0034;
  - (b) 4D Higgs breaking (the parallel 27 + 351′ + adjoint vacuum, with its doublet tuning).
- Item 2 (a full E₈ embedding of hypercharge) is answered by the lemma for the abelian case. The non-abelian case is the open step.

## 3. Item 4: Belle II evidence-row recipe

The B′ factor as a function of a future 90% CL inclusive limit:

| limit | 10⁻⁵ | 3·10⁻⁶ | 10⁻⁶ | 3·10⁻⁷ | 10⁻⁷ | 3·10⁻⁸ |
|---|---|---|---|---|---|---|
| B′ factor | 1.00 | 0.68 | 0.38 | 0.11 | 0.009 | 0 |

That moves A : B′ = 1.41 to about 2.1 at 3·10⁻⁶, 3.7 at 10⁻⁶, and effectively excludes B′ at 10⁻⁷. Recorded in the schedule file.

## Status

A : B′ = 1.41, unchanged. The flag-manifold three-family route is pinned to its open step, a non-abelian homogeneous bundle.
