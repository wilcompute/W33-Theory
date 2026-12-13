# Pass 12959 — Ledger refresh with 2026 data: the post-JUNO normal-ordering preference lowers A's ordering factor (0.843–0.916 → 0.842–0.852), A : B′ 1.27 → 1.21; PDG 2026 M_t = 172.60 gives μ₀ = 4.9·10¹⁰ GeV; Belle II already charged; parallel S⁶ radion is not B′'s; magnetic family ordering is the known Gaussian FN mechanism

Claude track. Script: `analysis/toe_pass12959_ledger_refresh.py` → `data/toe_pass12959_ledger_refresh.json`. The ledger row was changed in `analysis/toe_ledger.py`. Test: `tests/test_toe_pass12959.py`. The control value in `tests/test_toe_pass12912.py` was updated with its provenance.

No new parallel commits since c12c6b04e.

## 1. Item 1: ledger against 2026 inputs (change-policy rule (a), new data)

| input | source | effect |
|---|---|---|
| **Neutrino ordering:** post-JUNO global fit, Δχ²(IO − NO) = 4.6 (no atmospheric) / 9.4 (with SK + IceCube); JUNO + long-baseline Bayes factor 10.18 for NO | [arXiv:2601.09791](https://arxiv.org/abs/2601.09791) (JHEP04(2026)089), [arXiv:2609.37895](https://arxiv.org/abs/2609.37895) | Replaces NuFIT 6.0 (6.1 / ~0). A favours IO (P_A(IO) = 0.579 from leptogenesis, Pass 12902), so its factor drops from **0.843–0.916 to 0.842–0.852**. A = 0.0258–0.0380 (was −0.0408). **A : B′ = 1.21** (was 1.27). |
| **M_t:** PDG 2026, 172.60 ± 0.27 GeV | [PDG 2026 listing](http://pdg.lbl.gov/2026/listings/rpp2026-list-t-quark.pdf) | μ₀ = 4.86·10¹⁰ GeV (1σ band 2.0·10¹⁰ to 1.4·10¹¹), was 3.33·10¹⁰ at 172.71. The slope is −1.54 dex/GeV, 5% steeper. The slope rows are **not** changed: B′'s dy′/dM_t would need re-evaluation too, and a one-sided update would break consistency (rule c). The finite-SU(5) top prediction 172.68 ± 0.30 is 0.2σ from the new average. |
| **Belle II B⁺ → pX_inv** | [arXiv:2610.11335](https://arxiv.org/abs/2610.11335) review | Restates the 2601.07104 exclusion (m_ψ > 2.5 and 2.15–2.3 GeV) already charged in Pass 12908. **No change.** |
| **α_s, DESI** | — | No new release found that supersedes DR2 or the inputs used. |

**Ledger now:**
- A 0.0258–0.0380; B′ 0.0048–0.0479 (unchanged); C-DM 0.0029–0.1053.
- **A : B′ = 1.21.** Still no robust preference.

## 2. Item 2: parallel 10D EYM radion (c12c6b04e §6) versus B′

B′ is one micron-size dark dimension. An S⁶ of micron radius would need M_* = (M_P²/R⁶)^(1/8) ≈ 2·10⁻³ GeV, which is excluded. The parallel S⁶ comparator therefore sits at a different (high) scale. **It neither supports nor charges B′'s meV-radion row (Pass 12941). No ledger change.**

## 3. Item 3: is a family-ordering rule possible in magnetised-torus models?

Yes, and it is known: the **Gaussian Froggatt–Nielsen mechanism** ([Abe–Kobayashi–Sumita–Tatsuta, arXiv:1405.5012](https://ar5iv.arxiv.org/html/1405.5012)). Localised zero modes with **different fluxes** per sector (which also breaks the transpose parity of Pass 12955) give FN-like Gaussian suppressions.

The limits are known too: hierarchies of 10⁻² to 10⁻³ are reachable, but m_u/m_t ~ 10⁻⁵ is very hard on Z_N orbifolds ([Fujimoto et al., arXiv:1605.00140](https://ar5iv.arxiv.org/html/1605.00140)). Mass matrices with localised FI terms are in [arXiv:1807.02063](https://ar5iv.labs.arxiv.org/html/1807.02063).

**So the one route back into the paused magnetic branch (MAGNETIC_FLAVOUR_VERDICT.md) is a published mechanism.** A W33-specific claim would have to add something beyond it. The verdict's evidence rule is unchanged.

## 4. Item 4: coloured-triplet Yukawas

Not computed. The Pass 12957 bound stands.
