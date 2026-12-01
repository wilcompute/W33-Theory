# Pass 12762 (Claude track): a two-sided falsifier, the "Standard Model code" makes qutrit distillation cheaper than qubit 15-to-1, anomaly = triorthogonality verified, synthesised encoders, the 12-qutrit frontier

- **Script:** `analysis/explore_pass12762_round.py` → `data/explore_pass12762_round.json`.
- **New Verilog:** `analysis/hw/nojump_pam3_9b8s.v`.
- **Tests:** `tests/test_toe_pass12762.py` (5 pass).

## 1. The falsifier becomes two-sided
- **Method:** the floor with the W33 benchmark scalars as a function of portal κ (Pass 12761), inverted by monotone interpolation.

| M_VL | κ = 0 | 0.05 | 0.1 | 0.2 | 0.3 |
|---|---|---|---|---|---|
| 1.74 TeV floor | 0.423 | 0.444 | 0.480 | 0.564 | 0.645 |

- **Below the base edge:** criticality is excluded.
- **Above the scalars-only floor:** y′ measures the portal. At 1.74 TeV:

  | y′ (± 0.017) | 0.46 | 0.50 | 0.55 | 0.60 |
  |---|---|---|---|---|
  | implied κ | 0.07 (< 0.10) | 0.12 (< 0.15) | 0.18 (< 0.20) | 0.25 (< 0.27) |

  At 4 TeV the corresponding κ are 0.10, 0.15, 0.20 and 0.26.
- **Verdict:** the FCC-hh y′ measurement doubles as a probe of the W33 intermediate-scale sector.

## 2. Distillation pipelines: qutrits win once the "Standard Model code" is used
- **Inputs:**
  - Prakash–Saha 2403.06228: [[17,1,2]]₃ with δ′ = δ²/3, threshold 0.353.
  - Prakash–Ramya 2610.21879: removing νᶜ from one SM generation gives the triorthogonal **[[15,1,3]]₃**, the unique shortest distance-3 triorthogonal qutrit code, with 6.25ε³ against 35ε³ for qubit 15-to-1. Its δ-form 2.78δ³ and threshold 0.345 come from the supplement summary, so they are flagged.
- **Success probabilities:** taken as exp(−cδ).
- **Search:** all stage sequences up to 5 rounds.

| δ₀ → target | qutrit (sequence, raw states per encoded bit) | qubit 15-to-1 (raw per bit) |
|---|---|---|
| 0.3 → 10⁻¹⁰ | 17+SM+SM, 9.8×10⁴ | impossible (above threshold) |
| 0.2 → 10⁻¹⁰ | SM³, 2.0×10⁴ | 3.9×10⁵ |
| 0.1 → 10⁻¹⁵ | SM³, 6.0×10³ | 1.1×10⁵ |
| 0.03 → 10⁻¹⁰ | SM², 192 | 4.2×10³ |
| 0.01 → 10⁻¹⁰ | SM², 157 | 243 |
| 0.001 → 10⁻¹⁰ | SM², 143 | 227 |

- **Verdict:** qutrit T-state distillation built on the Standard-Model code is 1.6–20× cheaper per encoded bit than qubit 15-to-1, and still works where 15-to-1 cannot.
- **The physics–coding link:** the code that one SM generation *is* (anomaly cancellation = triorthogonality) is the best qutrit distiller.

## 3. Anomaly = triorthogonality, checked
- **Weights:** the 16 SO(10) spinor weights (sign vectors in {±1}⁵ with an even number of minus signs).
- **Anomaly freedom:** every cubic sum Σ₁₆ q_a q_b q_c vanishes (max 0), which is the cubic anomaly freedom.
- **The logical defect:** removing νᶜ = (1,1,1,1,1) leaves **every cubic sum equal to −1**. This is the uniform defect that becomes the logical qudit of [[15,1,3]]_p.
- **The charge code mod 3:** rank 5, with weight distribution {7: 20, 8: 20, 9: 50, 10: 52, 11: 70, 12: 20, 15: 10}.

## 4. Synthesised no-jump encoders (Yosys 0.68 via yowasp)
- **Tool:** `synth -flatten -noabc` (ABC is unavailable in the WASM build), counting Yosys's internal gates.
- **Cell counts:**

  | module | cells |
  |---|---|
  | 4b/4s encoder | 26 (24 MUX + 2 NOT) |
  | 4b/4s decoder (with error flag) | 102 |
  | 9b/8s encoder (512-entry LUT, 1.125 b/sym, E/bit 0.124) | 728 |
- **Verdict:** these are tiny, single-cycle combinational blocks.

## 5. The 12-qutrit perfectness–transversality frontier
- **Random GF(3) graph states** (150 sampled): at most 65% maximal 6|6 cuts, and *every one* has only the trivial 2/24 transversal symmetry.
- **The self-dual Golay state:** 86% perfect (minimum cut 4) **and** 24/24 transversal.
- **Verdict:** Golay dominates random states on both axes and sits at the transversal corner. The AME tiles occupy the perfect corner (with 2/24).

Sources: Prakash–Saha 2403.06228 (Quantum 2025); Prakash–Ramya 2610.21879; Prakash 2003.02717; Bravyi–Haah triorthogonal codes; other-track benchmark a1f3f0678; Yosys/yowasp.
