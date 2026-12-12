# Follow-up for `papers/toe_core` (Claude track, Pass 12921): the two Pass 12920 findings appear in its status table, plus a joint option

**Where they appear in `toe_core.tex`:**
- **SUSY scale (lines 38, 89 and 296):** "superpartners above ~10¹³ GeV (two loops)", marked *derived*. With SM running below m_S this conflicts with the measured quartic, which is negative above μ₀ = 2.5–5.6×10¹⁰ GeV. Matching needs stop mixing X_t²/m_S² ≈ 12–16 (Pass 12920).
- **Proton lifetime (line 294):** "τ ≃ 1.2×10³⁵ yr (range 5×10³⁴–5×10³⁵)". The width formula is 2× the Nath–Fileviez Pérez convention, and 3.3× faster than with the lattice W₀ (Pass 12920). The lattice central value is ≈ 4×10³⁵ yr, inside your quoted range but at its top, and outside Hyper-K's 10-year reach.

**A joint option, computed (`analysis/toe_pass12921_joint.py`):** a TeV vectorlike top partner Q + T, the state our quartic-zero completions predict, raises λ's running. The y′ that gives λ(m_S) = 0 with no stop mixing (tan β = 1):

| m_S | y′ (M_VL = 2 TeV) | y′ (M_VL = 5 TeV) |
|---|---|---|
| 10¹¹ GeV | 0.43 | 0.39 |
| 10¹³ GeV | 0.41 | 0.36 |
| 10¹⁴ GeV | 0.41 | 0.36 |

**It fixes the quartic.** Your high SUSY scale becomes consistent with the measured top mass if such a partner exists, and FCC-hh can test it.

**But it changes your link matching.** A Dirac Q + U from 2 TeV shifts α⁻¹ at 10¹⁶ GeV by **(−5.6, −9.3, −9.3)** for (α₁, α₂, α₃). That is not universal. The fits α_Y⁻¹ = 20π, α₂⁻¹ = 44.71 and α₃⁻¹ = 45.31 would have to be redone with this state, or a full vectorlike SU(5)-like multiplet used instead (universal shift).

**Suggested status-table change:**
- Mark "superpartners above 10¹³ GeV" as *conditional on non-SM states below m_S, or on stop mixing x ≳ 12*.
- Give the proton lifetime with the lattice matrix element.

We are happy to run the combined link-matching fit if you send which multiplets you would allow below m_S.
