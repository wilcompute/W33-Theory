# Pass 12969 — Correction: the flag route is reopened. The SU(5) lemma assumed the standard hypercharge embedding, and arXiv:1411.0034's alternative embeddings break E₈ directly to the SM with massless Y. Belle II by 2028 is the only test that can move A : B′ by more than 20% (→ 1.9–2.1); front page written

Claude track. Files: `analysis/FLAG_ROUTE_VERDICT.md` (correction banner), `analysis/CLAUDE_TRACK_FRONT_PAGE.md`. Test: `tests/test_toe_pass12969.py`. No new parallel commits.

## 1. Item 1: the 1411.0034 body (read via ar5iv; §§1–4 verbatim, the remainder from summary)

- **Framework:** E₈ ⊃ SU(3) × SU(2) × SU(6), with structure group S(U(n₁) × … × U(n_f)) ⊂ SU(6) (their eq. 2.1). Hypercharge is a vector y in S(U(1)^f), with unification normalisation Σn_a y_a² ≈ 10/3 (eqs. 3.1–3.2).
- **Massless hypercharge:** Σ_a y_a c₁(U_a) = 0 (their eq. 3.3). That is **flux ⊥ Y**, the same condition as Passes 12964–12968.
- **Yet E₈ breaks directly to SM × U(1)s**, because y is not the standard (1, 1, 1, 1, 1, −5) direction. With a non-standard y, the centraliser of the SM is not u(1)_Y ⊕ su(5)′.
- **Their no-go** on Calabi–Yau comes from the index conditions: no solution for every exact-unification embedding (their Table 2), and one approximate-unification case left (eq. 4.13), whose final status was not verified verbatim.

**Correction:** the lemmas of Passes 12964 (trace lemma), 12965 (general centraliser proof) and 12968 (C_E₈(SM) = u(1)_Y ⊕ su(5)′) hold **for standard-embedding hypercharge**. The FLAG_ROUTE_VERDICT "closed" was an over-read (failure mode #2) and now carries a correction banner. **The flag route is reopened.**

The decisive next computation is the S(U(1)⁶) line-bundle index conditions on SU(3)/T². There they reduce to the cubic index formula, which was mild in Pass 12963. A lesson memory was recorded.

## 2. Item 2: ledger factors that could move by more than 20% before 2028

| input | by 2028 | effect |
|---|---|---|
| **Belle II inclusive, ~1–1.5 ab⁻¹** (0.9 ab⁻¹ mid-2026) | null covers 27–32% of B′ | **A : B′ 1.41 → 1.93–2.08** (> 20%) |
| ALPHA Phase I (40–80 μeV) | s_A 0.08–0.16 | ≤ 16% |
| Simons Observatory / ACT lensing vs B′'s ULA prediction (lensing 1.5–3.5% low, Pass 12912) | first ~1% results ~2027–28 | could move the B′ second-DM row; not quantified here |
| JUNO, α_s, M_t | saturated or small | < 5% |

**Only Belle II can move the ledger by more than 20% before 2028.**

## 3. Item 3: cosmology of the 4D model's light triplet

The triplet (μ₀ ≈ 5·10¹⁰) and octet (~6·10¹²) are produced only if T_rh exceeds their masses. Their R-odd fermions decay to the LSP. The R-even scalars decay through λ_T H_u T H_d, and λ_T ≲ 0.06 (Pass 12968) still allows prompt decay at these masses. **No relic or BBN problem identified; no observable signature** (qualitative).

## 4. Item 4: front page

`CLAUDE_TRACK_FRONT_PAGE.md`: ledger state and schedule, closed branches, the reopened flag branch, and lessons.

## Status

A : B′ = 1.41, unchanged.
