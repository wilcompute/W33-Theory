# Pass 12946 — Flavour fair-null, part 2: the parallel texture is the best tested for leptons; SU(5) localises the problem to the 10; SO(10) with one charge per 16 fails outright; the corpus Cabibbo formula is p = 0.07 before grammar trials; the verdicts are robust

Claude track. Script `analysis/toe_pass12946_flavour.py`. Data `data/toe_pass12946_flavour.json`. Test `tests/test_toe_pass12946.py`. Cross-track addendum in `analysis/CROSS_TRACK_12945_FLAVOUR_TEXTURE.md`.

## 1. Lepton sector

**Setup.** The parallel texture is n_ij = L_i + L_j with L = (2,2,3), i.e. lepton-doublet charges (0,0,1). The same charges enter Y_e ~ ε^(L_i+e_j), with the e charges and ε scanned.

**Observables:**
- m_e/m_μ, m_μ/m_τ, m₂/m₃ = 0.17 and |U_e3| = 0.149, each within 0.5 dex;
- sin²θ₁₂ ∈ [0.2, 0.45] and sin²θ₂₃ ∈ [0.35, 0.65].

| L charges | best P | at |
|---|---|---|
| **parallel (0,0,1)** | **0.027** | ε = 0.25, e = (5,2,0) |
| anarchy (0,0,0) | 0.009 | ε = 0.1, e = (3,1,0) |
| hierarchical (2,1,0) | 0.003 | ε = 0.25, e = (5,2,0) |

**Reading:** the parallel texture is the best of the three cases tested for leptons, a modest positive result for that model. This is consistent with Pass 12945 §6.

## 2. Where the needed split lives (the bundle map)

The SU(5) scan (§4) shows the 1–2 symmetry must break in the **10 = (Q, u^c, e^c)**: the best T is (4,2,0). The 5̄ = (d^c, L) can keep it (F = (1,1,0) still gives P = 0.020).

In the parallel track's arrow-charge language (charges e_j − e_i on four line bundles), a four-label quiver allows arrow distances 0–3. So **placing the three 10-type generations on labels at distances (3,2,0), or (4,2,0) with one extra arrow, from the Higgs labels** is the concrete target. Their current assignment puts generations 1 and 2 at the same distance.

**Caveat (§4b):** if 10 and 5̄ come from one 16, they cannot be split independently. See below.

## 3. The corpus Cabibbo formula sin θ_C = q/√(Φ₃² + q²) = 3/√178

**Accuracy:** 0.22486, against |V_us| = 0.22431 ± 0.00085, a pull of +0.65σ.

**Broad grammar a/√b (a ≤ 10, b ≤ 300):** 1,072 values, density 3.1 within the claimed distance. **The nearest value is expected this close (P ≈ 0.95).**

**Narrow corpus grammar** q/√(Φ_n(q)² + q²), with q a prime power from 2 to 13 and n = 1–6: 53 values, 10 of them in [0.15, 0.30]. **P(a hit this close) = 0.07.** That is before charging for the choice of grammar, which was made after seeing the answer. A trials factor of a few for the grammar makes it unremarkable.

**Verdict:** suggestive at most; not evidence.

## 4. SU(5) and SO(10) charge scans

Nine observables: four quark ratios, three CKM angles, two charged-lepton ratios.

| constraint | best P | at |
|---|---|---|
| none | 0.037 | T = (4,2,0), F = (1,0,0), ε = 0.2 |
| T₁ = T₂ (10 symmetric) | **0.000** | — |
| F₁ = F₂ (5̄ symmetric) | 0.020 | T = (4,2,0), F = (1,1,0) |
| **SO(10)-like T = F (one charge per 16)** | **0.000** | — |

**Reading:** a single additive charge per SO(10) 16 cannot fit flavour. This is the known need for sector-dependent structure in SO(10) flavour models, such as several Higgs representations or Georgi–Jarlskog factors. **It applies to the parallel track's E₆/SO(10) setting independently of its 1–2 symmetry.**

## 5. Robustness of the Pass 12945 verdicts

| coefficient spread | tolerance | FN P | best 1–2-symmetric P |
|---|---|---|---|
| 0.3 | 0.3 / 0.5 / 0.7 dex | 0.048 / 0.274 / 0.636 | 0 / 0 / 0.0007 |
| 0.5 | 0.3 / 0.5 / 0.7 dex | 0.020 / 0.189 / 0.507 | 0 / 0 / 0.0013 |
| 0.8 | 0.3 / 0.5 / 0.7 dex | 0.005 / 0.081 / 0.315 | 0.0007 / 0.0007 / 0.0020 |

**FN beats the 1–2-symmetric textures by a factor of at least 7, and usually by more than 100, in every setting. The verdicts are robust.**
