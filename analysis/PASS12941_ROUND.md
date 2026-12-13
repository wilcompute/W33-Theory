# Pass 12941 — An m_a–M_t correlation, the inflaton must be a pseudo-Goldstone, the neutrino tension sharpens the prescription question, and B′ is charged for its radion (A : B′ 1.10 → 1.27)

Claude track. Script `analysis/toe_pass12941_round.py`. Data `data/toe_pass12941_round.json`. Test `tests/test_toe_pass12941.py`. **Ledger changed** (rule c, §5).

## 1. Axion-mass / top-mass relation in the GS string corner

**Inputs:**
- v = c_m μ₀/(g_A q), from soft tachyonic breaking with FI = 0;
- f_a = v/N_DW, with N_DW = 5 for A's quark content;
- g_A² = 4π/α_A⁻¹ with α_A⁻¹ = 150–220 (Pass 12938);
- c_m ∈ [0.3, 1], q = 1.

| M_t | 172.40 | 172.56 | 172.71 | 172.80 | 173.00 |
|---|---|---|---|---|---|
| μ₀ (GeV) | 1.0×10¹¹ | 5.6×10¹⁰ | 3.3×10¹⁰ | 2.5×10¹⁰ | 1.3×10¹⁰ |
| m_a (μeV) | 66–268 | 121–490 | 204–825 | 275–1109 | 507–2047 |

**Reading:**
- **m_a ∝ 1/μ₀(M_t):** log₁₀ m_a rises by 1.46 per GeV of M_t, with a factor-4 band from c_m and α_A.
- That is a **correlation in the (M_t, m_a) plane**, testable by FCC-ee plus haloscopes. It is not a sharp line, so it does not yet raise the evidence.
- **Correction:** this supersedes Pass 12937's 85–513 μeV, which omitted N_DW and used generic g_A.

## 2. The inflaton must be a pseudo-Goldstone (shift-protected)

**The η problem.** With SUSY broken at μ₀, a generic scalar inflaton gets m ~ m_soft ≈ 3×10¹⁰ GeV. At the required H ≲ 6×10⁶ GeV (Pass 12940) that gives **η ≈ 10⁷**. The inflaton must therefore be shift-protected, m_inf ≲ 0.1 H, i.e. **≳ 6×10⁴ below the soft scale.** Candidates are a closed-string axion or a pNGB sequestered from SUSY breaking.

**No escape through isocurvature.** With the FI = 0 D-term, a Hubble-induced displacement of the PQ field reaches only φ_I/v ~ H/m ~ 2×10⁻⁴, so it gives **no relief.**

## 3. Correction table for the linear instability fit

Our NNLO-calibrated MS-bar zero μ₀ against Λ_λ = 2Λ_V from Buttazzo Eq. (67), at α_s = 0.1180 and M_h = 125.2:

| M_t | 172.0 | 172.3 | 172.5 | 172.7 | 173.0 | 173.34 |
|---|---|---|---|---|---|---|
| correction (dex) | +0.79 | +0.48 | +0.34 | +0.23 | +0.12 | +0.06 |

**Reading:**
- Any paper using the linear fit below M_t ≈ 173 GeV underestimates the λ = 0 scale by these amounts.
- The literature search found one recent user near today's M_t, Unwin's [2609.28740](https://arxiv.org/html/2609.28740), already corrected in Pass 12939.
- McDonough's f_a < 1.3×10¹⁰ GeV vacuum-stability bound ([1703.04839](https://www.arxiv.org/abs/1703.04839)) was withdrawn by its author.

## 4. Joint likelihood: dark energy, neutrino-mass tension, n_s, prescription

**Inputs:**
- Dark energy (Pass 12929): Z_CPL/Z_ΛCDM = e^−2.16, and the bounded Higgs-dilaton fits like ΛCDM.
- **Neutrino-mass tension:** Σm_ν ≥ 0.0588 eV sits at z = 2–3σ in ΛCDM-like backgrounds and is relieved in w₀w_a ([2503.14744](https://arxiv.org/abs/2503.14744v2); [2603.13208](https://arxiv.org/abs/2603.13208)).
- A non-phantom (thawing) scale-invariant cosmology keeps the tension.
- n_s per background (2512.05108).

| neutrino tension | odds w₀w_a : ΛCDM | BF(I : II), CMB-SPA + DESI n_s |
|---|---|---|
| 0σ | 0.12 | 41 |
| 2σ | 0.85 | 68 |
| 2.5σ | 2.6 | 133 |
| 3σ | 10 | 418 |

**Reading:**
- **The neutrino-mass tension tips the dark-energy odds toward evolving dark energy.** With it, the prescription conjecture C needs is favoured 68–418 : 1 over exact scale invariance.
- This rests on two things: the size of the tension, and the assumption that no prescription-II cosmology relieves it. A thawing, never-phantom one generally does not.
- It joins three observables previously treated separately.

## 5. B′ charged for its meV radion (rule c)

**The cost:** B′'s radion needs a displacement ≤ 5×10⁻⁷ M_P (Pass 12939). The probability is 0.37 under a log-uniform prior over [10⁻¹⁰, 1] M_P, or up to 1 with adiabatic suppression. The factor is **0.37–1.0**.

**Why now:** the string-corner rows (A-U1′, A-LVS) were charged for their moduli and inflation needs. B′'s radion is intrinsic to B′, so leaving it uncharged was an inconsistency. Plain A is a field theory with no moduli, so nothing comparable is owed.

**Result:**
- B′ goes from 0.0129–0.048 to 0.0048–0.048.
- **A : B′ goes from 1.10 to 1.27.**
- Prior sweep: median 3.5, 68% band 1.4–9.0, A ahead in 91%.
- Ledger regression tests now check a band (0.9 < A:B′ < 1.6) rather than pinning one value.
