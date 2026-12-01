# Pass 12761 (Claude track): the W33 answer is folded in (and a sign error fixed); the falsifier deliverable; Golay distillation economics; a Verilog no-jump encoder; edge-inflation c; Golay-tile networks

- **Script:** `analysis/explore_pass12761_round.py` → `data/explore_pass12761_round.json`.
- **Outputs:**
  - `analysis/hw/nojump_pam3_4b4s.v`;
  - `analysis/figures/pass12761_falsifier_curve.png`;
  - `analysis/DELIVERABLE_falsifier_curve.md`.
- **Tests:** `tests/test_toe_pass12761.py` (5 pass).

## 5 (first). The W33 track answered, and the floor is updated
- **The answer** (a1f3f0678, `analysis/2026-11-30_collective_Higgs_and_portal_audit.md`):
  - Use the elementary E6 benchmark 88e2d23: 48 real (3,2,1/6) scalars at 2.5×10⁹ GeV and 96 real (8,2,−½) at 2.147×10¹² GeV.
  - There is no 88 TeV scalar.
  - Portal couplings are free EFT inputs.
  - My earlier "κ ≈ 0.02" reading of their 2.11 coefficient was wrong (the coefficient was already loop-normalised).
- **Floor with the benchmark:**

  | M_VL | no scalars | scalars, κ = 0 | κ = 0.05 | κ = 0.1 | κ = 0.2 | κ = 0.3 |
  |---|---|---|---|---|---|---|
  | 1.74 TeV | 0.413 | 0.423 | 0.444 | 0.480 | 0.564 | 0.645 |
  | 4 TeV | 0.373 | 0.386 | 0.413 | 0.457 | 0.550 | 0.635 |

- **Sign correction:** every effect *raises* the floor, since δβ_λ > 0 needs a larger y′. Passes 12752–12757 called portal shifts floor-lowering and proposed a "lower edge − 0.05" robust line; that was wrong.
- **Correct statement:** the base 2.5% edge is itself the portal-proof exclusion line. Above it, an unknown portal can lift the floor by up to about 0.23 (κ = 0.3).
- **Where it's written up:** `DELIVERABLE_falsifier_curve.md` and the figure.

## 1. Magic-state distillation per encoded bit
- **The two routines:**
  - qubit 15-to-1: ε → 35ε³, threshold 0.141;
  - qutrit Golay strange-state routine: δ → (55/18)δ³, threshold **0.387** (best known for qutrits), but with success ≈ 1/1728 (Prakash 2003.02717).
- **Cost from ε₀ = 10⁻³ to 10⁻¹⁰:** 228 raw states per output for the qubit routine, against 3.6×10⁸ per output (2.3×10⁸ per bit) for the qutrit routine.
- **Verdict:** the Golay route to universal qutrit fault tolerance (transversal Cliffords plus strange-state distillation) is extremely noise-tolerant but post-selection-bound. It is a first-stage tool for very noisy inputs, not an efficient workhorse.

## 2. Hardware sketch of the no-jump PAM3 code
- **The code:** the 17 valid 4-symbol blocks ending at the middle level, from which the 16 lowest-energy are used. That gives E/bit = 0.141 (GDDR7-style: 0.232).
- **Check:** an 80,000-symbol random stream contained no full-swing transition.
- **Verilog:** encoder and decoder (with an error flag) are in `analysis/hw/nojump_pam3_4b4s.v`. Each is a single-cycle LUT of roughly 40–80 two-input gates.

## 3. Edge-inflation check of c
- **Patch:** grown by edge adjacency, with layers 1, 5, 15, 40, 105, giving 166 tiles and 380 boundary qutrits.
- **Result:** **c = 6.42 ± 0.25**. That compares with the JZE edge-inflation dimer value 6/ln((3+√5)/2) = 6.234 (0.8σ), and with the vertex-inflation value 6.834 that our vertex patches reproduce (6.60 ± 0.18).
- **Verdict:** the dependence on growth scheme comes out in the right direction.

## 4. Golay-tile networks
- **The tile:** the 12-qutrit CSS state of the self-dual extended Golay code [12,6,6]₃, which with one bulk leg gives [[11,1,5]]₃.
- **Not perfect:** 6|6 cut entropies range from 4 to 6 trits, maximal on 86% of cuts, so it is not a HaPPY tile.
- **Transversal gates survive:** chains of 2 and 3 tiles keep all **24/24** transversal Cliffords, with M on even tiles and PMP on odd tiles.
- **Verdict:** this makes explicit the trade-off between holographic perfectness (the AME tiles, 2/24 transversal) and transversal gates (Golay tiles, imperfect), consistent with the known no-go for holographic codes.

Sources: other-track response a1f3f0678; Prakash 2003.02717; Prakash–Saha 2403.06228 (Quantum 2025); 2408.00436; Jahn–Zimborás–Eisert 1911.03485; CMS-PAS-FTR-22-002; Han et al. 2302.14642.
