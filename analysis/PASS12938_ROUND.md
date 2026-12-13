# Pass 12938 — The tan β = 1 symmetry over-produces dark radiation in its string home; the GS axion works where proton decay needs it; the Pass 12937 ledger charge reverted

Claude track. Script `analysis/toe_pass12938_round.py`. Data `data/toe_pass12938_round.json`. Test `tests/test_toe_pass12938.py`.

**Ledger: A : B′ back to 1.10.** See §3.

## 1. Dark radiation from the tan β = 1 Higgs sector

The shift-symmetric Kähler K = |H_u + H_d†|², which gives tan β = 1 and so λ(μ₀) = 0, fixes the Giudice–Masiero coupling at **Z = 1**. The volume modulus then splits its decays between its own axion (dark radiation) and Higgs pairs, giving ΔN_eff ≈ K/(n_H Z²). K is calibrated to [1208.3562](https://arxiv.org/pdf/1208.3562): 1.56–1.74 at n_H = 2.

| shift-symmetric Higgs doublets n_H | 2 | 4 | 6 | 10 | 12 |
|---|---|---|---|---|---|
| ΔN_eff | 1.56–1.74 | 0.78–0.87 | 0.52–0.58 | 0.31–0.35 | 0.26–0.29 |

**Result:**
- **The minimal case is excluded at ~9σ** by Planck (N_eff = 2.99 ± 0.17).
- ΔN_eff ≤ 0.3 needs **10–12 shift-symmetric Higgs doublets**, unless the modulus never dominates, as in fast decay to Higgses ([JHEP 09 (2022) 198](https://cris.unibo.it/retrieve/7e9049e2-737e-4783-b795-e1555aeedc4e/JHEP09%282022%29198.pdf)), or other hidden decay channels dilute the axion branching ([1511.05447](https://www.arxiv.org/abs/1511.05447)).
- **This is the sharpest constraint found so far on the "derived quartic zero".** Its symmetry, embedded minimally in LVS, is ruled out by dark radiation.

## 2. Relics after modulus decay (sequestered: m_V ≈ μ₀, T_d ≈ 1.7×10⁵ GeV)

- **Dilution:** (3/4)·T_d/m_V = 3.8×10⁻⁶.
- **LSP:** a 10¹⁰ GeV LSP needs decay branching ≤ 10⁻¹⁴, or the decay must be kinematically closed (m_LSP > m_V/2). Since m_soft ≈ m_V in sequestered LVS, closure is plausible but not guaranteed.
- **Baryogenesis:** non-thermal leptogenesis from Φ → NN with M₁ < m_V/2 gives Y_B ≤ 4.5×10⁻¹² against the observed 8.7×10⁻¹¹ (Davidson–Ibarra), so it **fails**. Baryogenesis must be Affleck–Dine, which is natural with SUSY at μ₀.
- **The QCD axion** starts oscillating at T ≈ 1 GeV, well below T_d, so A's misalignment band is unaffected. (In the unsequestered case, with T_d = 0.07–2 GeV, it is partly diluted.)

## 3. Ledger: Pass 12937's quality charge reverted (consistency)

Axion quality matters only for strong CP: a low-quality axion is still a viable dark-matter axion; it just stops explaining why θ̄ is small. The ledger never credits A for solving strong CP. The Pass 12733 convention keeps naturalness-type considerations outside the evidence, tracked separately. **So charging A for quality without crediting the strong-CP benefit was an inconsistency of its own.**
- The factor is set back to 1, and A : B′ returns to **1.10** (sweep median 2.2, A ahead in 83%).
- `TOE_LEDGER.md` now states explicitly that **naturalness (A ≥ 7×10⁵ vs B′ ~ 4) and strong CP (A solves it if quality holds; B′ and C-DM do not) are tracked outside the evidence.**
- Tests updated back, with the reason recorded.

## 4. FI = 0 and the GS coupling in the sequestered corner

Sequestering in LVS puts the visible sector on D-branes at a singularity, where the blow-up cycle collapses and the FI term vanishes. With FI = 0 the soft terms set v, and **f_a ≈ μ₀/(g_A q)** (Pass 12937).

Two-loop MSSM couplings from μ₀ to M_s = 2.7×10¹⁵ – 1.3×10¹⁶ GeV give α⁻¹ ≈ (33, 37, 36). The anomalous U(1) of a U(N) stack has α_A⁻¹ = 2N·α_N⁻¹:
- **≈ 220 for a U(3) stack**;
- ≈ 150 for a U(2) stack.

**Both are far above the 27 that quality needs.** In the corner where proton decay is safe, A's axion has quality for free.

## 5. Experiment ranking with dark radiation

A CMB-S4-class ΔN_eff measurement (σ ≈ 0.03) carries 0.21 bits across A, B′ and C-DM at current weights. That assumes half of A's weight sits in a string embedding with an extended Higgs sector, predicting ΔN_eff ≈ 0.14–0.3.

**Planck already excludes the minimal string-embedded A.**

## Net

**What works in the string corner:** the GS axion (FI = 0, α_A⁻¹ ≈ 150–220), axion dark matter unaffected by the modulus, and Affleck–Dine baryogenesis.

**What fails:** the tan β = 1 symmetry that derives λ(μ₀) = 0 over-produces dark radiation, unless the Higgs sector has 10–12 shift-symmetric doublets or the modulus never dominates.

**Ledger:** back at A : B′ = 1.10, with strong CP and quality explicitly outside the evidence.
