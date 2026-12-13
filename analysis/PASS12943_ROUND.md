# Pass 12943 — Σm_ν = 0.0588 is mildly favoured; μ₀'s coincidences are unremarkable (P = 0.52); no heavy-quark relics; the complete prediction table

Claude track. Script `analysis/toe_pass12943_round.py`. Data `data/toe_pass12943_round.json`; the structural and prediction tables are in `data/toe_pass12943_tables.json`. Test `tests/test_toe_pass12943.py`. Ledger unchanged.

## 1. The corner's Σm_ν = 0.0588 eV against DESI DR2

**The likelihood.** It is reconstructed from DESI DR2 + CMB ([2503.14744](https://arxiv.org/abs/2503.14744v2)), whose Bayesian 95% limit is 0.0642 eV and Feldman–Cousins limit is 0.053.
- Result: **Σ ~ N(−0.020, 0.039) eV.**
- It reproduces the Bayesian limit exactly. Its FC limit is 0.058 rather than 0.053, a residual of the two-parameter Gaussian.
- On it, Σ = 0.0588 sits 2.0σ above the mean.

**Bayes factor:** m_ν1 = 0 (the corner and Affleck–Dine) against m_ν1 free (log-uniform 10⁻⁴–0.1 eV) is **1.6**. The data mildly favour the corner's prediction, because they push to the smallest normal-ordering mass.

**Forecast at σ = 0.015 eV:** m_ν1 = 0.03 eV is separated at 4.1σ, but m_ν1 = 0.01 eV only at 1.0σ. **A clean test of "exactly massless" is not possible this decade.** Only m_ν1 ≳ 0.03 eV can be excluded.

## 2. Look-elsewhere: are μ₀'s coincidences special?

This programme compared μ₀ with 12 named scales: √(vM̄), √(vM_P), the F-theory M_SS, the finite-naturalness M, the axion window, the species scale, the Davidson–Ibarra bound, Kim–Nilles f_a, the Higgsino LZ bound, the PQ-assisted unification threshold, the seesaw scale and inflation benchmarks.

**Result:** a log-uniform μ₀ over [10⁸, 10¹⁴] GeV lands within its own 0.3-dex uncertainty of at least one of them with **P = 0.52**.

**Reading:**
- **The "coincidences" that motivated several completions carry no evidence by themselves.** That is consistent with the ledger charging A's specific f_a ≈ μ₀ coincidence a 1/8 trials factor, rather than crediting it.
- It also confirms Passes 12917 and 12927: √(vM_P) and the selection arguments were not evidence.

## 3. Heavy quarks of A's content (m_Q ≈ y_Q f_a ≈ 1.4×10¹⁰ GeV)

- **In the string corner** (T_rh ≤ 3×10³ GeV) they are never produced, so there is no relic even if they are stable.
- **In field-theory A** with high reheating, dimension-5 PQ-insertion mixing (ε ~ f_a/M_P ≈ 10⁻⁸) gives τ ≈ 3×10⁻¹⁷ s. They decay long before BBN.
- **No relic problem.**

## 4. Structural assumptions per row (for matched costs)

| row | assumptions beyond the SM |
|---|---|
| A | QCD axion at f_a ~ μ₀ (trials 1/8); PQ-assisted unification quarks; MFV leptogenesis; pre-inflation PQ with low-scale inflation |
| A-LVS | SUSY at μ₀ with a tan β = 1 symmetry; sequestered LVS at a singularity (FI = 0); GS axion; tuned pNGB inflaton; Affleck–Dine (m_ν1 ≈ 0); radiative PQ (y_Q ≥ 0.38) |
| B′ | a micron extra dimension (species scale ~ μ₀); TeV top partner y′ ≈ 0.5; meV radion (≤ 5×10⁻⁷ M_P); B-mesogenesis; a second DM component |
| C-DM | gravity-only fermion sector at 5–7×10¹⁰ GeV; ξ = −1/6; prescription I; polynomial-attractor inflation; ARS leptogenesis; λ(M) = 0 as a coincidence |

B′'s UV completion (a single large dimension) is not charged separately. Its swampland motivation makes a prior assignment arbitrary, which is flagged, not charged, as with A's field-theory status.

## 5. The complete prediction table

| observable | prediction | today | decisive test |
|---|---|---|---|
| M_t | A: correlates with m_a; corner: (M_t, m_a) consistent with y_Q 0.38–0.7; C-DM 172.5–172.8; Unwin's Higgsino ≤ 172.47 | 172.71 ± 0.23 | FCC-ee ~2060 |
| m_a | A 64–658 μeV; corner 204–825 μeV at 172.71 (+1.46 dex/GeV); B′, C-DM none | no signal > 60 μeV | MADMAX 2030s (40–400), BREAD above |
| E/N | A content; A-U1′ 8/3 | — | after a signal |
| Σm_ν | corner 0.0588 exactly; others ≥ 0.0588 | < 0.064 (ΛCDM); BF(m₁ = 0 : free) 1.6 | σ ≈ 0.015 (~2030) |
| ΔN_eff | corner ≈ 0; unsequestered LVS ≈ 1.8 (excluded) | 2.99 ± 0.17 | CMB-S4 (0.03) |
| r | corner ~10⁻¹⁸; scale-invariant plateau 0.004 | < 0.036 | LiteBIRD/CMB-S4 |
| n_s / prescription | exact scale invariance n_s ≤ 0.965; prescription I any | 0.969–0.974 | SO/CMB-S4; P(decisive) 0.03–0.21 |
| w(z) | scale invariance: thawing, never phantom | DESI CPL 2.2σ (our fit) | DESI DR3/Euclid |
| top partner | B′: TeV, y′ ≈ 0.5 | none | HL-LHC (partial), FCC-hh |
| B → ψ + baryon | B′ (mesogenesis) | none | Belle II 50 ab⁻¹ (~2042) |
| proton decay | none of the rows within Hyper-K | > 2.4×10³⁴ yr | Hyper-K |
| heavy neutral leptons | C-DM with ARS: degenerate, GeV | — | SHiP |
