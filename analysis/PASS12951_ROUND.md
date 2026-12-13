# Pass 12951 — Finite theories and tan β = 1 are fundamentally at odds; the top hit is unique to the tan β = 1 corner; asymmetric kinetic metrics rescue the parallel rank-3 texture; the GUT-threshold error is ±0.25 GeV

Claude track. Script `analysis/toe_pass12951_round.py`. Data `data/toe_pass12951_round.json`. Test `tests/test_toe_pass12951.py`. Cross-track addendum 4 in `analysis/CROSS_TRACK_12945_FLAVOUR_TEXTURE.md`.

## 1. Non-minimal finite theories: all need tan β ≈ 50

| model | third-generation relation | consequence at tan β = 1 |
|---|---|---|
| finite SU(5) ([hep-ph/9210218](https://ar5iv.arxiv.org/html/hep-ph/9210218)) | g_t² = (8/5)g², g_b² = g_τ² = (6/5)g² | top works; b–τ = 1 fails (Pass 12950) |
| finite SU(3)³ ([hep-ph/0407236](https://ar5iv.arxiv.org/html/hep-ph/0407236) Eqs. 5.10–5.22; [0910.0501](https://ar5iv.arxiv.org/html/0910.0501) Eq. 7) | f_t ≈ f_b, f² = (16/9)g² (c = 4/3); τ free or set by r | c = 4/3 needs M_t ≈ 173.5 (3σ); t = b needs tan β ≈ 50 |

**Every published finite model fixes a third-generation relation (b = τ or t = b) that needs tan β ≈ 50.** The quartic-zero derivation needs tan β = 1. **This incompatibility between the two halves of the closure is the root of its failure**, not a detail of minimal SU(5).

## 2. The tan β map

**Method:** M_SS from λ_SM(M_SS) = (g₂² + g_Y²)cos²2β/8 at tree level, then the MSSM up to M₂₃, at M_t = 172.71.

| tan β | M_SS (GeV) | c = y_t/g at M₂₃ | y_b/y_τ | y_t/y_b |
|---|---|---|---|---|
| 1.0 | 3.3×10¹⁰ | **1.266** | 0.71 | 83 |
| 1.2 | 1.2×10¹⁰ | 1.117 | 0.71 | 68 |
| 1.5 | 5.7×10⁸ | 1.002 | 0.73 | 54 |
| 2 | 1.2×10⁷ | 0.899 | 0.75 | 42 |
| 5 | 4.5×10⁴ | 0.749 | 0.77 | 17 |
| 50 | 1.4×10⁴ | 0.762 | 0.77 | 1.3 |

**Reading:**
- **The finite-SU(5) value c = 1.265 is reached only at tan β ≈ 1,** the same corner where λ(M_SS) = 0 is derived. Away from it, c falls quickly.
- At large tan β, the conventional FUT regime, c ≈ 0.75. That reproduces the old FUT top-mass excess (178–185 GeV) seen in the literature.
- b–τ stays at 0.71–0.77 throughout. **At large tan β this one-loop treatment omits the known −20 to −30% SUSY threshold on m_b**, so b–τ is not tested there.

## 3. Kinetic-metric rescue of the parallel rank-3 texture

The parallel note (7e9b12c28 §6) observes that left and right kinetic metrics may differ after Wilson breaking. So Y = D_L·S·D_R, with their exact sign pattern S = [[0,−1,1],[−1,0,−1],[1,−1,0]], D = diag(ε^l), D_R = diag(ε^r), ε = 0.2.

**Results:**
- **3,216 of 46,656 (l, r) choices (6.9%) give the up-type hierarchy within 0.5 dex.**
- **With D_L = D_R: 0**, which reproduces their trace-zero theorem.
- Example: l = (0,0,2), r = (0,3,5).

**Reading:** left–right asymmetric kinetic metrics evade the no-go. That is a concrete construction target for the parallel track. Down quarks and CKM are not yet tested.

## 4. GUT-threshold error of the top hit

- Δα⁻¹ = ±1, typical SU(5) heavy thresholds at α⁻¹ ≈ 37, gives δM_t = ±0.20 GeV.
- ±1% on y_t at M_X gives ±0.15.
- **Combined: ±0.25 GeV.**

The top prediction becomes **172.68 ± 0.30 GeV** overall (0.16 from SUSY thresholds, 0.25 from GUT thresholds).

## 5. Open questions (updated in `QUARTIC_ZERO_PROGRAMME_SUMMARY.md`)

- **Deriving λ(μ₀) = 0 is solved** by SUSY at μ₀ with tan β = 1. But tan β = 1 is **incompatible with the third-generation relations of every known finite theory**, and with b–τ unification generally (y_b/y_τ = 0.77 is fixed below M_SS).
- **The open question is now:** is there a UV principle that gives tan β = 1 and a top relation c ≈ 1.27, without fixing b = τ or t = b?
