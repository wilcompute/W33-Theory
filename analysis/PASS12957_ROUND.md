# Pass 12957 — Displacing the H_d wells makes CKM continuous but anarchic (P falls from 0.015 to 0); three-centre leptons do no better than FN (best ordering 0.015, average 0.004); dimension-5 proton decay barely constrains the parallel E₆ triplet in our closure; rank-1 onset lies 0.3–1.2 decades below the quartic zero

Claude track. Scripts:
- `analysis/toe_pass12957_three_center_wells.py`
- `analysis/toe_pass12957_scales.py`

Each writes the matching `data/toe_pass12957_*.json`. Test: `tests/test_toe_pass12957.py`.

## 0. Parallel commit cb1bd764a, read in full

Protected quantum curvature: an erasure criterion for continuous Pauli deformations, horizontal two-pulse logical rotations, a [[5,1,3]] two-block entangler, and a monopole line bundle with c₁ = ±1. Quantum-code geometry only: no flavour, Higgs or ledger content, so nothing to cross-test. The magnetic flavour work comes from b70f7d2fe, which Pass 12956 tested.

## 1. Item 1: GST mixing. Displaced H_d wells (quarks)

Pass 12956 found CKM quantised: ~ε when the wells are shared and aligned, O(1) when reordered. Here the H_d wells are displaced from H_u's by |Δ| (log-uniform per bin, random directions). Q stays shared, and ε is fixed to the mass-preferred bands.

| \|Δ\| | P(7) | median \|V_us\|, \|V_cb\|, \|V_ub\| |
|---|---|---|
| 0.001–0.003 | 0.015 | 0.020, 0.019, 0.0026 |
| 0.003–0.01 | 0.012 | 0.023, 0.021, 0.0074 |
| 0.01–0.03 | 0.005 | 0.045, 0.032, 0.023 |
| 0.03–0.1 | 0.0008 | 0.12, 0.080, 0.073 |
| 0.1–0.3 | 0 | 0.31, 0.22, 0.23 |

**Mixing grows with Δ, but all three angles grow together.** Displacement adds anarchic mixing (V_ub ≈ V_cb ≈ V_us), not the observed ordering V_us ≫ V_cb ≫ V_ub. So P falls. **The GST pattern needs a family-ordered (texture-zero) structure, which neither shared nor displaced wells supply.**

## 2. Item 4: three-centre leptons

**Model:** shared doublet L. Y_e = L† diag(c_e) E* and the symmetric Weinberg operator M_ν = L† diag(c_ν) Lᵀ*, with all six relative orderings. Coefficient bands are mass-informed; criteria and nulls as in Pass 12946.

| ν ordering | P | median sin²θ₁₂ | median \|U_e3\| |
|---|---|---|---|
| (0,1,2), aligned | 0 | 0.004 | 0.007 |
| (0,2,1) | 0 | 0.44 | 0.042 |
| (1,0,2) | 0.0007 | 0.004 | 0.008 |
| (1,2,0) | 0.003 | 0.19 | 0.53 |
| **(2,0,1)** | **0.015** | 0.47 | 0.042 |
| (2,1,0) | 0.005 | 0.18 | 0.52 |

**Comparison:**
- best ordering 0.015, against anarchy 0.009 and FN L = (0,0,1) 0.027 (Pass 12946);
- average over orderings 0.004, below anarchy;
- the best ordering is picked post hoc from six.

**Reordering does give large angles, but no better than anarchy or FN.**

## 3. Item 2: proton decay of the parallel E₆ doublet–triplet vacuum (estimate)

**Assumptions:**
- our closure (tan β = 1 SUSY at M_S = μ₀ = 3.3·10¹⁰ GeV);
- the standard dimension-5 scaling τ ~ 10³⁴ yr (M_HC/10¹⁶)² (M_S/10⁵)², with low tan β ([Hisano–Kobayashi–Kuwahara–Nagata, arXiv:1304.3651](https://ar5iv.arxiv.org/html/1304.3651); [Nagata–Shirai, arXiv:1312.7854](https://arxiv.org/abs/1312.7854)).

**Result:** p → K⁺ν̄ requires only **M_HC ≳ 2.3·10¹⁰ GeV** (Super-K, 5.9·10³³ yr) or **9.6·10¹⁰ GeV** (Hyper-K, ~10³⁵ yr). So the parallel track's coloured triplet, which is massive after their tuned λ = 1.6286, needs only to sit near M_S or above. The gauge-boson dimension-6 rate (~5·10³⁶ yr, Pass 12950) dominates. The doublet tuning itself is not relieved.

This is an order-of-magnitude estimate; no triplet Yukawas were computed.

## 4. Item 3: rank-1 onset versus the quartic zero

The ratio r(μ) = [3y_t⁴/(8π²)]/λ(μ) is 0.23 at m_t (one-loop SM). Pass 12955 found rank 1 for κ/λ ≳ 1, but that threshold depends on normalisation. Taking thresholds of 0.5, 1 and 2, the onset precedes λ = 0 by **1.24, 0.58 and 0.29 decades**.

One-loop running puts λ = 0 at 10⁸ GeV, below the programme's NNLO μ₀ = 3.3·10¹⁰ GeV, so only the gap is used. **Top-only (rank-1) shape selection turns on within about a decade below μ₀.** That makes the Pass 12955 §6 argument quantitative. It is still conditional on the supplied magnetic Higgs being the SM Higgs.

## Status

- **Masses:** derived given supplied ε (three-centre structure).
- **Mixing:** no structure tested gives the observed ordering. Shared wells give ~ε, reordered wells O(1), displaced wells anarchic. **The missing ingredient is a family-ordered texture zero.**
- **Leptons:** at most FN-level.
- **Proton decay:** not a constraint in this closure.
- A : B′ = 1.27, unchanged.
