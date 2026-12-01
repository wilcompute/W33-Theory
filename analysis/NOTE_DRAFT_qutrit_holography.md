# Qutrit holographic codes: perfect tensors, exact RT/FLM/JLMS, wedge reconstruction, discrete black-hole entropy and Page curves

*Draft note for quantum-information readers (Claude track, Passes 12749–12756). Code: `analysis/explore_pass1274[9]_holo.py`, `explore_pass1275[0-6]_round.py`, with a reusable GF(3) stabilizer engine in `explore_pass12754_round.py`. Not submitted.*

## 1. Perfect tensors
- **AME(4,3):** |ψ⟩ = ⅓ Σ_{i,j} |i, j, i+j, i+2j⟩ (the [4,2,3]₃ MDS code). Every 2|2 cut has 2 log₂3 bits, and every pairing is a 9×9 unitary.
  - For qubits, AME(4,2) does not exist (Higuchi–Sudbery). A numerical search reached only 1.785 of the required 2 bits.
  - So **the smallest perfect tensor, the 4-leg holographic tile, is ternary.**
- **AME(6,3):** a qutrit graph state over GF(3) (found by random search, 61 tries). All ten 3|3 cuts equal 3 log₂3.
  - With one bulk leg it is a [[5,1,3]]₃ code: all 2-erasures are correctable (logical dependence 6×10⁻¹⁷) and some 3-erasures are not.

## 2. Exact holographic relations (state vector and stabilizer)
- **RT:** contiguous-interval entropies equal (bonds cut) × log 3 in every network tested:
  - AME(4,3) tree, 12 legs: 1, 2, 1, 2, 3, 2;
  - trees with 6 and 26 tiles;
  - {5,4} patches with 11 and 41 tiles.
- **FLM:** for a mixed bulk state σ, S(2-leg region) = 2 log₂3 independently of σ, and S(3-leg region) = 2 log₂3 + S(σ). This holds exactly over 6 random σ.
- **JLMS / the entanglement first law:** δ⟨K_A⟩ = δ⟨K_bulk⟩ to all printed digits for 5 random perturbations. So **1/4G = ln 3 per bond.**
- **Entanglement-wedge reconstruction:** the centre bulk qutrit is recoverable from contiguous boundary intervals:

  | code | fraction of the boundary needed |
  |---|---|
  | 2-layer tree | 10/20 |
  | 3-layer tree | 38/80 |
  | {5,4} one ring | 12/25 |
  | {5,4} two rings | 41/85 |

  The fraction is at or below half, and falls with size.
- **Erasure threshold:** greedy reconstruction gives a tree threshold of p* = 1 − (1+√13)/6 = 0.232. It depends only on perfectness, so it is identical for qubits, while qutrit legs carry 1.585 bits.

## 3. Discrete black holes and Page curves
- **Black holes:** remove the central tile, or the centre plus its edge ring, and fix the remaining bulk in a pure state. Then S(boundary) = S(horizon) = the number of horizon bonds × log 3: 5 and 10 in the {5,4} patch. That is a discrete Bekenstein–Hawking law.
- **Page curves:** emit boundary qutrits one at a time into a radiation register.
  - S(R) rises by about 1 trit per qutrit, turns over at N/2 and returns to 0.
  - The {5,4} patch peaks at 11 trits (N = 25), against 12 for a random GF(3) graph state. The holographic code sits just below the random maximum because of the minimal-cut constraint.

## 4. What did not work (honest limits)
- **Log law: superseded in Pass 12757.** The two-ring patch (126 legs) was still linear. The three-ring {5,4} code (201 tiles, 355 boundary qutrits) shows S = 2.40 ln L + 0.35 (residual 1.4, against 26.3 for linear), giving **c_eff ≈ 7.2 in log-3 units**. This is finite-size and measured over about two decades.
- **Islands (Pass 12757):** with a 5-leg hole, the hole becomes decodable from the radiation after 53–66 of 95 emissions, just after the Page peak at 44–54.
- **Quasinormal-mode trits are not universal:** asymptotic quasinormal frequencies give T_H ln 3 only for Schwarzschild, verified to 0.28%. Reissner–Nordström gives ln 5 as Q → 0, and Kerr gives mΩ_H. LQG state counting is bit-like (γ = 0.2375), so the "black holes are trits" idea is not supported, even though the qutrit area quantum 4 ln 3 l_P² coincides with Hod's.

## 4b. Radix economy and prior art (Pass 12758)
- **Radix economy.** The same three-ring geometry built from AME(6,d) tiles gives c_eff = 6.61 ± 0.31, **6.81 ± 0.33** and 6.44 ± 0.28 in log-d units for d = 2, 3, 5. That is radix-agnostic in bond units, so c ∝ ln d in nats.
  - The holographic information per unit local dimension, c ln d/d, is maximal at d = 3: 2.29, 2.49 and 2.07.
  - Only d ≥ 3 also admits the 4-leg perfect tensor.
- **Prior art.** Qudit holographic codes are established: Kohler & Cubitt 1810.08992, and HaPPY's own three-qutrit perfect tensor. This note's distinctive content is:
  - the radix-economy result;
  - the discrete black-hole entropy and island-timing demonstrations;
  - a reusable prime-d stabilizer engine (`analysis/qudit_stab.py`).

## 5. Related oscillator result
- **Uncoded single-mode GKP memory at 1% logical error:** the largest usable dimension is 2 at 8 dB, 3 at about 10 dB (today's frontier), 4 at 10.0 dB and 6 at 11.8 dB.
- **Depolarizing hashing thresholds** rise with d: 0.189, 0.255, 0.290, 0.311 and 0.338 for d = 2, 3, 4, 5, 7.

## References
- Pastawski, Yoshida, Harlow, Preskill (HaPPY), JHEP 06 (2015) 149.
- Higuchi & Sudbery (2000).
- Faulkner, Lewkowycz, Maldacena 1307.2892.
- Jafferis, Lewkowycz, Maldacena, Suh 1512.06431.
- Page, PRL 71 (1993) 3743.
- Brock et al., Nature 641 (2025) 612.
- Motl–Neitzke hep-th/0301173.
- Berti–Kokkotas hep-th/0303029.
