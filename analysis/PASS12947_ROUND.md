# Pass 12947 — The joint flavour fit picks the parallel track's 5̄; SO(10) with two Higgs barely works; the parallel texture predicts m_ββ ≈ 3 meV; the corpus Cabibbo construction predicts nothing else; ledger rows pass flavour checks

Claude track. Script `analysis/toe_pass12947_flavour.py`. Data `data/toe_pass12947_flavour.json`. Test `tests/test_toe_pass12947.py`. Cross-track addendum 2 in `analysis/CROSS_TRACK_12945_FLAVOUR_TEXTURE.md`.

## 1. SO(10) with two Higgs representations (10_H + 126_H or 120_H)

With one FN charge per 16, every Yukawa shares ε^(T_i+T_j) and only the O(1) symmetric coefficients differ. A Higgs charge just shifts all entries equally. **Best: P = 0.0027 (ε = 0.3, T = (4,2,0))**, against 0.037 for the best SU(5) assignment.

**Reason:** m_c/m_t ≈ 1/290 and m_s/m_b ≈ 1/50 must share one power of ε, and only O(1) coefficients can bridge the factor 6. **The remedy is sector-dependent charges**, i.e. breaking the 16 to SU(5) multiplets with different charges, which is what the joint fit (§4) prefers.

## 2. 0νββ and Σm_ν for the parallel texture

**Setup.** The texture is read as a Weinberg matrix with L = (0,0,1), selecting draws with m₂/m₃ within 0.3 dex of 0.17. It uses the measured angles and random Majorana phases.

**Predictions:**
- m₁ median 1.1 meV;
- **m_ββ median 2.9 meV (90%: 1.2–4.8 meV);**
- **Σm_ν median 0.060 eV (90%: 0.059–0.063).**

**Testability:** m_ββ is below LEGEND-1000/nEXO (~9–20 meV). Σm_ν sits at the normal-ordering floor, consistent with DESI (BF ≈ 1.6, Pass 12943).

## 3. The corpus Cabibbo construction (`PHYSICS_INVENTORY.md`)

**What the corpus claims:**
- the Cabibbo angle only, in two forms: θ_C = Φ₃° = 13° (sin = 0.22495), and sin θ_C = 3/√178 (0.22486);
- 3/√178 used as the Froggatt–Nielsen ε.

**No V_cb, V_ub or other angle is predicted, so the joint CKM test is impossible.**

**Reading:**
- Two formulas for one number illustrate the grammar freedom behind the look-elsewhere penalty of Pass 12946.
- ε ≈ λ_Cabibbo is the standard Froggatt–Nielsen choice (Q₁ − Q₂ = 1), so it is not distinctive.
- The fair-null fits here prefer ε = 0.2–0.25, which is consistent with that standard choice.

## 4. Joint SU(5) fit: quarks, charged leptons and neutrinos (13 observables)

| 5̄ charges | best P | at |
|---|---|---|
| any | 0.0027 | **T = (4,2,0), F = (1,1,0)**, ε = 0.25 |
| anarchic F = (0,0,0) | 0.0000 | — |
| parallel-like F = (1,1,0) | 0.0027 | the global best |

**Reading:** the globally best joint assignment uses exactly the parallel track's 1–2-symmetric 5̄ (their lepton-doublet charges (0,0,1), up to a shift). Only the 10 must split. This is the strongest positive cross-track result so far: half of their structure is what the data pick.

## 5. Flavour checks on the ledger rows

**B′ singlet top partner** (y′ ≈ 0.5):

| M_T (GeV) | s_L | \|V_tb\| | ΔT |
|---|---|---|---|
| 1500 | 0.058 | 0.998 | ~0.020 |
| 2000 | 0.043 | 0.999 | ~0.013 |
| 3000 | 0.029 | 0.9996 | ~0.007 |

Against measured |V_tb| = 1.010 ± 0.027 and a ΔT bound of ~0.1, all three pass.

**A's heavy quarks:** their mixing is ~f_a/M_P ~ 10⁻⁸, so negligible.

**No flavour factor is needed in the ledger.**
