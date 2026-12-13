# Pass 12936 — The heavy-quark floor is generic, the string scale removes the Landau pole, and completion A carries the same hidden quality cost

Claude track. Script `analysis/toe_pass12936_round.py`. Data `data/toe_pass12936_round.json`. Test `tests/test_toe_pass12936.py`. The ledger row A-U1′ now includes a structural prior.

## 1. The DFSZ route is closed by the tan β = 1 symmetry

Three requirements on the Higgs U(1)′ charges:
- A shift-symmetric Kähler term |H_u + H_d†|² needs q_u = −q_d.
- Equal soft masses m²_Hu = m²_Hd under the U(1)′ D-term (D′ ~ m_soft²/g′ after soft breaking) need q_u = q_d.
- A gauge-protected PQ coupling φ^k H_u H_d needs q_u + q_d ≠ 0.

The first two force **q_u = q_d = 0** (sympy), so H_uH_d is neutral. Then μ H_u H_d is allowed, and no gauge-protected PQ charge can sit on the Higgs bilinear. The colour anomaly must come from new heavy quarks, so **Pass 12935's floor Δb = N_DW ≥ 11 stands** for any tan β = 1 SUSY completion.

## 2. The string scale ends the field theory before the hypercharge pole

Large-volume relations with m_soft = M_SS = μ₀:

| W₀ | unsequestered V | M_s (GeV) | sequestered V | M_s (GeV) |
|---|---|---|---|---|
| 0.01 | 7×10⁵ | 2.8×10¹⁵ | 8×10³ | 2.7×10¹⁶ |
| 1 | 7×10⁷ | 2.8×10¹⁴ | 1.7×10⁵ | 5.8×10¹⁵ |
| 10 | 7×10⁸ | 9×10¹³ | 8×10⁵ | 2.7×10¹⁵ |

**M_s = 9×10¹³ – 2.7×10¹⁶ GeV, below the hypercharge strong-coupling scale of 9×10¹⁶ – 8×10¹⁸ GeV (Pass 12935).** So the Landau pole is not reached within the 4D theory, and the missing unification is replaced by string-scale gauge couplings.

Three things now coincide:
- the unsequestered value M_s ≈ √(μ₀ M_P) ≈ 2.8×10¹⁴ GeV;
- the 2012 F-theory M_c ≈ 3×10¹⁴ GeV;
- the natural Kim–Nilles PQ scale from Pass 12933.

That makes √(μ₀ M_P) one recurring scale. This is noted, not claimed. A string-scale GUT with X bosons there would face the proton-decay problem of Pass 12933.

## 3. Bino dark matter together with thermal leptogenesis

Bino freeze-in fixes T_rh ≈ m_χ/23. Thermal leptogenesis needs T_rh ≳ 2×10⁹ GeV (Giudice et al. order).
- Together: m_χ ≥ 4.6×10¹⁰ GeV, which must be ≤ M_SS ≤ μ₀.
- That requires **M_t ≤ 172.62 GeV, 0.4σ** from the combined 172.71 ± 0.23.
- Otherwise leptogenesis must be non-thermal.

**A joint window exists**, and it is a mild top-mass preference.

## 4. Structural prior for A-U1′

**Choices being priced:**
- Five known mechanisms derive λ(M) = 0: SUSY tan β = 1 by a shift symmetry, SUSY tan β = 1 by H_u ↔ H_d† exchange, supersoft Dirac gauginos, 5D gauge-Higgs unification, and Higgs parity.
- Three routes tie f_a to M_SS: soft-term U(1)′, an anomalous U(1) D-term, and Kim–Nilles / flat direction.

**Result:** structural prior **0.067–0.20**, against A's coincidence factor of 1/8.

**The A-U1′ row now reads 0.000–0.014.** A : B′ is unchanged at 1.10.

## 5. Completion A carries the same hidden cost

At f_a = 10¹⁰–10¹¹ GeV, without SUSY, Planck-suppressed PQ violation must start at **dimension 11–12**. Equivalently, a dimension-5 coefficient must be **≤ 8×10⁻⁴⁹**.

**Protecting it with a discrete gauge Z_N symmetry** runs into the Ibáñez–Ross Z_N × SU(3)² condition for KSVZ quarks: N_Q ≡ 0 mod N. So N_DW ≥ N ≥ 11. **That is the same heavy-quark floor as A-U1′**, and it is incompatible with A's three-multiplet PQ-assisted unification content.

**The escape:** Green–Schwarz cancellation, for example a string axion.

**Ledger:** A's row omits this cost, which is an inconsistency between the A and A-U1′ rows under the Pass 12915 rule (c). **It is flagged here, not charged.** The size of a fair factor depends on whether a Green–Schwarz escape is granted to A. If it is not, A and A-U1′ pay comparable costs.
