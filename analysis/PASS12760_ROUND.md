# Pass 12760 (Claude track): a buildable no-jump PAM3 code (½ the GDDR7 switching energy per bit), the qutrit Golay advantage grows with noisy syndromes, hardware crossover, c validated against the analytic HaPPY value, transversal Cliffords

- **Script:** `analysis/explore_pass12760_round.py` → `data/explore_pass12760_round.json`.
- **Tests:** `tests/test_toe_pass12760.py` (4 pass).

## 1. A buildable "no-jump" PAM3 code
- **Construction:** blocks of n symbols in {0, ½, 1} with no 0 ↔ 1 transitions, each ending at the middle level so blocks concatenate freely. The valid-block counts N_n follow the Pell-like sequence 3, 7, 17, 41, 99, 239, 577, 1393, 3363, 8119, 19601.

| n | bits | rate (b/sym) | % of capacity log₂(1+√2) | energy/bit (lowest-energy codebook) |
|---|---|---|---|---|
| 4 | 4 | 1.000 | 78.6 | 0.141 |
| 8 | 9 | 1.125 | 88.5 | 0.124 |
| 11 | 12 | 1.091 | 85.8 | 0.109 |
| 12 | 14 | 1.167 | 91.8 | 0.117 |
| GDDR7-like 3b/2sym (iid) | — | 1.5 | — | 0.232 |

- **Verdict:** a simple 4-bit-to-4-symbol code (17 valid blocks) cuts transition energy per bit 1.65× relative to GDDR7-style PAM3. The 14-bit/12-symbol code halves it (0.117 vs 0.232) at 78% of the rate.
- **Use:** this suits energy-limited links (on-package, mobile), where the swing energy dominates.

## 2. Golay duel with noisy syndromes
- **Noise model:** data error p, each syndrome digit wrong with probability p in 3 rounds, digit-wise majority, then CSS lookup decoding.

| p | 0.005 | 0.01 | 0.02 | 0.04 | 0.06 | 0.08 | 0.11 |
|---|---|---|---|---|---|---|---|
| qutrit [[11,1,5]]₃ | 0 | 0.001 | 0.010 | 0.039 | 0.084 | 0.171 | 0.283 |
| qubit [[23,1,7]]₂ | 0.003 | 0.006 | 0.027 | 0.114 | 0.227 | 0.378 | 0.608 |

- **Pseudo-thresholds:** **0.041 for the qutrit code against 0.014 for the qubit code**. The ×1.3 advantage of the perfect-syndrome case grows to ×2.9.
- **Why:** the qutrit code needs 10 syndrome digits per X/Z half against 22, so measurement faults matter much less. With imperfect measurements the qutrit Golay code also wins at low p.

## 3. When could qutrit hardware cross over?

| platform | qubit 2Q error per bit | qutrit 2Q error per bit | ratio | qutrit break-even |
|---|---|---|---|---|
| superconducting | 0.0030 | 0.0170 | ×5.7 | 0.48% |
| trapped ion | 0.0010 | 0.0233 | ×23 | 0.16% |

- **Sources:** Goss et al. 2022 (SC qutrit CZ† 97.3%); Yb⁺ qutrit Bell pairs about 96.3% and Yb⁺ qudit gates 92.7% including SPAM (2402.03121). The Innsbruck native qudit gate (Hrmo et al. 2023) is published, but its fidelity was not retrieved.
- **Verdict:** no platform is near the radix-economy regime yet.

## 4. The central charge validated
- **Analytic value:** Jahn–Zimborás–Eisert (1911.03485) give the HaPPY/HyPeC central charge under vertex inflation as c = 9 ln χ / ln(2+√3) = **6.834 per ln χ**. The general bound is 10/ln(2+√3) = 7.59.
- **Our values** (log-d units = per ln χ): d = 2, 3, 5 give 6.61 ± 0.31, 6.81 ± 0.33 and 6.44 ± 0.28. **Combined: 6.60 ± 0.18 (pull −1.3)**, below the bound.
- **Verdict:** the finite-size engine reproduces the analytic holographic central charge, and the radix-agnostic result (c the same per ln χ for every d) agrees with the analytic ln χ scaling.
- **Caveat:** the vertex-inflation equation (179) was taken from a summary of the paper and not read verbatim.

## 5. Transversal Cliffords
- **Search:** over the 24 single-qutrit symplectic Cliffords M ∈ SL(2,3), applied identically to every qutrit, find those that preserve the stabilizer group.
  - **[[5,1,3]]₃** (the AME(6,3) tile code): 2/24, only ±I.
  - **[[11,1,5]]₃** (ternary Golay, self-dual CSS): **24/24**. The full SL(2,3) is transversal, so this is the qutrit analogue of the Steane/Golay codes with a transversal Clifford group.
- **Limit:** holographic stabilizer codes are known to have severely restricted fault-tolerant logical gates (2103.13404), and the tile code's 2/24 is consistent with that.

Sources: Jahn–Zimborás–Eisert 1911.03485; Jahn et al. 1905.03268; 2102.02619; 2103.13404; Goss et al. 2022; Ringbauer et al. 2109.06903; Hrmo et al. 2206.04104 (Nat. Commun. 2023); Yb⁺ qudit processor 2402.03121; Yb⁺ qudit gates 2210.09121.
