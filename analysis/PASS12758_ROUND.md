# Pass 12758 (Claude track): a wide round across holography, coding theory, DNA storage and qutrit geometry, plus the five planned steps

- **Code:**
  - a new reusable engine, `analysis/qudit_stab.py`: a prime-d stabilizer engine with graph-state tiles, Bell contraction, measure-and-drop, entropies, and an AME search;
  - `analysis/explore_pass12758_round.py` → `data/explore_pass12758_round.json`.
- **Tests:** `tests/test_toe_pass12758.py` (5 pass).

## 1. Holographic radix economy (the planned c_eff error bar, extended to d = 2, 3, 5)
- **Perfect tensors found:** AME(6,d) graph states for d = 2 (951 tries), 3 (103) and 5 (15). AME(4,d) exists for d = 3 and 5, and **was not found for d = 2** in 20,000 tries, consistent with the known no-go.
- **Same three-ring {5,4} geometry, 355 boundary qudits, 12 interval starts, bootstrap errors:**

| d | c_eff (log-d units) | c_eff (nats) | c ln d / d |
|---|---|---|---|
| 2 | 6.61 ± 0.31 | 4.58 | 2.29 |
| 3 | 6.81 ± 0.33 | 7.48 | **2.49** |
| 5 | 6.44 ± 0.28 | 10.36 | 2.07 |

- **Radix-agnostic in bond units:** the c values agree within errors because entropy counts cut bonds. In nats, c ∝ ln d.
- **The radix-economy argument holds in holography.** If each leg costs its local dimension d, the holographic information per unit cost, c·ln d/d, peaks at d = e. **d = 3 is the optimal integer** (ln d/d: 0.347, **0.366**, 0.347, 0.322 for d = 2, 3, 4, 5).
- **d ≥ 3 also brings the 4-leg perfect tensor,** which d = 2 lacks.
- **The error bar:** for d = 3, c_eff = 6.81 ± 0.33, consistent with Pass 12757's 7.2 from 6 starts.

## 2. Islands with bigger holes (three-ring qutrit code)

| hole | horizon (S) | decodable after | Page peak |
|---|---|---|---|
| centre tile | 5 | 208/355 (0.59) | 168/355 (0.47) |
| centre + first ring | 25 | 256–280/355 (0.72–0.79) | 184–192/355 (0.52–0.54) |

- **Result:** decoding always comes after the Page time, and later for bigger holes, because more interior must be recovered.

## 3. Coding theory: the perfect ternary Golay code → [[11,1,5]]₃
- **The classical code:** g(x) = x⁵ + x⁴ − x³ + x² − 1 generates [11,6,5]₃ with weight enumerator 1 + 132y⁵ + 132y⁶ + 330y⁸ + 110y⁹ + 24y¹¹. The Hamming sphere has 1 + 22 + 220 = 243 = 3⁵ points, so the code is **perfect**.
- **The quantum code:** C⊥ = [11,5,6] ⊂ C, so the CSS construction gives **[[11,1,5]]₃**.
- **Monte Carlo** under qutrit depolarizing noise, 3000 shots per point, lookup decoding up to weight 3 (Golay) or 2 (5-qutrit):

| p | 0.01 | 0.02 | 0.04 | 0.07 | 0.10 | 0.15 |
|---|---|---|---|---|---|---|
| [[11,1,5]]₃ | 0 | 0.0007 | 0.0030 | 0.0133 | 0.047 | 0.140 |
| [[5,1,3]]₃ | 0.0030 | 0.0027 | 0.0140 | 0.039 | 0.074 | 0.155 |

- **Pseudo-thresholds:** about 0.142 for [[5,1,3]]₃; above 0.15 for the Golay code (not crossed in range).
- **Verdict:** the perfect ternary code makes a genuinely good small qutrit memory, the quantum descendant of one of the two non-trivial perfect codes.

## 4. DNA storage: where the trit comes from
- **The constraint:** cap homopolymer runs at r in the quaternary DNA channel. The capacity comes from the transfer matrix:

| max run r | capacity |
|---|---|
| 1 | **log₂3 = 1.5850** |
| 2 | 1.9227 |
| 3 | 1.9824 |
| 4 | 1.9957 |
| 6 | 1.9997 |

- **Verdict:** forbidding repeats leaves exactly one trit per base. Goldman et al.'s 2013 rotating code, which turns each trit into "one of the three bases differing from the last", is capacity-achieving for that constraint. Ternary appears naturally in molecular storage.

## 5. Qutrit SIC and MUBs
- **SIC:** the Weyl–Heisenberg orbit of (0, 1, −1)/√2 gives 9 vectors with |⟨i|j⟩|² = 1/4 exactly. This is the Hesse configuration, the 9 flexes of a plane cubic.
- **MUBs:** {I, F, DF, D²F} with D = diag(1, 1, ω) is a complete set of 4 MUBs.
- **Correction:** a first attempt used the wrong phase matrix and failed the check. It was fixed and re-verified.

## Planned items
- **Real HL-LHC exclusion number:** CMS-PAS-FTR-22-002 quotes 1.44 TeV discovery, but its exclusion number sits only in the figures, which I could not retrieve. The 1.8–2.0 TeV assumption stays flagged.
- **Prior-art check:**
  - Qudit holographic codes exist already (Kohler–Cubitt 1810.08992; HaPPY's own three-qutrit tensor).
  - What remains distinctive here: the radix-economy result (c ∝ ln d, optimum at d = 3), the discrete black-hole and island timing demonstrations, and the reusable prime-d engine.
  - The note is updated accordingly.
- **Other track:** no new commits since the coordination request. Its "portal" file (8db5928cc) concerns gauge thresholds to the Higgs mass, not the tree-level portal couplings needed, so the request stands.

Sources: Kohler & Cubitt 1810.08992; HaPPY 1502.06618/1503.06237; 2304.02732; 2102.02619; Goldman et al. Nature 494 (2013) 77; EBI DNA-storage page; 1507.01611; CMS-PAS-FTR-22-002; 2405.17605.
