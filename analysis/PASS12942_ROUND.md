# Pass 12942 — The corner's inflaton exists but reheats cold, forcing Affleck–Dine (m_ν1 ≈ 0); the axion–top band measures y_Q; the prescription question likely stays open; C-DM's prescription factor updated by data

Claude track. Script `analysis/toe_pass12942_round.py`. Data `data/toe_pass12942_round.json`. Test `tests/test_toe_pass12942.py`. **Ledger:** the C-DM prescription factor goes from 0.5 to 0.25–0.998 (rule a). A : B′ is unchanged at 1.27.

## 1. A pseudo-Goldstone inflaton for the string corner, and its reheating

**The model:** V = Λ⁴[1 − cos x + k(1 − cos 2x)] with x = φ/f, small-field at the hilltop.
- n_s = 0.97 needs η = −(1+4k)M_P²/f², i.e. **a tuning |1+4k| = 0.015 (f/M_P)²**.
- That is 3×10⁻⁷ for f = 10¹⁶ GeV, 3×10⁻⁵ for 10¹⁷, and 10⁻² for f = M_P.
- H ≤ 6×10⁶ GeV gives Λ ≈ 2–5×10¹² GeV and ε ≈ 10⁻¹⁷.
- **So the corner has an inflaton**, at the cost of that tuning.

**Reheating:**
- **The problem:** a shift-protected inflaton decays only with gravitational strength (or through aFF̃/f, which is comparable for f ~ 10¹⁶). That gives **T_rh ≈ 0.06–3000 GeV.**
- **Consequences:**
  - Thermal leptogenesis (T ≳ 2×10⁹ GeV) and bino freeze-in (T_rh ≈ m/23 ~ 10⁹ GeV), the windows of Passes 12935–12939, **are not available.**
  - **Baryogenesis must be Affleck–Dine.** At T_R ~ 10³ GeV it needs m_ν1 ~ 10⁻¹² eV, so the lightest neutrino is effectively massless and **Σm_ν = 0.0588 eV becomes a firm prediction** of the corner.
  - The LSP is never produced. Axion misalignment is standard for T_rh > 1 GeV (f ≲ 10¹⁷), and diluted for lower T_rh.

## 2. The axion–top band is not narrowed; it measures the heavy-quark Yukawa

**Why the breaking is radiative:** sequestered soft masses at a singularity are positive, so PQ breaks only when the heavy-quark Yukawa drives m_φ² negative. That happens through m_φ²(μ₀) ≈ m₀²[1 − 3y²N ln(M_s/μ₀)/(8π²)], with N = 15 colour states for A's content.

**Results:**
- **PQ breaks only for y_Q ≥ 0.38.** Then c_m = |m_φ|/M_SS = 0.29, 0.84 and 1.5 at y_Q = 0.40, 0.50 and 0.70.
- The factor-4 band of Pass 12941 is not reducible from the compactification. Instead, **a measured (M_t, m_a) pair would determine y_Q**, which sets the heavy-quark mass y_Q f_a ~ 10¹⁰ GeV.

## 3. Can exact scale invariance relieve the neutrino-mass tension? No

**Mass-varying neutrinos:** in an exactly scale-invariant theory, all masses scale with the dilaton, which decouples from matter in the Einstein frame. So there are no mass-varying neutrinos.

**Phantom crossing:** that route is excluded by the null energy condition (Pass 12930).

**Negative dark energy:** "negative dark energy" fixes ([2605.21456](https://arxiv.org/pdf/2605.21456)) need Λ < 0 with a quintessence field, outside the bounded Higgs-dilaton model.

**So the joint-likelihood assumption of Pass 12941 holds within exact scale invariance.**

## 4. The same rules for C-DM

- **Background:** C-DM's is ΛCDM-like, so it shares A's and B′'s neutrino tension. That is not differential.
- **Prescription:** C-DM requires prescription I. Its prior factor of 0.5 is replaced by the data posterior P(I | data) = **0.25–0.998** across the n_s data sets (Pass 12934) and the neutrino-tension cases (Pass 12941).
- **Result:** C-DM moves to 0.003–0.105. Its upper end is now the highest row, which reflects how much C-DM gains if the CMB+DESI n_s and the neutrino tension both hold.

## 5. Will the next data decide the prescription?

**Setup:** a future n_s with σ = 0.002 (Simons Observatory / CMB-S4 + final DESI), with the truth drawn from today's posteriors.

| truth | no neutrino tension: P(BF > 100) | 2.5σ neutrino tension persists: P(BF > 100) | P(BF < 0.01) |
|---|---|---|---|
| CMB-SPA + DESI (0.9737) | 0.03 | 0.21 | 0.00 |
| CMB-SPA (0.9693) | 0.00 | 0.02 | 0.00 |
| Planck PR4 (0.9638) | 0.00 | 0.00 | 0.00 |

**Reading:**
- **The prescription question is unlikely to be decided by the next CMB generation.** At best there is about a 20% chance, if the DESI-era n_s shift and the neutrino tension both persist.
- Exact scale invariance can never be decisively disfavoured this way.
- The scale-invariant side cannot win decisively either, because prescription I tolerates any n_s.

## Net

- **The corner is complete but tuned:** a pNGB inflaton with |1+4k| ~ 10⁻⁷–10⁻², cold reheating, Affleck–Dine baryogenesis, axion DM, and m_ν1 ≈ 0.
- **Its sharpest falsifiers:** Σm_ν = 0.0588 eV; no tensors; ΔN_eff ≈ 0; and an (M_t, m_a) pair consistent with y_Q ∈ [0.38, ~0.7].
