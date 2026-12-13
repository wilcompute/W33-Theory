# Pass 12948 — Response to the parallel commit eadb98b91: their rank-3 texture fails as a neutrino matrix too; their finite Spin(8) relation fails as a top boundary; but the canonical finite-SU(5) top relation, closed with tan β = 1 SUSY at the quartic zero, predicts M_t = 172.7 ± 0.5 GeV

Claude track. Script `analysis/toe_pass12948_round.py`. Data `data/toe_pass12948_round.json`. Test `tests/test_toe_pass12948.py`. Cross-track addendum 3 in `analysis/CROSS_TRACK_12945_FLAVOUR_TEXTURE.md`.

## A. The parallel rank-3 cup texture as a neutrino matrix

Their §8 texture is symmetric with zero diagonal. As a Majorana neutrino matrix with charged leptons diagonal, it is **the Zee–Wolfenstein form.**

**The fit:** a complex fit with all three moduli and two phases free (their Higgs weights), against Δm²₂₁/Δm²₃₁, sin²θ₁₂, sin²θ₁₃ and sin²θ₂₃.

**Result: χ²_min ≈ 1.8×10⁵ (normal ordering) and 713 (inverted).**
- This reproduces the known exclusion: near-maximal solar mixing is forced ([He, hep-ph/0307172](https://ar5iv.labs.arxiv.org/html/hep-ph/0307172)).
- Combined with their own trace-zero theorem for quarks, **the branch fails in every sector** without extra structure, such as charged-lepton mixing.

## B. Finite gauge–Yukawa unification closed with SUSY at the quartic zero

**Setup:**
- Their §7 finite N = 1 Spin(8) theory fixes y² = (7/8)g².
- Read conditionally as a **finite-unified-theory (FUT) boundary**, y_t(M_X) = c·g(M_X).
- Closed with **tan β = 1 SUSY at M_SS = μ₀(M_t)**, which derives λ(M_SS) = 0 (Passes 12932–12933). The system is closed: c fixes M_t, which fixes μ₀ = M_SS, which sets where the MSSM running starts.

**Running:** SM two-loop (Pass 12685 machinery, NNLO-calibrated in Pass 12940) up to M_SS. There y_MSSM = y_SM/sin β, with sin β = 1/√2. Then MSSM running up to M_X.

**Results:**
- **Their c = √(7/8) = 0.935:** at the measured M_t the required c is 1.22–1.28, and dc/dM_t ≈ 0.085 per GeV. So √(7/8) needs M_t ≈ 168.7 GeV, below the stability boundary, where λ never vanishes. **It fails.**
- **The canonical finite-SU(5) relation g_t² = (8/5)g²,** c = 1.265 ([Kapetanakis–Mondragón–Zoupanos, hep-ph/9210218](https://ar5iv.arxiv.org/html/hep-ph/9210218), Eqs. 7 and 11; verified from the source):

| running | α_s | y_t threshold at M_SS | predicted M_t (GeV) |
|---|---|---|---|
| one-loop MSSM, M_X = 1–2×10¹⁶, g = g₂ or g₃ | 0.1180 | 1 | 172.63–172.73 |
| two-loop MSSM, M_X = 2×10¹⁶ | 0.1180 | 0.98 / 1 / 1.02 | 173.19 / **172.68** / 172.26 |
| two-loop MSSM, M_X = 2×10¹⁶ | 0.1183 | 0.98 / 1 / 1.02 | 173.32 / **172.81** / 172.38 |

The g₂ and g₃ choices agree to 0.01 GeV at two loops, and M_SS = μ₀ = 3–4×10¹⁰ GeV.

**Prediction: M_t = 172.7 ± 0.5 GeV (theory, dominated by the ±2% threshold at M_SS), against the measured 172.71 ± 0.23.**

**Look-elsewhere:**
- The c window reproducing M_t within 1σ is 1.246–1.289.
- A log-uniform random c on [0.5, 2] lands there with P = 0.024, or **about 0.05 counting both relations tried** (√(7/8), then 8/5).
- 8/5 is the canonical FUT relation and was chosen before the computation. Even so, **this is a ~2σ coincidence, not evidence by itself.**

**Caveats (honest):**
1. **The bottom and τ.** The same FUT fixes g_b² = g_τ² = (6/5)g², which gives m_b ~ m_t at tan β = 1. The light H_d must be a mixture with only ~2% overlap on the coupled doublet. Original FUT used tan β ≈ 54 at TeV SUSY and predicted 178.8–185 GeV, now excluded.
2. **Gauge unification is not imposed.** With MSSM only above 3×10¹⁰ GeV the couplings do not meet exactly (Pass 12932), so "g" is bracketed by g₂ and g₃. The bracket is tight here, but FUT finiteness needs a full SU(5) above M_X, with GUT thresholds.
3. **The Spin(8) → SM mapping is ours, not theirs.**

**Prior art:**
- FUT itself: [hep-ph/9210218](https://ar5iv.arxiv.org/html/hep-ph/9210218) and [hep-ph/0404208](https://arxiv.org/pdf/hep-ph/0404208).
- tan β = 1 with λ(M_SS) = 0: Ibáñez–Valenzuela, Hebecker et al.
- IR fixed-point relations: Pendleton–Ross and Hill (review [1101.2476](https://arxiv.org/pdf/1101.2476)).
- **No source found combining the FUT top relation with tan β = 1 SUSY at the quartic zero.** One web search and a corpus grep (Pass 12906 mentions IR fixed points only).

**Why it matters for the TOE question:** it is the first **closed** chain in this programme in which a UV boundary condition (finiteness) and a derived IR boundary condition (λ(M_SS) = 0 at tan β = 1) jointly **predict** an observed parameter instead of fitting it. It is conditional and coincidence-level, but it is falsifiable by FCC-ee's M_t and by an improved threshold calculation.

## C. Light cones of their E₈ crystal

- c_L/c_T = √((λ + 2μ)/μ) = **1.76** (with their Lamé λ = 15/7 and μ = 27/14);
- scalar/spinor walk speeds give a ratio of **2.83**.

**At least three distinct propagation cones**, so emergent Lorentz invariance would need tuning. Consistent with their own "do not equate lattice elasticity with GR".

## D. Lepton likelihood ratios (from Pass 12946)

Parallel L = (0,0,1) against hierarchical: **8.2**. Against anarchy: **2.9**.
