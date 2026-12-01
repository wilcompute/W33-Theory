# Pass 12765 (Claude track): family coupling costs 20% in distillation; the code's operators are the νSMEFT scalar N-operators; coding vs equalisation energy; the falsifier doc; the other track's flavour filters

- **Script:** `analysis/explore_pass12765_round.py` → `data/explore_pass12765_round.json`.
- **Tests:** `tests/test_toe_pass12765.py` (4 pass).
- **Doc:** "Quartic-zero falsifier for vector-like top partners", https://claude.ai/artifact/P45aDEpjJDgTxdmt9F59LC (private until shared).

## 1. Multi-output distillation with the three-generation code
Exact weight-3 counts over all C(45,3) × 8 patterns:

| code | X-checks | weight-3 logical patterns | per output | ε_out per output |
|---|---|---|---|---|
| direct sum of three SM codes | 12 | 150 | 50 / 50 / 50 | **6.25 ε³** |
| generation-coupled (Z₃ family-weighted) | 8 | 180 | 80 / 80 / 80 | **7.50 ε³** |

- **Verdict:** family coupling saves a third of the X-checks but raises the per-output leading error by 20%. Its errors are also *correlated*: 240 output hits come from 180 patterns, so some single patterns corrupt two outputs.
- **For distillation:** the direct sum is better. The coupled code is better only where checks are expensive.

## 2. The SM code's gauge-invariant logical errors are the νSMEFT scalar N-operators

| minimal logical error (support) | multiplicity | νSMEFT dimension-6 operator (Liao–Ma) |
|---|---|---|
| L L e^c νᶜ | 1 (+ h.c.) | (L̄N)ε(L̄e) = O_LNLe |
| L Q d^c νᶜ | 3 colours (+ h.c.) | (L̄N)ε(Q̄d) = O_LNQd and (L̄d)ε(Q̄N) = O_LdQN (same fields) |
| Q u^c L̄ ν̄ᶜ | 3 colours (+ h.c.) | (Q̄u)(N̄L) = O_QuNL |

- **Verdict:** every gauge-invariant minimal logical error of the "Standard Model code" has the field content of a dimension-6 νSMEFT *scalar* four-fermion operator with the right-handed neutrino N. That covers all four named operators (O_LdQN shares O_LNQd's fields).
- **What's missing:** nothing baryon-number-violating, and no vector operators.

## 3. Coding vs equalisation energy
- **Codec energy:** the synthesised 4b/4s codec (26 + 102 cells, at an assumed 0.5 fJ per cell toggle and activity 0.25) costs about **4 fJ/bit**.
- **Equaliser energy:** a 1-tap DFE costs **83–250 fJ/bit/tap** (Shahramian & Chan Carusone, JSSC 2015).
- **Comparison:** the codec uses about 20–60× less energy and costs 37% of the rate (1 against 1.585 bits/symbol).
- **Verdict:** coding wins on short, energy-limited links (die-to-die); equalisation wins on long, lossy, bandwidth-limited channels.

## 4. The falsifier as a shareable doc
- **Contents:** the prediction (curve table), robustness and the two-sided portal table, experimental reach, the quantum-gravity corollary, and sources.
- **Audience:** written for collider and asymptotic-safety theorists.
- **Status:** private until shared.

## 5. The other track's ordered qutrit flavour filters
- **What they are:** 144 projector chains (108 non-commuting) tested against mass ratios and CKM, with **0 of 8100 CKM tests passing**.
- **Why no mapping:** they carry no Z₃ charge vector or stabilizer pattern, so they cannot be mapped onto the family-weighted rows. The generation-coupled code stands on the plain Z₃ family charge.

Sources: Liao & Ma 1612.04527; JHEP10(2024)212 νSMEFT four-fermion basis; 2103.04441; 2607.21711; Shahramian & Chan Carusone JSSC 2015; Bai et al. ISSCC 2014; Berkeley EECS-2023-215; other-track data 5777954c2.
