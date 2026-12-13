# Pass 12935 — The built U(1)′ axion model at two loops: a structural floor, a near-Planck Landau pole, no unification; priced in the ledger

Claude track. Script `analysis/toe_pass12935_round.py`. Data `data/toe_pass12935_round.json`. Test `tests/test_toe_pass12935.py`. The ledger gains the row "A-U1′".

## 1. Leaner content: a structural floor

**The floor.** With complete SU(5) multiplets, the colour anomaly forces a·X₁ = b·X₂, with X = n₅ + 3n₁₀. So the SM beta-function shift is **Δb = X₁ + X₂ = N_DW = a + b ≥ 11 in every model of this class.**
- 10+10̄ pairs reduce the number of multiplets (e.g. 3+5 five-pairs plus one ten-pair) but not Δb.
- The gravitational residual 5(a·n₁₀,₁ − b·n₁₀,₂) is cancelled by 5·n₁₀ SM-singlet pairs.

**Minimal-b′ solutions.** A dynamic-programming search that minimises b′ = Σq² finds b′ ≈ 930–1550. That is 2–10× below Pass 12934's witnesses, which were the first solutions found, not minimal ones.
- So g′_max ≈ 0.05–0.07, and v ≈ 5–9×10¹⁰ GeV, close to μ₀.
- **The leanest models predict m_a ≈ 550–1130 μeV, with an axion share of dark matter of only 1–3% for a uniform initial angle.**
- **Correction to Pass 12934:** its 41–609 μeV band came from non-minimal charges (larger b′, hence smaller g′ and larger v). The predicted m_a depends on how large the charges are, and the minimal charges push m_a up, above A's band.

## 2. Two-loop running

**Inputs:**
- Two-loop B_ij for the SM below μ₀ and the MSSM above it.
- (5+5̄)-equivalent units above the pair mass, with b = (1,1,1) and the per-pair B from [Martin 0910.2732](https://arxiv.org/abs/0910.2732).
- Yukawas neglected.

**Results:**
- **No unification:** α₁ = α₂ at ≈ 7×10¹³ GeV, with α₃⁻¹ off by −3.8 for every N_DW of 11–13.
- **Perturbativity ends below or near M_P.** Hypercharge reaches α = 1 at:

| N_DW | pairs at 10¹¹ GeV | pairs at 10¹² GeV | pairs at 10¹³ GeV |
|---|---|---|---|
| 11 | 4.5×10¹⁷ | 1.9×10¹⁸ | 8.4×10¹⁸ |
| 13 | 9×10¹⁶ | 4×10¹⁷ | 2×10¹⁸ |

**Reading:** this corrects Pass 12934's one-loop α₃-only check. The model needs a UV completion near the string scale, for example string-scale strong coupling, and it cannot claim grand unification.

## 3. Dark-matter gap: a bino LSP by Boltzmann-suppressed freeze-in

The yield form is Unwin's Eq. 46, with bino couplings through near-degenerate sfermions (a_B ∝ g_Y⁴ Σ N_f Y_f⁴ r⁴, where r = m_χ/m̃ = 0.3–1).
- The relic abundance needs x_rh = m_χ/T_rh ≈ 22–24, i.e. **T_rh ≈ 4×10⁸ – 1.4×10⁹ GeV** for m_χ = 1–3×10¹⁰ GeV.
- A bino has no Z coupling, so there is no LZ bound.
- **The gap is fillable.** The cost is that T_rh must sit at a specific value, about m/23, which is the same Boltzmann-sensitivity tuning as in Unwin's scenario. Thermal leptogenesis at T_rh ~ 10⁹ GeV is marginal.

## 4. Haloscopes for E/N = 8/3

C_aγ = 0.75, the DFSZ-I value.
- **16 of the 22 viable Pass 12934 configurations** fall in 40–400 μeV, where MADMAX's goal is DFSZ sensitivity (installation during LS3, 2026–2029).
- 6 fall above 400 μeV.
- The leanest models of §1 (550–1130 μeV) are all above MADMAX's range and need BREAD-class searches.

## 5. Ledger row "A-U1′"

**What it is:** A's factors, with the coincidence factor 1/8 replaced by the costs of the built structure:
- the viable fraction, 22/90;
- stop mixing |X_t| ≲ 0.5 M_SS, a factor 0.25;
- the probability that the axion is all the dark matter for a uniform angle, 0–0.30 across configurations.

**Result:** evidence **0.000–0.072** against A's 0.026–0.041. The range is wide because the dark-matter factor spans configurations. A : B′ is unchanged.

**Not charged:** the prior volume of "SUSY at μ₀ + tan β = 1 symmetry + U(1)′", and the near-Planck Landau pole.

## Net

The built model holds together, but at two loops it carries real costs:
- Δb ≥ 11, a structural floor;
- no unification;
- hypercharge goes strongly coupled at 10¹⁷–10¹⁹ GeV;
- its minimal-charge versions predict m_a ≈ 0.5–1 meV with little axion dark matter.

**It derives the quartic zero and ties f_a to μ₀ within a factor of ~1–10, but it does not beat A in the ledger.**
