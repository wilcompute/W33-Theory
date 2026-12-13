# Pass 12932 — The prescription question rides on n_s; intermediate-scale SUSY matches μ₀; gravity leaves C's vacuum untouched

Claude track. Script `analysis/toe_pass12932_round.py`. Data `data/toe_pass12932_round.json` and `data/toe_pass12932_critical_scan.json`. Test `tests/test_toe_pass12932.py`.

## 1. Critical scale-invariant inflation

**Setup:**
- Einstein-frame plateau with the quartic running along it, λ(h) = λ_c + B ln²(h/h_c). This is how an exactly scale-invariant theory behaves, with μ ∝ h.
- B = 2.7×10⁻⁵ is taken from the two-loop SM running at its minimum (M_t = 172.80).
- ξ is fixed by A_s, and N = 56.
- **Control:** with B = 0 the code gives n_s = 0.9657 and r = 0.0034, against 1 − 2/N = 0.9643 and 0.0038 at leading order.

**Sampling artefact, caught:** a coarse 6×7 grid found no point with n_s in [0.967, 0.98] and r < 0.036. The fine 41×28 scan finds 168 points in the n_s window, but only **7 have r < 0.036** (smallest: n_s = 0.9679, r = 0.0006, at λ_c ≈ 2×10⁻⁴ and h_c ≈ 8 M/√ξ). The rest sit at r ≈ 0.12–0.14, the known large-r branch of critical Higgs inflation, which BICEP/Keck excludes.

**Result:** critical scale-invariant inflation *can* match the CMB+DESI n_s with small r. The viable sliver is 0.6% of the log-uniform (λ_c, h_c) box, about a 1-in-160 tuning.
- Its λ_c ~ 10⁻⁴–10⁻³ is the post-jump quartic of the beyond-the-edge picture (Pass 12931). The measured near-criticality and the critical regime are compatible, but the regime is narrow.

## 2. Joint Bayes factor: prescription I (C's) vs II (exact scale invariance)

**Factors:**
- **n_s:** under II, plateau inflation follows universality (n_s ≤ 1 − 2/N), with weight 99.4%, plus the critical sliver with weight 0.6%. Under I, n_s is taken uniform on [0.95, 0.99].
- **Threshold:** II with a Higgs inflaton, assumed half the time, needs the ~1.8×loop jump (probability ~0.036) → factor 1.93.
- **Dark energy (Pass 12929):** I's prior is half ΛCDM and half CPL, against II's bounded Higgs-dilaton → factor 0.41.

| n_s data | n_s factor | total BF(I : II) |
|---|---|---|
| CMB-SPA (0.9679 ± 0.0033) | 1.34 | **1.1** |
| CMB-SPA + DESI DR2 (0.9726 ± 0.0028) | 32.9 | **26** |

**Reading:**
- The question of how gravity regularises the SM, which decides whether conjecture C can exist, **is decided almost entirely by whether the DESI-driven upward shift in n_s is real.** That shift itself rides on a ~2.8σ BAO–CMB tension.
- With CMB-SPA alone the two prescriptions are even.
- The 26 depends on the log-uniform prior box for the critical regime. Halving or doubling the critical fraction moves it by about the same factor.

## 3. Intermediate-scale SUSY with tan β = 1 derives λ = 0 at the SUSY scale (prior art, now checked against μ₀)

At tree level, λ(M_SS) = (g² + g′²)/8 · cos²2β ≥ 0. So **M_SS ≤ μ₀, with equality exactly at tan β = 1** (a shift symmetry or H_u ↔ H_d†).

Prior art: [Ibáñez–Valenzuela 1301.5167](https://arxiv.org/pdf/1301.5167); [Ibáñez–Marchesano–Regalado–Valenzuela 1206.2655](https://arxiv.org/abs/1206.2655); [Unwin 2609.28740](https://arxiv.org/html/2609.28740). Already cited in the corpus at Passes 12684, 12730–12731 and 11942.

This is the one known mechanism that **derives** the quartic zero rather than assuming it, at the price of SUSY at μ₀.

**Tests against today's inputs** (combined M_t = 172.71 ± 0.23 from §4):
- **F-theory intermediate-scale MSSM** (M_SS ~ 5×10¹⁰ GeV, fixed in 2012 by unification) ↔ M_t = 172.59. **This agrees at 0.5σ.**
- **Unwin's Higgsino dark matter** (m_χ ≥ 7.8×10¹⁰ GeV from LZ, with m_χ ≤ M_SS) needs M_t ≤ 172.47, a 1.1σ tension. This is the same conclusion as Pass 12731, which first found that the Higgsino does not fit below M_SS = μ₀; here it is updated to the 2026 top mass.
- **One-loop unification** with MSSM content above μ₀: α₁ = α₂ at 5.5×10¹³ GeV, with α₃⁻¹ off by −4.4 (SM alone: −5.6). This is consistent with 1206.2655's need for F-theory flux thresholds (their M_c ~ 3×10¹⁴).

**What this means for completion A:**
- With the derivation, the axion and SUSY scales can both sit at μ₀. A's f_a ≈ μ₀ coincidence becomes f_a ~ M_SS.
- That is only an improvement if a mechanism ties PQ breaking to M_SS. **None is supplied here**, so the ledger's 1/8 trials factor stays.

## 4. Top-mass combination

| correlation ρ | combined M_t | split significance | μ₀ (GeV) |
|---|---|---|---|
| 0 | 172.701 ± 0.199 | 0.6σ | 3.4×10¹⁰ |
| 0.3 | 172.710 ± 0.226 | 0.7σ | 3.3×10¹⁰ |
| 0.5 | 172.721 ± 0.242 | 0.8σ | 3.2×10¹⁰ |

The toponium–direct split is not significant. **μ₀ = 3.3×10¹⁰ GeV** is the combined central value, with α_s = 0.1180.

## 5. Gravitational correction to vacuum decay

Using [Salvio et al. 1608.02555](https://ar5iv.labs.arxiv.org/html/1608.02555) Eq. 14, ΔS = 32π²(1+6ξ)²/(45(R·M̄·λ)²), minimised over R. The conformal value ξ = −1/6 is in their convention, which is also C's.

| M_t | ξ = 0 | ξ = −1/6 (conformal) | ξ = 1 |
|---|---|---|---|
| 172.80 | S = 2273, log₁₀ P = −753 | 2233, −732 (= flat space) | 2345, −788 |
| 172.56 | 2631, −909 | 2577, −881 | 2728, −954 |

- **Lifetime boundary:** 178.28 GeV at ξ = 0 and 178.24 at ξ = −1/6.
- **At C's conformal coupling the bounce is exactly the flat-space one**, because gravity's correction vanishes identically. That makes the earlier flat-space metastability results (Passes 12927 and 12931) exact for C.

## Net

- The prescription question is a bet on the DESI-era n_s. Prescription I is favoured 26:1 if n_s ≈ 0.973 holds, and the two are even if not.
- Intermediate-scale SUSY with tan β = 1 is the only known *derivation* of λ(μ₀) = 0. Its 2012 F-theory prediction, M_SS ~ 5×10¹⁰ GeV, agrees with today's μ₀ within 0.5σ in M_t. Its Higgsino dark-matter variant is 1.1σ off.
