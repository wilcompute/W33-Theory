# Pass 12772 (Claude track): dynamical matter reopens the topological phase at SM K/J, K/J is a property of the check presentation, gauge-invariant logicals form their own K/J class, J-amplified Ramsey, muon decay and the full portal band

- **Scripts:** `analysis/explore_pass12772_{matter,gscan,amplify,round,tinker}.py` → `data/explore_pass12772_*.json`.
- **Tests:** `tests/test_toe_pass12772.py`.

## 1. Dynamical matter: from Gauss-law sectors to the 12J lifting
- **Model:** the unitary-gauge 2×2 torus plus the matter on-site term −g Σ_v (G_v + G_v†), where G_v is the vertex gauge shift.
  - Solved for the lowest 12 levels by block LOBPCG, which handles exact degeneracies.
  - Check: at J = 0 it reproduces the Pass 12771 Gauss-law spectrum exactly (sectors 1 + 6 + 2 at 0, 1.250×10⁻⁴ and 1.874×10⁻⁴, E0 shifted by −8g).
- **J sweep (g = 3, h/K = 0.1).** The 9 sectors split ∝ **J²/g**: the sector lift grows ×9 from J = 0.001 to 0.003. The spread fits δ ≈ (6.5–7.4)·J²/g, consistent with charge-pair (Wilson-loop) tunnelling around the length-2 cycles.

| J | 0 | 0.001 | 0.003 | 0.01 | 0.03 | 0.1 | 12/49 (SM) |
|---|---|---|---|---|---|---|---|
| spread of lowest 9 | 1.87e-4 | 1.87e-4 | 1.88e-4 | 2.67e-4 | 1.85e-3 | 0.0217 | 0.149 |
| gap to 10th | 5.39 | 5.39 | 5.39 | 5.39 | 5.39 | 5.38 | 5.34 |

- **Result:** **with gapped matter, SM-code vertices (K/J = 49/12) keep 9 quasi-degenerate sectors below a 5.3K gap.** That is the topological (deconfined) regime. Pass 12770's "Higgs only" verdict belongs to the g = 0 limit (static charges, no matter kinetic term), which is the model the vertex-code derivation produced.
- **g scan at J = 12/49 (h/K = 0.1).** Before the run I predicted the crossover where the lowest charge excitation (≈ 3g) meets the sector spread (≈ 7J²/g): **g\* ≈ 1.5J ≈ 0.37**.

| g | 3 | 1 | 0.3 | 0.1 | 0 |
|---|---|---|---|---|---|
| E1 − E0 | 0.100 | 0.554 | 2.46 | 2.88 | 2.936 (= dressed 12J) |
| spread of lowest 9 | 0.149 | 0.749 | 3.01 | 2.94 | 2.936 |
| gap 9 → 10 | 5.34 | 2.80 | 0.39 | ≈ 0 | ≈ 0 |

  - The 9-sector cluster survives at g = 1 (spread/gap 0.27).
  - By g = 0.3 a unique Higgs ground state has split off, with E1 − E0 already 84 % of 12J.
  - The crossover lies between g = 1 and 0.3, as predicted.
- **Verdict:** the SM-code phase is set by the **matter charge gap g relative to J**, not by K/J alone:
  - deconfined for g ≳ 1.5J;
  - Higgs for g ≲ 1.5J, which includes the g = 0 model derived from the vertex code.
  - Whether a vertex code generates a matter on-site term, and how large it is, is now the deciding question.

## 2. K/J belongs to the check presentation, not the code
- **SM code:** all 25 weight-3 logical supports admit a redundant row-space check vanishing on one leg and nonzero on the other two. Weighting such a check by w = 8–19 raises that logical to K/J ≥ 16. One redundant row of weight 24 puts 72 % of logicals at K/J ≥ 16.
- **Projector theorem:** with the equal-weight full-row-space presentation (the stabilizer-group projector), every site that sits in a check has s_i = p^k − p^(k−1) (54 here), so **K/J = 3 for every code**, the minimum. Checked on 120 random check matrices over GF(2), GF(3) and GF(5).
- **Correction:** "fixed by SO(10) spinor geometry" (Pass 12770) holds only for the minimal 4-check presentation. The code fixes the logicals; the Hamiltonian presentation fixes the phase.

## 3. Gauge-invariant logicals form their own K/J class
| K/J class | weight-3 logical triples (× logical N) | hypercharge |
|---|---|---|
| 27/8 (9) | QQe^c ×3, QQu^c ×3, LQu^c ×3 | charged |
| 49/12 (12) | u^c d^c e^c ×3, QQd^c ×6, LQu^c ×3 | charged |
| **169/32 (4)** | **L L e^c ×1, L Q d^c ×3** | **neutral** |

