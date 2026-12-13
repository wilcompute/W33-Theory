# Pass 12937 — String realisation at M_SS = μ₀: the Green–Schwarz axion, moduli, dark radiation; A's quality now charged (A : B′ 1.10 → 0.80)

Claude track. Script `analysis/toe_pass12937_round.py`. Data `data/toe_pass12937_round.json`. Test `tests/test_toe_pass12937.py`. **Ledger changed under the Pass 12915 rule (c)**, which allows a factor change for a demonstrated cross-model inconsistency; here, the inconsistency flagged in Pass 12936.

## 1. The Green–Schwarz route for completion A's axion

An anomalous U(1)_A made massive by GS (Stückelberg) eats mostly the closed-string axion when M_s ≫ v. The open-string phase of φ is then the QCD axion, with f_a ≈ v.
- **No heavy-quark floor:** GS cancels the anomalies, so A's three-multiplet content works (N_DW = 5).
- **Axion scale, if the FI term is ≈ 0:** v ≈ m_soft/(g_A·q), giving f_a ≈ μ₀/(g_A·q) = 1.1–6.7×10¹⁰ GeV, i.e. **m_a ≈ 85–513 μeV**. That is A's band, and it derives A's f_a ≈ μ₀ coincidence.
- **Quality:** PQ violation enters only through e^(−S)φ^k. It needs S ≥ 166–179, i.e. **α_A⁻¹ ≳ 27–28** for the anomalous brane stack. That is a plausible cycle volume.
- **Conditions:** the FI term must be ≈ 0 (otherwise v ~ √ξ, model-dependent), and α_A⁻¹ ≳ 27.

## 2. LVS scale relations

| | W₀ = 0.1 | W₀ = 1 | W₀ = 10 |
|---|---|---|---|
| unsequestered M_s = √(M_P μ₀/W₀) | 9×10¹⁴ | 2.8×10¹⁴ | 9×10¹³ |
| sequestered M_s | 1.3×10¹⁶ | 5.8×10¹⁵ | 2.7×10¹⁵ |
| sequestered m₃/₂ | 6.5×10¹² | 1.4×10¹³ | 3.0×10¹³ |

All in GeV.

**The √(μ₀ M_P) recurrence (Pass 12936) is forced** in unsequestered LVS, where m_soft ~ m₃/₂ = W₀M_P/V and M_s = M_P/√V. That gives M_s = √(M_P m_soft/W₀) identically. It is a consequence of LVS, not independent evidence.

## 3. A's ledger row: quality charged (resolves the Pass 12936 flag)

> **REVERTED in Pass 12938.** The quality charge was itself inconsistent: axion quality matters only for strong CP, which the ledger never credits (the Pass 12733 convention keeps naturalness-type considerations out of the evidence). Also, in the sequestered corner, the GS route has FI = 0 and α_A⁻¹ ≈ 150–220 ≫ 27. A : B′ is back to 1.10.

**The factor:** 0.3–1.0. It is 1 if the GS route is available (FI ≈ 0 and α_A⁻¹ ≳ 27), lower otherwise. Without GS, the N_DW ≥ 11 floor breaks A's PQ-assisted unification content. The factor is also added to the prior sweep (quality ∈ {0.3, 0.65, 1}).

**Result:**
- A goes from 0.026–0.041 to **0.0078–0.041**.
- **A : B′ goes from 1.10 to 0.80.**
- Prior sweep: median 2.2 → 1.31, 68% band 0.48–3.52, A ahead in 83% → 60%.

**Effect:** A and B′ are now level within their uncertainties. The tests that pinned 1.10 (Passes 12912–12914, 12925–12936) were updated with the reason recorded in each.

## 4. Moduli cosmology and dark radiation at M_SS = μ₀

**Unsequestered (m₃/₂ = μ₀):**
- The volume modulus has m_V = μ₀/√V ≈ 1–12×10⁶ GeV and decays at **T ≈ 0.07–2 GeV**. That is above BBN, but the modulus dominates and dilutes everything produced earlier.
- That includes the bino freeze-in and leptogenesis windows of Passes 12935–12936. Baryogenesis and dark matter would then have to come from the modulus decay itself.

**Sequestered (m_soft = μ₀):**
- m_V ≈ μ₀ = 3.3×10¹⁰ GeV, decaying at T ≈ 1.7×10⁵ GeV. There is no BBN problem, but there is the same dilution issue for anything produced earlier.
- **Dark radiation:** the shift-symmetric Higgs sector is exactly the tan β = 1 Kähler. With it, the simplest sequestered LVS model predicts **ΔN_eff = 1.56–1.74** ([1208.3562](https://arxiv.org/pdf/1208.3562)), against Planck's ≲ 0.2–0.4.
- **Escapes:** an extended Higgs sector brings it to ~0.14 ([1511.05447](https://www.arxiv.org/abs/1511.05447)); fast decay to Higgses avoids modulus domination ([JHEP 09 (2022) 198](https://cris.unibo.it/retrieve/7e9049e2-737e-4783-b795-e1555aeedc4e/JHEP09%282022%29198.pdf)).

**The tension:** the same symmetry that derives λ(μ₀) = 0 drives dark-radiation overproduction in the minimal string realisation.

## 5. Proton decay at the string scale

Unsuppressed dimension-6 operators at M_s need **M_s ≳ 4–7×10¹⁵ GeV**.
- **Sequestered LVS** (2.7×10¹⁵–1.3×10¹⁶) passes or is marginal.
- **Unsequestered** (≤ 9×10¹⁴) fails, unless baryon number is protected, as by the (anomalous, GS-massive) U(1)_B typical of D-brane models.

## Net

A string home for the quartic-zero programme is coherent only in a narrow corner:
- sequestered LVS, for proton decay;
- an extended Higgs sector or fast Higgs decay, for dark radiation;
- FI ≈ 0 with α_A⁻¹ ≳ 27, for the GS axion with f_a ≈ μ₀;
- non-thermal baryogenesis and dark matter after the modulus decays.

**Separately, charging A's axion-quality cost consistently moves A : B′ to 0.80. A no longer leads.**
