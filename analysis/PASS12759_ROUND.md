# Pass 12759 (Claude track): Golay duel (qutrit beats qubit above p ≈ 0.07), tetracode ↔ Hesse symmetry, "no-jump" PAM3 bus coding, the hardware radix reality check, paper draft with figures

- **Scripts:** `analysis/explore_pass12759_round.py` and `analysis/explore_pass12759_cssfair.py` → `data/explore_pass12759_*.json`.
- **Figures:** `analysis/figures/pass12759_{radix_economy,page_golay,golay_fair}.png`.
- **Tests:** `tests/test_toe_pass12759.py` (5 pass).
- **Draft:** `analysis/PAPER_DRAFT_holographic_radix_economy.md`.

## 1. The two perfect Golay codes as quantum memories
- **Set-up:** CSS codes from the perfect ternary [11,6,5]₃ and binary [23,12,7]₂ Golay codes, giving **[[11,1,5]]₃** and **[[23,1,7]]₂**, under depolarizing noise.
- **Fair decoding:** X and Z are decoded separately with complete syndrome tables (243 entries for the ternary code, 2048 for the binary). The first, joint lookup handicapped the distance-7 code and was replaced.

| p | 0.02 | 0.05 | 0.08 | 0.11 | 0.14 | 0.17 | 0.20 | 0.25 | 0.30 |
|---|---|---|---|---|---|---|---|---|---|
| qutrit [[11,1,5]] | 0.0005 | 0.011 | 0.038 | 0.087 | 0.144 | 0.229 | 0.303 | 0.452 | 0.572 |
| qubit [[23,1,7]] | 0 | 0.009 | 0.055 | 0.120 | 0.215 | 0.330 | 0.408 | 0.552 | 0.654 |

- **Pseudo-thresholds:** **0.136** for the qutrit code against **0.102** for the qubit code.
- **Resources:** the ternary code uses 33 physical levels against 46 and stores 1.585 bits against 1.
- **Crossover:** below p ≈ 0.06 the binary code's larger distance wins (P_L ∝ p⁴ against p³).

## 2. Symmetry: the tile and the SIC share SL(2,3)
- **Tetracode** [4,2,3]₃ (9 codewords), the code of the AME(4,3) tile: its monomial automorphism group has order exactly **48 = |GL(2,3)|**.
- **Shared core:** its index-2 subgroup SL(2,3) is the symplectic part of the Hesse group, 216 = 9 × 24. That is the single-qutrit Clifford group modulo phases, and the symmetry of the qutrit SIC (Pass 12758).

## 3. Computer engineering: "no-jump" PAM3
Transition energy is (ΔV)² at a fixed swing of 1.

| scheme | bits/symbol | E/symbol | E/bit |
|---|---|---|---|
| NRZ {0, 1} | 1.000 | 0.500 | 0.500 |
| PAM3 iid {0, ½, 1} | 1.585 | 0.333 | 0.210 |
| **PAM3, no full-swing transitions** | **1.272** (= log₂(1+√2)) | 0.146 | **0.115** |
| PAM3 with BitNet-like weights (P0 = 0.4) | 1.571 | 0.300 | 0.191 |

- **Result:** forbidding −1 ↔ +1 jumps keeps 80% of the PAM3 capacity and cuts transition energy per bit 4.3× relative to NRZ, and 1.8× relative to unconstrained PAM3.
- **The DNA contrast:** DNA storage forbids *staying* (no homopolymers, which leaves log₂3). An energy-aware bus should forbid *jumping*.

## 4. Hardware radix reality check
- **Inputs:** two-qudit gate error of about 0.3% for qubits (state of the art), 2.7% for qutrits (CZ†, Goss et al. 2022), and an assumed ~6% for ququarts.
- **Error per encoded bit:** 0.003, 0.017 and 0.030.
- **Scaling:** the implied ε ∝ d^5.4, far steeper than the linear-in-d cost behind radix economy.
- **Verdict:** the qutrit wins per bit only below about **0.48%** two-qutrit error. The holographic optimum at d = 3 concerns ideal resources, and current hardware favours qubits by about 6×.

## 5. Paper draft
- **Draft:** `PAPER_DRAFT_holographic_radix_economy.md`.
- **Framing:** the possibly new result is the holographic radix economy (c ∝ ln d, information per unit dimension maximal at d = 3).
- **Contents:**
  - methods;
  - results tables;
  - three figures;
  - exact holographic checks;
  - black holes, Page curves and islands;
  - the Golay duel;
  - the symmetry link;
  - honest limits (finite size, hardware cost model, prior art).
- **Status:** not submitted.

Sources: Goss et al., Nat. Commun. 2022 (PMC9722686; arXiv 2206.07216); two-qutrit gate with tunable coupling (2206.11199); Berkeley news; Kohler & Cubitt 1810.08992; HaPPY.