- **Corrected in Pass 12773:** with conjugate fields allowed, 7 logicals are gauge-neutral. The 169/32 class holds the 4 *holomorphic* ones (no conjugates). The mixed-chirality O_QuNL (L N Q̄ ū, ×3) sits in the lowest class, 27/8. The statement below holds for unconjugated triples only.
- **The match:** the highest-K/J class is exactly the hypercharge-neutral triples. These are the only logicals that form gauge-invariant operators with N (O_LNLe, O_LNQd), with the same field content as the lepton-number-violating R-parity couplings λ, λ′. The same holds for p = 5.
- **Shared site:** all four pass through the charged-lepton component e_L (T₃ = −½, Q = −1).
- **Why it is the most unbalanced:** e^c sits in 1 check and L in 3–4.
- **Selective deconfinement** (hill-climb over weights on all 80 checks, with every site checked):
  - with the charged logicals capped at K/J ≤ 5, 8 or 10, the gauge-invariant ones reach at most 6.9, 10.4 or 13.4;
  - that is a bias of about 1.35×, not a clean separation across the onset at K/J ≈ 10–16;
  - without the s ≥ 1 constraint the optimiser simply switches off every check on e_L.

## 4. J-amplified Ramsey for the deconfined-regime gap
- **Idea:** run at J′ = A·J_Golay, read Δ′ = 12J′·Z, and divide by A. This cuts the gate count by A *if* Z = Δ/12J does not depend on J.

| h/K | A = 1 | 4 | 16 | 64 |
|---|---|---|---|---|
| 0.1: Z | 0.9990 | 0.9992 | 0.9987 | 0.9991 |
| 0.1: 2-qutrit gates (break-even ε) | 5414 (1.3e-4) | 1350 (5.1e-4) | 358 (1.9e-3) | **102 (6.8e-3)** |
| 0.3: Z | **1.0706** | 0.9954 | 0.9966 | 0.9902 |
| 0.3: 2-qutrit gates (break-even ε) | 43398 (1.6e-5) | 5414 (1.3e-4) | 1350 (5.1e-4) | 358 (1.9e-3) |

- **h/K = 0.1:** amplification is exact (Z flat to 3×10⁻⁴), so the Golay gap is measurable with 102 gates instead of 5414. But there Z = 1: the measurement only returns 12J.
- **h/K = 0.3 (near the window edge):** the true Golay point has a **+7 % enhancement** that every amplified run erases. It comes from tunnelling within the near-degenerate flat manifold (order h⁴/K³), comparable to 12J only at the real J. Raising J by 4 already buries it.
- **Verdict:** J-amplification is cheap exactly where there is nothing to see. The deconfined-regime signature, Z − 1, needs the unamplified J. That costs about 4×10⁴ gates, with a break-even error of 1.6×10⁻⁵.

## 5. Muon decay and the full portal band
- **O_LNLe in muon decay** (needs m_N < m_μ):
  - Rewriting the operator into the standard muon-decay ordering gives g^S_LR = −(3/2)κ and g^T_LR = κ/8.
  - The final TWIST global fit gives |g^S_LR| < 0.050.
  - Reach: Λ/√C ≈ **0.95 TeV**, against about 290 TeV from pion decay on C_ledq.
  - At the pion limit, the flipped ratio C_LNLe/C_ledq = 4/9 implies |g^S_LR| ~ 2×10⁻⁷. Muon decay can't see the flipped toy unless its flavour structure decouples the semileptonic operators.
- **Portal fit:** classes κ_a = λ₁ − (5/6)λ₇₈ (two copies) and κ_b = λ₁ + (7/6)λ₇₈ + λ_x/4. The d-tensor adds nothing (Pass 12771).
  - Use the Pass 12769 floor-shift curve f(κ_GUT), applied per copy: shift = (2f(κ_a) + f(κ_b))/3.
  - Profiling λ₁ leaves one direction, Δ = 2λ₇₈ + λ_x/4.
  - Bands: **−0.056 ≤ Δ ≤ 0.060 at 1σ** and **−0.088 ≤ Δ ≤ 0.094 at 2σ** (σ_y′ = 0.017).
  - This is wider than the Pass 12770 estimate (|Δ| ≤ 0.04), because λ₁ can sit at the floor minimum.
  - Caveat: per-copy additivity is an approximation.

## Sources
- TWIST final global fit: Bueno et al. 1112.3606 (PRD 85, 092013); MacDonald et al. 0810.3181
- Stabilizer gauge structure: Schmitz 1809.10151; chain-complex redundancies 2310.16032
- Trapped-ion qutrit Z₃ toric code (Nat. Commun. 2025); S₃ quantum double on qutrits 2601.10065; qudit lattice QED with matter (Nat. Phys. 2025)
