# Pass 12751 (Claude track): qutrit [[5,1,3]] and HaPPY patch, the multiple-point principle does not fix M_VL, Kerr → mΩ_H, tensor-network area quantum, FCC discriminator note

Script: `analysis/explore_pass12751_round.py` → `data/explore_pass12751_round.json`; tests: `tests/test_toe_pass12751.py` (4 pass). Note: `analysis/NOTE_DRAFT_AS_vs_criticality.md`. New tool: the `qnm` package (Stein), Leaver/spheroidal Kerr QNMs.

## 1. Smallest qutrit HaPPY code
- **The tile is a [[5,1,3]]₃ code.** The AME(6,3) tile with one bulk leg gives an encoding isometry with error 2×10⁻¹⁶.
  - Every 2-leg erasure is perfectly correctable: the logical dependence of the erased legs' state is 6×10⁻¹⁷.
  - Every 3-leg erasure leaks (minimum dependence 0.064), so the distance is exactly 3.
- **Two-layer patch** (centre plus 5 neighbour tiles, 20 boundary qutrits): greedy recovery needs 9 boundary legs. The centre is recovered with probability 0.999, 0.955, 0.769 and 0.451 at 10%, 20%, 30% and 40% erasure.
- **Verdict:** the combinatorics are identical for qubits. Qutrits carry 58% more bulk information per leg, but they don't reconstruct better.

## 2. Multiple-point principle
- **At μ0:** λ and β_λ both vanish (tangency) along the whole floor curve, so the principle leaves M_VL free.
- **At M_Pl:** along y′_AS(M), β_λ(M_Pl) = +9.1, +8.3, +7.5 and +7.0 ×10⁻⁴ at 1.74, 10, 100 and 1000 TeV. It never vanishes.
- **Verdict:** the multiple-point principle predicts no partner mass in this completion.

## 3. Kerr high overtones (s = −2, l = m = 2, n ≤ 19)

| a | Re ω at n = 0 | Re ω at n = 19 | mΩ_H | T_H ln 3 |
|---|---|---|---|---|
| 0.3 | 0.420 | 0.176 | 0.154 | 0.043 |
| 0.5 | 0.464 | 0.271 | 0.268 | 0.041 |
| 0.7 | 0.533 | 0.407 | 0.408 | 0.036 |

- **Result:** the overtones converge to mΩ_H, as the Berti–Kokkotas asymptotics say, and never to ln 3.
- **Combined with Passes 12749–12750,** the ln 3 "trit" survives only for exactly Schwarzschild black holes.

## 4. Tensor-network horizon
- **Area per bond:** if bonds of dimension d carry A/4G, each bond occupies 4 ln d l_P². That is 2.77 for d = 2 and **4.39 for d = 3**, which equals Hod's quasinormal area quantum.
- **Observability:** none. Holographic dark energy depends only on the total entropy, and the quasinormal ln 3 is not universal.

## 5. Note for collider and asymptotic-safety theorists
- **Written:** `analysis/NOTE_DRAFT_AS_vs_criticality.md` covers the set-up, the y′_floor vs y′_AS tables, the Monte Carlo discrimination table and the falsifier curve. It also covers experimental access, with the open question of whether ±0.017 on y′ is achievable at FCC-hh, and the caveats: no f_λ/f_y gravitational anomalous dimensions, a one-loop vector-like sector and a singlet T.
- **Status:** not sent.

Sources: `qnm` package (Stein 2019, JOSS); Berti–Kokkotas hep-th/0303029; Pastawski–Yoshida–Harlow–Preskill (HaPPY); Froggatt–Nielsen (multiple-point principle); Shaposhnikov–Wetterich 0912.0208; Hod PRL 81 (1998) 4293; Dreyer PRL 90 (2003) 081301.
