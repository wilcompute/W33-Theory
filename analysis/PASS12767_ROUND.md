# Pass 12767 (Claude track): the SM code's selection rule is a twisted charge; gauge loops regenerate the portal; family-code ladder; a verified RS chiplet; random tensors move the radix optimum; cross-track results

- **Scripts:** `analysis/explore_pass12767_round.py` → `data/explore_pass12767_round.json`; `analysis/explore_pass12767_cross.py` → `data/explore_pass12767_cross.json`.
- **Hardware:** `analysis/hw/rs1513_gf16.v`.
- **Tests:** `tests/test_toe_pass12767.py` (8 pass).

## 1. Why the code picks scalar operators: a twisted-charge rule
- **Check weights:** the SM code's weights are c_j = −w₅(j), the fifth SO(10) weight component.
- **Rule:** with n = +1 for ψ and −1 for ψ†, a four-field pattern (three code qudits plus νᶜ) is a logical error exactly when **Σ n w₅ = 0 and Σ n w₅ w_a = 0 (a = 1..4)**. These are integer conditions. They are gauge charges twisted by the w₅ (SU(2)_R-type) direction.
- **Check:** the rule matches the direct mod-3 syndrome on all 100 gauge-neutral single-N patterns.
- **O_duNe (the W_R-exchange operator):** gauge neutral, but carries twisted colour charge ±4, so it has 0 of 3 realisations in the code.
- **O_uddN (B-violating):** 0 of 3, for the same reason. This is why no B-violating logical error exists.
- **Scalar N-operators:** O_LNLe 1/1, O_LNQd 3/6, O_QuNL 3/6.

## 2. The portal cannot vanish: the gauge-regenerated floor shift
- **β function:** 16π² dκ/dt = 9/4 g₂⁴ + 1/12 g₁⁴ − 1/2 g₂²g₁² (gauge part only), run inside the Pass 12761 RG system.

| boundary condition | κ at the scalar threshold | floor shift at 1.74 TeV | floor shift at 4 TeV |
|---|---|---|---|
| κ(M_Pl) = 0 | −0.053 | **+0.019** | **+0.025** |
| κ(M_S) = 0 (matching) | 0 | +0.0004 | +0.0012 |

- **Verdict:** a Planck-scale zero leaves about one FCC-hh σ (0.017) of floor shift. That corrects the earlier "κ ≈ 0.02, negligible" estimate, which ignored the long running range and the octet scalars' boost to g₂.

## 3. Family-code ladder (S15 ⊗ C)

| family code C | checks | distance | per-output leading error |
|---|---|---|---|
| [3,1,3] | 4 | 2 (90 weight-2 logical errors) | 7.5 ε² (cannot distil) |
| [3,2,2] | 8 | 3 | 7.50 ε³ |
| [3,3,1] (direct sum) | 12 | 3 | 6.25 ε³ |

[3,2,2] is the cheapest family code that keeps distance 3.

## 4. No-jump PAM3 + RS(15,13) over GF(16) chiplet
- **Synthesis:** the encoder is 187 cells and the decoder 596 (Yosys, `-noabc`).
- **Exact verification by linearity, in Yosys `eval`:** the encoder matches the model on all 52 basis messages, and the decoder corrects all 225 single-nibble errors plus 100 random cases.
- **Goodput** (no-jump slicer link, α = 0.3; bits/symbol):

| σ | RS(15,13), t = 1 | RS(15,11), t = 2 | RS(15,9), t = 3 |
|---|---|---|---|
| 0.04 | **0.851** | 0.733 | 0.600 |
| 0.06 | 0.442 | **0.576** | 0.559 |
| 0.08 | 0.100 | 0.221 | **0.331** |

- **Energy:** about 15 fJ/bit (assumed 0.5 fJ per cell toggle), still well below one DFE tap.

## 5. Random tensor networks: d = 3 is not generic
- **Setup:** Gaussian binary-tree networks with 8 legs.
- **Finding:** S/(min-cut · ln d) rises from 0.43 (d = 2) to 0.86 (d = 7). Information per unit dimension peaks at **d = 5** (0.262), against 0.247 at d = 3.
- **Verdict:** the d = 3 optimum belongs to networks that saturate the min-cut (perfect/stabilizer tensors). The holographic radix-economy claim must be stated for those.

## 6. Cross-track (the W33 track's 2026-11-30 protected-dynamics results)
- **SM-code locality spectrum (their theorem):**
  - Phase-type logical generators: weight 3, N = 25 (optimal HS norm 1/25).
  - Bit-type and mixed generators: weight 7, N = 270.
  - Compare their 3 / 10 / 66 for the tetracode / [[5,1,3]]₃ / Golay codes.
- **Transversal T:** neither their gauge-dressed [[15,1,4]]₃ nor the Golay [[11,1,5]]₃ core admits a weighted-triorthogonal transversal T, for any of the 6561 / 243 logical representatives (exact linear algebra; solution space {0}). Golay-type codes distil only via transversal Cliffords (H-type). The SM code is the T-type distiller, at distance 3 against distance 2 for Prakash–Saha's [17,1,2]₃.
- **Third-order virtual processes in the SM code** (their fifth-order construction, transplanted):
  - The induced logical phase generator is 338/3 · g³/Δ².
  - Its gauge-neutral share is 15%.
  - Ratios O_LNLe : O_LNQd : O_QuNL = 1 : 3 : 9/4 (energy depends on the check basis, as in their note).
- **Sterile scale caveat:** their sterile benchmark puts N at about 7.2 PeV. There the code's single-N operators belong to the theory above 7 PeV, not to collider νSMEFT.

Sources:
- Liao & Ma 1612.04527; Duarte et al. 1905.11375 (O_duNe as RRRR charged current); 2411.17414
- Hayden et al. 1601.01694 (random tensor networks)
- Prakash & Saha 2403.06228; Anwar, Campbell & Browne NJP 2012 / PRX 2012; Cervia et al. 2512.21874
- Prakash & Ramya 2610.21879
- Other-track commits b729fd051, 4db88f646, d62f95f64, b5e4e41fc, a1f3f0678, aef52939a
